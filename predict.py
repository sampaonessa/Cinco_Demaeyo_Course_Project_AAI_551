import torch
import torch.nn as nn
import torch.optim as optim
import numpy as np


class RestaurantPredictor(nn.Module):
    '''
    Neural network with two prediction heads:
    1. Restaurant classification
    2. Order total regression
    '''

    def __init__(self, input_size, num_restaurants):
        super().__init__()
        
        self.shared = nn.Sequential(
            nn.Linear(input_size, 32),
            nn.ReLU(),
            nn.Linear(32, 16),
            nn.ReLU()
        )

        # Predicts restaurant probabilities
        self.restaurant_head = nn.Linear(
            16, num_restaurants
        )

        # Predicts the next order total
        self.total_head = nn.Linear(16, 1)
    
    def forward(self, x):
        '''
        Tells the network what to use to predict the next step.
        '''
        features = self.shared(x)

        restaurant_output = self.restaurant_head(features)
        total_output = self.total_head(features)

        return restaurant_output, total_output


class OrderPrediction:
    '''
    Handles training and making predictions.
    '''

    def __init__(self, restaurants):
        self.restaurant_names = []
        for r in restaurants:
            self.restaurant_names.append(r.name)
        

        # Four features per customer:
        # Average order total
        # Number of previous orders
        # Most recent order total
        # Most frequently visited restaurant percentage
        self.input_size = 4
        #Instantiates the model
        self.model = RestaurantPredictor(
            self.input_size,
            len(self.restaurant_names)
        )
        #Loss functions for the restaurant and total
        self.restaurant_loss = nn.CrossEntropyLoss()
        self.total_loss = nn.MSELoss()
        #Optimizer function
        self.optimizer = optim.Adam(
            self.model.parameters(),
            lr=0.001
        )

    def get_features(self, customer):
        '''
        Converts a customer's order history into numerical features.
        '''

        history = customer.order_history

        if len(history) == 0:
            raise ValueError(
                "Customer has no order history."
            )

        totals = [float(order.total) for order in history]
        #Gets stats for the totals.
        average_total = np.mean(totals)
        order_count = len(history)
        latest_total = totals[-1]

        restaurant_counts = {}
        #Stores all the restaurant names in a dict
        for order in history:
            name = order.restaurant.name

            restaurant_counts[name] = (
                restaurant_counts.get(name, 0) + 1
            )

        most_common_percentage = (
            max(restaurant_counts.values()) / order_count
        )
        #These are the features that the neural network needs to operate on.
        features = [
            average_total,
            order_count,
            latest_total,
            most_common_percentage
        ]
        #Returns features as a tensor
        return torch.tensor(
            features,
            dtype=torch.float32
        )

    def train(self, customers, epochs=200):
        '''
        Creates training examples from consecutive orders and trains the model.
        '''

        X = []
        restaurant_targets = []
        total_targets = []
        #Iterates over each customer, reads their order history to find their most used restaurant and their average total, and adds them to the X list.

        for customer in customers:

            history = customer.order_history

            # Use earlier orders to predict the next order.
            for i in range(1, len(history)):

                previous_orders = history[:i]

                totals = [
                    float(order.total)
                    for order in previous_orders
                ]

                counts = {}
                #Counting the number of times a restaurant name appears
                for order in previous_orders:
                    name = order.restaurant.name
                    counts[name] = counts.get(name, 0) + 1

                features = [
                    np.mean(totals),
                    len(totals),
                    totals[-1],
                    max(counts.values()) / len(totals)
                ]
                #Iterating over order history
                next_order = history[i]

                restaurant_name = next_order.restaurant.name

                if restaurant_name not in self.restaurant_names:
                    continue
                #Adding features to the X list that will be used to train
                X.append(features)

                restaurant_targets.append(
                    self.restaurant_names.index(
                        restaurant_name
                    )
                )

                total_targets.append(
                    float(next_order.total)
                )

        if len(X) == 0:
            raise ValueError(
                "Not enough order history to train."
            )
        #The list of restaurants and totals is converted to a torch for data processing, and the target values are converted to torches as well
        X = torch.tensor(X, dtype=torch.float32)

        y_restaurant = torch.tensor(
            restaurant_targets,
            dtype=torch.long
        )

        y_total = torch.tensor(
            total_targets,
            dtype=torch.float32
        ).reshape(-1, 1)
        #Training step 
        self.model.train()

        for epoch in range(epochs):
            #Uses the zero_grad optimizer to narrow down a prediction value.
            self.optimizer.zero_grad()

            restaurant_output, total_output = self.model(X)

            loss_restaurant = self.restaurant_loss(
                restaurant_output,
                y_restaurant
            )

            loss_total = self.total_loss(
                total_output,
                y_total
            )
            #Determining the loss function
            loss = loss_restaurant + loss_total

            loss.backward()
            self.optimizer.step()

            if (epoch + 1) % 50 == 0:
                print(
                    f"Epoch {epoch + 1}, "
                    f"Loss: {loss.item():.4f}"
                )

    def predict(self, customer):
        '''
        Predicts the next restaurant and order total.
        '''

        self.model.eval()
        #Features to pass to the model
        features = self.get_features(customer)

        #Saves the prediction results to local variables after the model is done and returns their values as part of a dict.
        with torch.no_grad():

            restaurant_output, total_output = self.model(
                features.unsqueeze(0)
            )

            probabilities = torch.softmax(
                restaurant_output, dim=1
            )

            restaurant_index = torch.argmax(
                probabilities, dim=1
            ).item()

            predicted_total = total_output.item()

        return {
            "restaurant": self.restaurant_names[
                restaurant_index
            ],
            "estimated_total": max(0, predicted_total),
            "confidence": probabilities[0, restaurant_index].item()
        }

    def print_prediction(self, customer):
        '''
        Prints the prediction in a readable format.
        '''
        #Runs prediction
        prediction = self.predict(customer)
        print(f"Your next order will be from: {prediction.get("restaurant")} and the total will be: $ {prediction.get("estimated_total"):.2f}. Our confidence score is:  { prediction.get("confidence")} " )
