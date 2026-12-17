# Cinco Demaeyo!
This is the final course project for AAI 551.
 
# Project title 
Cinco Demaeyo! Fast and well-structured food delivery backend. Features data structures, order prediction, and a text based interface.
The title is a pun on "Cinco De Mayo", which is a holiday that has to do with eating, and "demaeyo", which is food delivery in Japanese.

# Project description, including project overview and functionalities 
 This project consists of a back-end data management system for a food delivery service, including order placement, order tracking, payment processing, and future order predictions. We have created a text based interface that lets users simulate logging in, registering, placing orders, asking for predictions, and logging out / quitting. The system is able to create orders, relay information about orders in progress to customers, remove payment from customers’ accounts, and use customer’s previous orders to determine which restaurant and which meal they will order next. Note that orders, accounts, and restaurants are all simulated, and there is no network implementation. Customer data is loaded and saved to a file, and the restaurants, menus, items, and prices are all loaded from files upon log in. PyTorch is used to predict a customer's next order.
 
# Project file/module structure 
Customers are their own objects, defined by us. Each customer has a name, stored as a string, a billing account object, an order object, and a list of order objects representing order history. The billing account is its own object that we defined, and it has an account number stored as a string, and a balance stored as a float. Orders are also an object type defined by us, and they contain a restaurant object, the items requested, and a total. Each restaurant is an object, containing its name as a string and its menu as a DataFrame. The menu DataFrames have two columns: one for item name, one for item price. Menus are stored as CSV files in the menus folder, and they are read into memory as part of a list of restaurants upon log in. Customers are read from another CSV file, and they are stored in a DataFrame. The program reads the CSV of customers into memory when it starts, and saves the customers in memory back to the CSV file when it quits. The creation of the menu files was assisted by Gemini.

# Project dependencies/environments/libraries, and how to install them on Windows or Mac. For Jupyter Notebook, specify the kernel information 

 - This project requires Python 3.14.6 | packaged by Anaconda, Inc. This kernel will be installed when you follow the directions to install Anaconda below.
 - Pandas, pytest, and pytorch will need to be installed. They should be installed by the first window in the main Jupyter notebook file, but if they are not, for Windows and Mac, install the dependencies using the following command in the terminal:


pip install pandas numpy pytest torch
  
# How the project requirements (both Parts 1 and 2) and grading rubrics (on page 3) are met 

  ## Requirements (Part 1)

  

- Have at least two meaningful, well-defined classes that have constructors, attributes, methods, and instance objects. These two classes must have a relationship: either inheritance or composition. Meaningful classes contain functional logic relevant to the problem (not empty or trivial structures).
  * The customer class and account class each fullfill this requirement alone, as they both have have constructors, attributes, methods, and instance objects. They are related by composition, a customer contains an account.
- Define at least two meaningful, well-defined functions that contribute directly to solving the identified problem.
  * The newOrder function helps us define the items that a customer wishes to purchase, and the calculate_total function lets us automatically determine how much to charge. Functions are used extensively, another example is that the logged_in function lets us use the same control loop after login no matter if the user registered or logged into an existing name.
- Use at least two advanced Python libraries for data and processing, such as matplotlib, PyTorch, NumPy, or Pandas. The libraries must provide critical functionality to the program and cannot be used in a superfluous way.
  * We use Pandas for storing of menus and for storage of customers. These are not superfluous as they allow us to write and read customer data to CSVs, and read menus from CSVs. We also use Pytorch for our customer order prediction algorithm.
- Include at least two distinct exception-handling scenarios (e.g., invalid input, file/data loading errors, type errors, runtime/math errors) and at least two functional Pytest test cases validating program logic.
  * Our test_fileIO.py file tests for a wide range of fileIO, invalid input, and incorrect data type errors, which are all handled by our class methods.
- Perform some meaningful data I/O, such as reading from a file or from a database, etc.
  * We read menus from CSV files, and we read and write customers to and from a CSV.
- Use at least two loop statements (for or while) and at least two if statements demonstrating logical control flow.
  * The main notebook file has at least two loops and two if statements, and many more are used.
- Use at least two mutable types (list, dict, set) and two immutable types (number, string, tuple).
  * We use lists, and dataframes which are mutable, and floats and strings which are immutable.
- Implement __str__() and at least one additional operator overload, e.g., __add__(), or __eq__() etc.
  * All of our defined classes have __str__() defined, and order has __add__() and __repr__() as well.
- Include a proper docstring, header information, and meaningful comments for each module, class, and function. Docstrings must be placed immediately below the definition (class, function) or at the very beginning of a module.
  * We have extensively documented all of our code
- __name__
  * The main function checks to be sure it is main before executing any logic.

 

  ## Requirements (Part 2): your program must have at least four components from the following:

  
- Comprehension of at least one core data type, e.g., list comprehension
  * List comprehension is used when scanning a user's input for the items that they wish to order.
- One built-in library/module
  * We use the rand library to assign random account numbers to customer's accounts.
- One special function, e.g., map, zip, filter, lambda, or reduce
  * We use lamdba to add a tip to the order if requested by the user.
- Set operations
  * When adding a new customer, the customer names are handled as a set, and the set is searched for the desired name to make sure it is not taken.

  ## Part 3: Grading rubrics
   - The project will meet all requirements set forth by the grading rubrics.


# Step-by-step and detailed instructions on how to run the program on Windows or Mac. 
  This project requires Python 3.14 and Jupyter Notebook. 
   - First, download the repository by clicking the green download button and clicking "download as ZIP". You must then navigate to your Downloads folder and extract the files by right clicking on the .zip file and clicking extract. The default folder for extraction should be used.
   - Next, install Anaconda from this download link:
  (https://www.anaconda.com/download)
   - Click Get Started under Free Download, click Sign Up, Enter your email and set a strong password. Accept the terms and click sign up with email, and verify your email address
   - Download the installer for your operating system and run it. Click Next, I agree, Next, Next. Do NOT check “Add installation to my PATH environment variable, just click install. Click Next, Next, finish. After it has installed, search your installed applications for "Jupyter Notebook" and open the first result.
   - A browser window will open with a list of files on your computer. from there, click "Downloads", then click "Cinco_Demaeyo_Course_Project_AAI_551_Food_Delivery", then click main.ipynb to open it. 
   - Go to the top bar, click Kernel -> "Restart Kernel and Run all Cells" and the program will run. Scroll to the bottom of the page, and an input box should appear. This is how you interface with the program.

  
# Group member names, emails, and Stevens IDs

 * Sampson Paonessa
 * Email: spaoness@stevens.edu
 * Stevens ID: 20051445
 * Kaitlyn Adams
 * Email: kadams1@stevens.edu 
 * Stevens ID: 20024815
# Main contributions of each group member 

 - Class design and methods = Sampson Paonessa
 - README.md - Sampson Paonessa
 - File I/O and object instance creation - Sampson Paonessa
 - Project name and idea - Sampson Paonessa
 - Main control loops functionality - Sampson Paonessa
 - Testing with PyTest - Kaitlyn Adams
 - PyTorch prediction functionality - Kaitlyn Adams
 - Video Demonstration - Sampson Paonessa

# Project Video - YouTube Unlisted Link
(https://youtu.be/_POxDCCZYIw)

