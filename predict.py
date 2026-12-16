'''
Predicts a customer's next order with PyTorch, learning from the order_history of every customer.

The model sees which customer is ordering and which restaurant they ordered from last, and predicts
the next restaurant and the items in the meal. Nothing else in the project needs to change to use it:
    import predict as pr
    print(pr.nextOrderMessage(current_customer, customers))
"customers" is the DataFrame of Customer objects from fileIO.openCustomerCSV / fileIO.newCustomer.
Run "python predict.py" from the project folder to see a demo with made-up order histories.
'''
import random
from collections import Counter
import fileIO as fio
import pandas as pd
import torch
from torch import nn
# Below this many orders in total there is not enough to train a neural network.
MIN_TRAINING_ORDERS = 30

def collectOrders(customers):
    '''
    Reads every customer's order_history and returns one row per order, in the order they were placed.
    Columns: Account (the account number), Restaurant, Items (list), Previous (restaurant of that
    customer's order before this one, or "None" for their first). Items that are not on the
    restaurant's menu are ignored, and so are orders with no valid items.
    '''
    rows = []
    for customer in customers['Customer']:
        # "None" marks a customer's first order, since they had no order before it
        previous = "None"
        for order in customer.order_history:
            # Keep only the items that really are on this restaurant's menu
            menu = order.restaurant.menu['Item'].values
            items = [item for item in order.items if item in menu]
            if not items:
                continue
            rows.append({'Account': str(customer.account.get_number()),
                         'Restaurant': order.restaurant.name,
                         'Items': items,
                         'Previous': previous})
            # This order becomes the "previous" restaurant for the customer's next one
            previous = order.restaurant.name
    return pd.DataFrame(rows, columns=['Account', 'Restaurant', 'Items', 'Previous'])

class OrderNetwork(nn.Module):
    '''
    A small neural network. A customer embedding and a "last restaurant" embedding go through a hidden
    layer, which feeds one output for the restaurant and one for the menu items.
    '''
    def __init__(self, n_customers, n_restaurants, n_items):
        super().__init__()
        # An embedding turns an id number into a list of 8 numbers that the network adjusts as it learns, so customers (and restaurants) with similar habits end up with similar lists.
        self.customer = nn.Embedding(n_customers, 8)
        self.previous = nn.Embedding(n_restaurants + 1, 8)   # +1 for "no previous order"
        # The two embeddings are joined into 16 numbers, then mixed together by one hidden layer of 64 neurons. ReLU is the activation, it lets the network learn more than straight-line patterns.
        self.hidden = nn.Sequential(nn.Linear(16, 64), nn.ReLU())
         # Two separate outputs: a score for each restaurant, and a score for each (restaurant, item) pair
        self.restaurant_out = nn.Linear(64, n_restaurants)
        self.item_out = nn.Linear(64, n_items)

    def forward(self, customer, previous):
        '''
        Takes a batch of customer ids and previous restaurant ids, and returns the restaurant scores and item scores.
        '''
        x = self.hidden(torch.cat([self.customer(customer), self.previous(previous)], dim=1))
        return self.restaurant_out(x), self.item_out(x)

