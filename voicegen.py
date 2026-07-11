from abc import ABC, abstractmethod
import random as rd
from datetime import datetime as dt
import pyttsx3 as pt

# Initialized Voice Engine
engine = pt.init()

# Abstract Class
class Payment(ABC):

    @abstractmethod
    def pay(self, amount):
        pass


# PhonePe Payment
class PhonePe(Payment):

    def pay(self, amount):
        message = f"{amount} rupees received by PhonePe. Thank you!"
        engine.say(message)
        engine.runAndWait()

        print("\n========== TRANSACTION DETAILS ==========")
        print(f"Amount Received : ₹{amount}")
        print("Payment Mode    : PhonePe")

        transaction_id = rd.randint(100000, 999999)
        print("Transaction ID  :", transaction_id)

        current_time = dt.now()
        print("Date & Time     :", current_time)
        print("=========================================")


# Google Pay
class GPay(Payment):

    def pay(self, amount):
        message = f"{amount} rupees received by Google Pay."
        engine.say(message)
        engine.runAndWait()

        print("\n========== TRANSACTION DETAILS ==========")
        print(f"Amount Received : ₹{amount}")
        print("Payment Mode    : Google Pay")

        transaction_id = rd.randint(100000, 999999)
        print("Transaction ID  :", transaction_id)

        current_time = dt.now()
        print("Date & Time     :", current_time)
        print("=========================================")


# Paytm
class Paytm(Payment):

    def pay(self, amount):
        message = f"{amount} rupees received by Paytm."
        engine.say(message)
        engine.runAndWait()

        print("\n========== TRANSACTION DETAILS ==========")
        print(f"Amount Received : ₹{amount}")
        print("Payment Mode    : Paytm")

        transaction_id = rd.randint(100000, 999999)
        print("Transaction ID  :", transaction_id)

        current_time = dt.now()
        print("Date & Time     :", current_time)
        print("=========================================")


# Other Payment Apps
class Others(Payment):

    def pay(self, amount):
        message = f"{amount} rupees received by Other UPI App."
        engine.say(message)
        engine.runAndWait()

        print("\n========== TRANSACTION DETAILS ==========")
        print(f"Amount Received : ₹{amount}")
        print("Payment Mode    : Other UPI")

        transaction_id = rd.randint(100000, 999999)
        print("Transaction ID  :", transaction_id)

        current_time = dt.now()
        print("Date & Time     :", current_time)
        print("=========================================")


# Main Program
while True:

    print("\n====== PAYMENT VOICE BOX SIMULATOR ======")
    print("1. PhonePe")
    print("2. Google Pay")
    print("3. Paytm")
    print("4. Other UPI")
    print("5. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 5:
        print("Thank You!")
        break

    amount = int(input("Enter Amount: ₹"))

    if choice == 1:
        app = PhonePe()

    elif choice == 2:
        app = GPay()

    elif choice == 3:
        app = Paytm()

    elif choice == 4:
        app = Others()

    else:
        print("Invalid Choice")
        continue

    app.pay(amount)