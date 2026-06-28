# Student Information Section
print("Name: Muhammad Zulhairy Bin Mohamad Yussof")
print("Registration Number: 25DDT23F1200")
print("Class: DDT4SAD2")
print("Laboratory Exercise 2\n")

import random
import sys
from time import sleep

class Store:
    def __init__(self, store_name):
        self.store_name = store_name
        self.items = {
            "Laptop": 2500,
            "Smartphone": 1200,
            "Headphones": 150,
            "Mouse": 30,
            "Keyboard": 80,
            "Monitor": 400
        }
    
    def display_items(self):
        print("\nAvailable Items:")
        for idx, (item, price) in enumerate(self.items.items(), 1):
            print(f"{idx}. {item}: RM{price:.2f}")
    
    def __str__(self):
        return f"Store: {self.store_name} with {len(self.items)} products available"

class Customer(Store):
    def __init__(self, store_name, customer_name, balance):
        super().__init__(store_name)
        self.customer_name = customer_name
        self.balance = balance
        self.cart = []
    
    def add_to_cart(self, item):
        if item in self.items:
            self.cart.append(item)
            print(f"\n{item} added to your cart.")
        else:
            print("\nItem not found in store.")
    
    def remove_from_cart(self, item):
        if item in self.cart:
            self.cart.remove(item)
            print(f"\n{item} removed from your cart.")
        else:
            print("\nItem not found in your cart.")
    
    def view_cart(self):
        if not self.cart:
            print("\nYour cart is empty.")
            return
        
        print("\nYour Cart:")
        total = 0
        for item in set(self.cart):
            count = self.cart.count(item)
            price = self.items[item]
            subtotal = price * count
            total += subtotal
            print(f"{item} x{count}: RM{price:.2f} each = RM{subtotal:.2f}")
        
        print(f"\nTotal: RM{total:.2f}")
        print(f"Your balance: RM{self.balance:.2f}")
    
    def checkout(self):
        if not self.cart:
            print("\nYour cart is empty. Nothing to checkout.")
            return False
        
        total = sum(self.items[item] for item in self.cart)
        if self.balance >= total:
            self.balance -= total
            order_id = random.randint(10000, 99999)
            print(f"\nPurchase successful! Order ID: {order_id}")
            print(f"Total paid: RM{total:.2f}")
            print(f"Remaining balance: RM{self.balance:.2f}")
            self.cart.clear()
            return True
        else:
            print("\nInsufficient balance for checkout.")
            return False
    
    def __len__(self):
        return len(self.cart)

def display_menu():
    print("\nMenu Options:")
    print("1. View available items")
    print("2. Add item to cart")
    print("3. Remove item from cart")
    print("4. View cart")
    print("5. Checkout")
    print("6. Exit")

def get_user_choice():
    while True:
        try:
            choice = int(input("\nEnter your choice (1-6): "))
            if 1 <= choice <= 6:
                return choice
            print("Please enter a number between 1 and 6.")
        except ValueError:
            print("Invalid input. Please enter a number.")

def main():
    print("Welcome to the Online Shopping System")
    customer = Customer("Tech Haven", "John Doe", 5000)
    
    while True:
        display_menu()
        choice = get_user_choice()
        
        if choice == 1:
            customer.display_items()
        elif choice == 2:
            customer.display_items()
            item = input("\nEnter item name to add: ").strip().capitalize()
            customer.add_to_cart(item)
        elif choice == 3:
            if not customer.cart:
                print("\nYour cart is empty.")
                continue
            customer.view_cart()
            item = input("\nEnter item name to remove: ").strip().capitalize()
            customer.remove_from_cart(item)
        elif choice == 4:
            customer.view_cart()
        elif choice == 5:
            if customer.checkout():
                sleep(2)  # Simulate processing delay
        elif choice == 6:
            print("\nThank you for shopping with us!")
            sys.exit()
        
        sleep(1)  # Small delay for better user experience

if __name__ == "__main__":
    main()