class OrderPredictor:
    '''
    Trains on a table from collectOrders() and predicts the next order for a customer.
    '''
    def __init__(self, orders, epochs=300, seed=None):
        '''
        Trains the model straight away. Raises ValueError if there are fewer than MIN_TRAINING_ORDERS orders.
        '''
        if len(orders) < MIN_TRAINING_ORDERS:
            raise ValueError(f"Need at least {MIN_TRAINING_ORDERS} orders to train, only found {len(orders)}.")
        if seed is not None:
            torch.manual_seed(seed)
        # Neural networks work with numbers, so every customer and restaurant gets an id number. The dictionaries turn a name into its id, and the lists turn an id back into a name.
        self.accounts = {a: i for i, a in enumerate(sorted(orders['Account'].unique()))}
        self.restaurants = sorted(orders['Restaurant'].unique())
        self.restaurant_id = {r: i for i, r in enumerate(self.restaurants)}
        # An item is stored with its restaurant, since two menus can use the same item name
        self.items = sorted({(row.Restaurant, item) for row in orders.itertuples() for item in row.Items})
        item_id = {pair: i for i, pair in enumerate(self.items)}
        # Inputs: one customer id and one previous-restaurant id for every order
        customer = torch.tensor([self.accounts[a] for a in orders['Account']])
        previous = torch.tensor([self._previousId(r) for r in orders['Previous']])
        # Answers the model should learn: the restaurant that was really ordered from...
        target = torch.tensor([self.restaurant_id[r] for r in orders['Restaurant']])
        # ...and a row of 0s and 1s for the items, with a 1 for every item that was really in the order
        item_target = torch.zeros(len(orders), len(self.items))
        for row, order in enumerate(orders.itertuples()):
            for item in order.Items:
                item_target[row, item_id[(order.Restaurant, item)]] = 1
        self.model = OrderNetwork(len(self.accounts), len(self.restaurants), len(self.items))
        # Adam adjusts the model's numbers a little after each pass. lr is the size of each adjustment. Weight_decay stops the numbers growing too large, which helps against memorizing the data.
        optimizer = torch.optim.Adam(self.model.parameters(), lr=0.02, weight_decay=1e-4)
        # Cross entropy scores a choice of one restaurant out of many. Binary cross entropy scores each item separately as in the order (1) or not in the order (0).
        restaurant_loss = nn.CrossEntropyLoss()
        item_loss = nn.BCEWithLogitsLoss()
        # One epoch is one pass over all of the orders. The small amount of data means every epoch uses all of it at once.
        for epoch in range(epochs):
            optimizer.zero_grad()                                    # forget the last pass's adjustments
            restaurant_scores, item_scores = self.model(customer, previous)
            loss = restaurant_loss(restaurant_scores, target) + item_loss(item_scores, item_target)   # how wrong the model is
            loss.backward()                                          # work out how to change each number to be less wrong
            optimizer.step()                                         # make that change

    def _previousId(self, restaurant_name):
        # Anything the model has not seen (including "None") shares the last slot
        return self.restaurant_id.get(restaurant_name, len(self.restaurants))

    def predict(self, account_number, previous_restaurant="None"):
        '''
        Returns (restaurant name, list of items) for the next order of the customer with this account
        number, or None if the model never saw an order from that customer.
        '''
        account = str(account_number)
        if account not in self.accounts:
            return None
        self.model.eval()   # switch from training to predicting
        # no_grad skips the bookkeeping that training needs, since we are only reading scores
        with torch.no_grad():
            restaurant_scores, item_scores = self.model(torch.tensor([self.accounts[account]]),
                                                        torch.tensor([self._previousId(previous_restaurant)]))
        # The predicted restaurant is the one with the highest score
        restaurant = self.restaurants[restaurant_scores.argmax(dim=1).item()]
        # sigmoid turns each item score into a probability between 0 and 1
        probabilities = torch.sigmoid(item_scores[0])
        # Only the predicted restaurant's own items are candidates, and those over 50% are chosen
        on_menu = [i for i, pair in enumerate(self.items) if pair[0] == restaurant]
        chosen = [i for i in on_menu if probabilities[i] > 0.5]
        if not chosen:
            # Always predict at least one item, so take the single most likely one
            chosen = [max(on_menu, key=lambda i: probabilities[i].item())]
        return restaurant, [self.items[i][1] for i in chosen]

def _mostCommonOrder(customer):
    '''
    Fallback for when there is too little data to train: the customer's most common restaurant and the
    items they order there most often. Returns None if the customer has no valid orders.
    '''
    orders = collectOrders(pd.DataFrame({'Customer': [customer]}))
    if orders.empty:
        return None
    # mode() is the most frequent value, and it can be tied, so [0] takes the first of the tied ones
    restaurant = orders['Restaurant'].mode()[0]
    # Count how often each item was ordered at that restaurant. Counter makes this a dictionary of item: count.
    counts = Counter(item for row in orders[orders['Restaurant'] == restaurant].itertuples() for item in row.Items)
    # Return every item tied for the highest count, not only one of them
    most = counts.most_common(1)[0][1]
    return restaurant, [item for item, n in counts.items() if n == most]

