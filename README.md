\# Airline Reservation System 🛫



A terminal-based Airline Reservation System built with Python and MySQL.



\## Features

\- Register customer details

\- Book tickets (First, Business, Economy class)

\- Calculate ticket price + luggage charges

\- View individual customer bill

\- View all customer records



\## Tech Stack

\- Python 3

\- MySQL

\- mysql-connector-python

\- python-dotenv



\## How to Run



1\. Clone the repo

&#x20;  git clone https://github.com/aditimiss55-cmyk/Airline-System-Python.git



2\. Install dependencies

&#x20;  pip install -r requirements.txt



3\. Create a .env file

&#x20;  cp .env.example .env

&#x20;  Add your MySQL password to .env



4\. Set up MySQL database

&#x20;  Create a database called 'airline'

&#x20;  Create tables: pdata and tkt



5\. Run the program

&#x20;  python main.py



\## Database Schema



pdata table:

\- custno (INT, PRIMARY KEY)

\- custname (VARCHAR)

\- addr (VARCHAR)

\- jrdate (VARCHAR)

\- source (VARCHAR)

\- destination (VARCHAR)



tkt table:

\- custno (INT)

\- tkt\_tot (INT)

\- lug\_tot (INT)

\- g\_tot (INT)



\## Author

Aditi Guptas| 2026

