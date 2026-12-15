# Cinco Demaeyo!
This is the final course project for AAI 551.
 

# Project title 
Cinco Demaeyo! Fast and well-structured food delivery backend. Features data structures, order prediction, and a text based interface.
The title is a pun on "Cinco De Mayo", which is a holiday that has to do with eating, and "demaeyo", which is food delivery in Japanese.

# Project description, including project overview and functionalities 
 This project consists of a back-end data management system for a food delivery service, including order placement, order tracking, payment processing, and future order predictions. We have created a text based interface that lets users simulate logging in, registering, placing orders, asking for predictions, and logging out / quitting. The system is able to create orders, relay information about orders in progress to customers, remove payment from customers’ accounts, and use customer’s previous orders to determine which restaurant and which meal they will order next. Note that orders, accounts, and restaurants are all simulated, and there is no network implementation. Customer data is loaded and saaved to a file, and the restaurants, menus, items, and prices are all loaded from files upon log in. PyTorch is used to predict a customer's next order.
 
# Project file/module structure 
Customers are their own objects, defined by us. Each customer has a name, stored as a string, a billing account object, an order object, and a list of order objects representing order history. The billing account is its own object that we defined, and it has an account number stored as a string, and a balance stored as a float. Orders are also an object type defined by us, and they contain a restaurant object, the items requested, and a total. Each restaurant is an object, containing its name as a string and its menu as a DataFrame. The menu DataFrames have two columns: one for item name, one for item price. Menus are stored as CSV files in the menus folder, and they are read into memory as part of a list of restaurants upon log in. Customers are read from another CSV file, and they are stored in a DataFrame. The program reads the CSV of customers into memory when it starts, and saves the customers in memory back to the CSV file when it quits.

# Project dependencies/environments/libraries, and how to install them on Windows or Mac. For Jupyter Notebook, specify the kernel information 

This project requires 3.14.6 | packaged by Anaconda, Inc. This kernel will be installed when you follow the directions to install Anaconda below.
Pandas, numpy, pytest, and pytorch will need to be installed. They should be installed by the first window in the main Jupyter notebook file, but if they are not, for Windows and Mac, install the dependencies using the following command in the terminal:
pip install pandas numpy pytest torch
  
# How the project requirements (both Parts 1 and 2) and grading rubrics (on page 3) are met 


# Step-by-step and detailed instructions on how to run the program on Windows or Mac. 
  This project requires Python 3.14 and Jupyter Notebook. 
  First, download the repository by clicking the green download button and clicking "download as ZIP". You must then naviagte to your Downloads folder and extract the files. The default folder for extraction should be used.
  Next, install anaconda from this download link:
  https://www.anaconda.com/download
  Click Get Started under Free Download, click Sign Up, Enter your email and set a strong password. Accept the terms and click Sign Up with email, and verify your email address
  Download the installer for your operating system and run it. Click Next, I agree, Next, Next. Do NOT check “Add installation to my PATH environment variable, just click install. Click Next, Next, finish. After it has installed, search your installed applications for "Jupyter Notebook" and open the first result.
  A browser window will open with a list of files on your computer. from there, click "Downloads", then click "Cinco_Demaeyo_Course_Project_AAI_551_Food_Delivery", then click main.ipynb to open it. 
  Go to the top bar, click Kernel -> "Restart Kernel and Run all Cells" and the program will run. Scroll to the bottom of the page, and an input box shoudl appear. This is how you interface with the program.

  
# Group member names, emails, and Stevens IDs

  Sampson Paonessa
  Email: spaoness@stevens.edu
  Stevens ID: 20051445
  Kaitlyn Adams
  Email: kadams1@stevens.edu 
  Stevens ID: 20024815
# Main contributions of each group member 

Class design and methods = Sampson Paonessa
README.md - Sampson Paonessa
File I/O and object instance creation - Sampson Paonessa
Project name and idea - Sampson Paonessa
Main control loops functionality - Sampson Paonessa
Testing with PyTest - Kaitlyn Adams

# Project Video - YouTube Unlisted Link
Coming soon...