def nextOrderMessage(customer, customers):
    '''
    Returns a sentence predicting the customer's next order. Trains on every customer's history, falls back
    to their most common order while there are too few orders overall, and explains if they have no orders yet.
    '''
    # Nothing to learn from yet
    if not customer.order_history:
        return "No prediction yet. Place an order first so we can learn what you like!"
    try:
        # Train on everyone's orders, then ask about this customer. Their last restaurant tells the model where they are in their routine.
        predictor = OrderPredictor(collectOrders(customers))
        restaurant, items = predictor.predict(customer.account.get_number(), customer.order_history[-1].restaurant.name)
        return f"We think your next order will be {', '.join(items)} from {restaurant}."
    except ValueError:
        # OrderPredictor raises ValueError when there are fewer than MIN_TRAINING_ORDERS orders in total
        guess = _mostCommonOrder(customer)
        if guess is None:
            return "No prediction yet. Place an order first so we can learn what you like!"
        restaurant, items = guess
        return f"Not much order data yet, but you often order {', '.join(items)} from {restaurant}."

def evaluate(customers, epochs=300, seed=None):
    '''
    Checks the model on orders it has not seen. Each customer's last 20% of orders are held back, the model
    trains on the rest, and then it predicts the held-back orders. Returns the share of orders where it got the
    restaurant right, the share where it got the exact meal right, and the share a simple guess gets right
    (always the customer's most common restaurant).
    '''
    orders = collectOrders(customers)
    # position is each order's place in its customer's own history (0 = first), size is how many orders they have. Orders in the last 20% of each customer's history are the test set, so the model never trains on the future.
    position = orders.groupby('Account').cumcount()
    size = orders.groupby('Account')['Account'].transform('size')
    test_rows = position >= (size * 0.8).astype(int)
    train, test = orders[~test_rows], orders[test_rows]
    if test.empty:
        raise ValueError("Not enough orders per customer to hold any back for testing.")
    predictor = OrderPredictor(train, epochs, seed)

    # The simple guess to beat: each customer's most common restaurant in the training orders
    common = train.groupby('Account')['Restaurant'].agg(lambda s: s.mode()[0])
    restaurant_right = meal_right = baseline_right = 0
    for row in test.itertuples():
        guess = predictor.predict(row.Account, row.Previous)
        # No guess means the customer had no training orders. It counts as wrong.
        if guess is None:
            continue
        # A meal is only right if it is the right restaurant and exactly the right set of items
        restaurant_right += guess[0] == row.Restaurant
        meal_right += guess[0] == row.Restaurant and set(guess[1]) == set(row.Items)
        baseline_right += common.get(row.Account) == row.Restaurant
    return restaurant_right / len(test), meal_right / len(test), baseline_right / len(test)

def _demo():
    '''
    Makes up order histories for a few customers who mostly rotate through three favorite restaurants,
    then trains the model and prints how well it predicts orders it has not seen.
    '''
    random.seed(1)   # the same made-up data every time
    restaurants = fio.openRestaurantCSVfolder("menus")
    customers = pd.DataFrame(columns=['Customer'])
    for name in ["Ann", "Ben", "Cy", "Dee", "Eli", "Fay"]:
        # A huge balance, so the customer can afford every order
        customers = fio.newCustomer(name, customers, 1000000)
        customer = customers['Customer'].iloc[-1]
        # Three favorite restaurants, each with a usual meal of two items
        favorites = [(r, random.sample(list(r.menu['Item']), 2)) for r in random.sample(restaurants, 3)]
        for n in range(60):
            if random.random() < 0.8:
                restaurant, items = favorites[n % 3]              # their usual rotation
            else:
                restaurant = random.choice(restaurants)           # a random night out
                items = random.sample(list(restaurant.menu['Item']), 2)
            customer.newOrder(restaurant, items)
            customer.orderUp()
    restaurant_acc, meal_acc, baseline_acc = evaluate(customers, seed=1)
    print(f"Restaurant correct: {restaurant_acc:.0%} (guessing their most common one: {baseline_acc:.0%})")
    print(f"Exact meal correct: {meal_acc:.0%}")
    for customer in customers['Customer']:
        print(f"{customer.name}: {nextOrderMessage(customer, customers)}")

if __name__ == "__main__":
    _demo()
