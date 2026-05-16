import os
import platform
import mysql.connector
from dotenv import load_dotenv

load_dotenv()

mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    passwd=os.getenv("DB_PASSWORD"),
    database="airline",
    charset="utf8"
)
mycursor = mydb.cursor()


def registercust():
    try:
        L = []
        custno = int(input('Enter customer no: '))
        L.append(custno)
        name = input('Enter name: ')
        L.append(name)
        addr = input('Enter address: ')
        L.append(addr)
        jr_date = input('Enter date of journey (DD-MM-YYYY): ')
        L.append(jr_date)
        source = input('Enter source: ')
        L.append(source)
        destination = input('Enter destination: ')
        L.append(destination)

        sql = 'INSERT INTO pdata(custno, custname, addr, jrdate, source, destination) VALUES (%s,%s,%s,%s,%s,%s)'
        mycursor.execute(sql, L)
        mydb.commit()
        print("Customer registered successfully!")

    except ValueError:
        print("Invalid input. Please enter correct values.")
    except mysql.connector.Error as e:
        print(f"Database error: {e}")


def ticketprice():
    try:
        L = []
        cno = int(input('Enter customer no: '))
        L.append(cno)

        print('\nSelect your class:')
        print('1. First Class   - Rs 6000 per person')
        print('2. Business Class - Rs 4000 per person')
        print('3. Economy Class  - Rs 2000 per person')

        x = int(input('Enter your choice: '))
        n = int(input('Enter number of passengers: '))

        if x == 1:
            print('You have opted First Class.')
            s = 6000 * n
        elif x == 2:
            print('You have opted Business Class.')
            s = 4000 * n
        elif x == 3:
            print('You have opted Economy Class.')
            s = 2000 * n
        else:
            print('Invalid choice.')
            return

        print(f'Ticket charge: Rs {s}')
        print('Extra luggage charge: Rs 100 per kg')
        y = int(input('Enter weight of extra luggage (kg): '))
        z = y * 100
        g_tot = s + z
        L.append(s)
        L.append(z)
        L.append(g_tot)

        print(f'Your total bill: Rs {g_tot}')

        sql = "INSERT INTO tkt (custno, tkt_tot, lug_tot, g_tot) VALUES (%s,%s,%s,%s)"
        mycursor.execute(sql, L)
        mydb.commit()
        print("Ticket booked successfully!")

    except ValueError:
        print("Invalid input. Please enter correct values.")
    except mysql.connector.Error as e:
        print(f"Database error: {e}")


def dis():
    try:
        custno = int(input("Enter customer number to view bill: "))
        sql = """SELECT pdata.custno, pdata.custname, pdata.addr,
                 pdata.source, pdata.destination,
                 tkt.tkt_tot, tkt.lug_tot, tkt.g_tot
                 FROM pdata
                 INNER JOIN tkt ON pdata.custno = tkt.custno
                 WHERE tkt.custno = %s"""
        mycursor.execute(sql, (custno,))
        res = mycursor.fetchall()
        if res:
            print("\nCustomer Details:")
            print("-" * 50)
            for x in res:
                print(f"Customer No : {x[0]}")
                print(f"Name        : {x[1]}")
                print(f"Address     : {x[2]}")
                print(f"Source      : {x[3]}")
                print(f"Destination : {x[4]}")
                print(f"Ticket Cost : Rs {x[5]}")
                print(f"Luggage Cost: Rs {x[6]}")
                print(f"Total Bill  : Rs {x[7]}")
        else:
            print("No customer found with that number.")

    except ValueError:
        print("Invalid input.")
    except mysql.connector.Error as e:
        print(f"Database error: {e}")


def dispall():
    try:
        sql = """SELECT pdata.custno, pdata.custname, pdata.addr,
                 pdata.source, pdata.destination,
                 tkt.tkt_tot, tkt.lug_tot, tkt.g_tot
                 FROM pdata
                 INNER JOIN tkt ON pdata.custno = tkt.custno"""
        mycursor.execute(sql)
        res = mycursor.fetchall()
        print("\nAll Customer Details:")
        print("-" * 50)
        for x in res:
            print(f"Customer No : {x[0]}")
            print(f"Name        : {x[1]}")
            print(f"Source      : {x[3]} → {x[4]}")
            print(f"Total Bill  : Rs {x[7]}")
            print("-" * 50)

    except mysql.connector.Error as e:
        print(f"Database error: {e}")


def menuset():
    print("\n" + "=" * 40)
    print("   AIRLINE RESERVATION SYSTEM")
    print("=" * 40)
    print("1. Register Customer")
    print("2. Book Ticket")
    print("3. View Customer Bill")
    print("4. View All Customers")
    print("5. Exit")
    print("=" * 40)

    try:
        userinput = int(input('Enter your choice: '))
        if userinput == 1:
            registercust()
        elif userinput == 2:
            ticketprice()
        elif userinput == 3:
            dis()
        elif userinput == 4:
            dispall()
        elif userinput == 5:
            print("Thank you for using Airline Reservation System!")
            quit()
        else:
            print('Invalid choice. Please enter 1-5.')

    except ValueError:
        print("Please enter a number.")


def runagain():
    while True:
        menuset()
        runagn = input('\nWant to continue? (y/n): ')
        if runagn.lower() != 'y':
            print("Goodbye!")
            break
        if platform.system() == 'Windows':
            os.system('cls')
        else:
            os.system('clear')


if __name__ == "__main__":
    runagain()