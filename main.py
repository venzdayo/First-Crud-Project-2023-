# ---- VENZ RUNNEIL A. MILADO - BSIT - 1A ----

import ff
from os import system
from datetime import datetime


class Store:
    product_list = {}
    customer_list = {}
    sales_list = {}

    @classmethod
    def buyproduct(cls):
        buying_product = True
        while buying_product:
            ff.print_ribbon("Buying Weaponry")
            Customer.view()
            print("Do you already have a Customer account with the shop, adventurer?")
            choice = ff.yes_or_no()
            if choice == "1":
                print()
                customer = ff.input_int("Enter Account ID: ")
                print()
                if customer in cls.customer_list.keys():
                    cdetails = cls.customer_list[customer]
                    system("cls")
                    ff.print_ribbon("Buying Weaponry")
                    Product.view()
                    print(f"Welcome {cdetails[0]}! What will you purchase?\n")
                    while True:
                        product = ff.input_int("Product ID: ")
                        if product in cls.product_list.keys():
                            pdetails = cls.product_list[product]
                            if pdetails[2] > 0:
                                while True:
                                    amount = ff.input_int("Amount: ")
                                    if amount <= pdetails[2]:
                                        Sale.generate_receipt(customer, product, amount)
                                        choice = ff.yes_or_no("Confirm", "Cancel")
                                        if choice == "1":
                                            print("\nTransaction confirmed")
                                            pdetails[2] -= amount
                                            now = datetime.now()
                                            date = now.strftime(f"%d %B %Y, %I:%M %p")
                                            Sale.calculate(customer, product, amount, date)
                                            buying_product = False
                                            break
                                        elif choice == "2":
                                            print("\nOrder cancelled")
                                            print("\nWould you like to redo your order?")
                                            choice = ff.yes_or_no()
                                            if choice == "1":
                                                system("cls")
                                                cls.buyproduct()
                                            else:
                                                buying_product = False
                                                break
                                    else:
                                        ff.error(f"Insufficient stock of {pdetails[0]}")
                                break
                            else:
                                ff.error(f"{pdetails[0]} is out of stock")
                        else:
                            ff.error("Product not found")
                else:
                    print("Account not found\n")
                    print("Would you like to create a new customer account?")
                    choice = ff.yes_or_no()
                    if choice == "1":
                        Customer.add()
                        break
                    elif choice == "2":
                        print("Farewell")
                        buying_product = False
            elif choice == "2":
                print()
                print("Would you like to create a new customer account?")
                choice = ff.yes_or_no()
                if choice == "1":
                    Customer.add()
                elif choice == "2":
                    print("Farewell")
                    buying_product = False
                    break           

class Sale(Store):
    sales_id = 1

    def __init__(self, customer, product, price, amount, total, date):
        self.customer = customer
        self.product = product
        self.amount = amount
        self.price = price  
        self.total = total
        self.date = date

        #(Username, Productname, Price, Amount, Total, Date)
        super().sales_list[self.sales_id] = (self.customer, self.product, self.price, self.amount, self.total, self.date)
        Sale.sales_id += 1
        Sale.update_slist()

    @classmethod
    def scan_slist(cls):
        with open(ff.get_path("slist.txt"), 'r') as slist:
            for line in slist.readlines():
                sdetails = str(line).split()
                Sale(sdetails[0], sdetails[1], sdetails[2], sdetails[3], sdetails[4], sdetails[5])

    @classmethod
    def update_slist(cls):
        with open(ff.get_path("slist.txt"), 'w') as slist:
            slist.write("")
        with open(ff.get_path("slist.txt"), 'a') as slist:
            for sale in super().sales_list.keys():
                sdetails = super().sales_list[sale]
                dt_str = ff.word_convert(sdetails[5], "stu")
                name = ff.word_convert(sdetails[0], "stu")
                product = ff.word_convert(sdetails[1], "stu")
                if sale == len(super().sales_list):
                    slist.write(f"{name} {product} {sdetails[2]} {sdetails[3]} {sdetails[4]} {dt_str}")
                    Sale.scan_slist()
                else:
                    slist.write(f"{name} {product} {sdetails[2]} {sdetails[3]} {sdetails[4]} {dt_str}\n")
    
    @classmethod
    def calculate(cls, cid, pid, amount, date):
        cdetails = super().customer_list[cid]
        pdetails = super().product_list[pid]
        total = amount * pdetails[1]
        Sale(cdetails[0], pdetails[0], pdetails[1], amount, total, date)
        Product.update_plist()

    @classmethod
    def clear_sales(cls):
        super().sales_list.clear()
        with open(ff.get_path("slist.txt"), 'w') as slist:
            slist.write("")
        Sale.update_slist()

    @classmethod
    def generate_sales_report(cls):
        if len(super().sales_list) == 0:
            print("No sales to display".center(50))
        else: 
            for sale in super().sales_list.keys():
                sdetails = super().sales_list[sale]
                dt_str = ff.word_convert(sdetails[5], "uts")
                name = ff.word_convert(sdetails[0], "uts")
                product = ff.word_convert(sdetails[1], "uts")
                print("=" * 40)
                print(f"Sale Number {sale}:")
                print(f"Date of Sale: {dt_str}\n")
                print(f"\tName: {name}")
                print(f"\tProduct: {product}")
                print(f"\tPrice: {sdetails[2]} G")
                print(f"\tAmount: {sdetails[3]}")
                print(f"\tTotal Transaction Amount: {sdetails[4]} G")
            print("\n")
            print("Would you like to clear sales records?")
            choice = ff.yes_or_no("Clear Sales Record", "Exit")
            if choice == "1":
                print("[ WARNING ] Sales Records cannot be recovered once cleared!")
                print("Do you want to proceed?")
                choice = ff.yes_or_no()
                if choice == "1":
                    cls.clear_sales()  
                else:
                    print("Clear Cancelled")


    @classmethod
    def generate_receipt(cls, customer, product, amount):
        system("cls")
        ff.print_ribbon("Buying Weaponry")
        print()
        cdetails = super().customer_list[customer]
        pdetails = super().product_list[product]
        total = pdetails[1] * amount
        print("=" * 40)
        print(f"""Reciept:
    Customer: {cdetails[0]}
    Product: {pdetails[0]}
    Price: {pdetails[1]} G
    Amount Bought: {amount}
    Total Transaction Amount: {total} G
            """)
        print("=" * 40)
        print()


class Product(Store):
    pcode = 1

    def __init__(self, pname, pprice, pstock):
        self.pname = pname
        self.pprice = pprice
        self.pstock = pstock

        Store.product_list[self.pcode] = [pname, pprice, pstock]
        Product.pcode += 1

    @classmethod
    def scan_plist(cls):
        with open(ff.get_path('plist.txt'), 'r') as plist:
            for line in plist.readlines():
                pdetails = str(line).split()
                name = ff.word_convert(pdetails[0], "uts")
                Product(name, int(pdetails[1]), int(pdetails[2]))

    @classmethod
    def update_plist(cls):
        with open(ff.get_path('plist.txt'), 'w') as plist_reset:
            plist_reset.write("")
        with open(ff.get_path('plist.txt'), 'a') as plist_add:
            for product in super().product_list.keys():
                pdetails = super().product_list[product]
                name_convert = ff.word_convert(pdetails[0], "stu")
                if product == len(super().product_list):
                    plist_add.write(f"{name_convert} {pdetails[1]} {pdetails[2]}")
                    Product.scan_plist()
                else:
                    plist_add.write(f"{name_convert} {pdetails[1]} {pdetails[2]}\n")

    @classmethod
    def view(cls):
        print("=" * 60)
        print()
        for product in super().product_list.keys():
            pdetails = super().product_list[product]
            print(f"{str(product).zfill(3)} -- {str(pdetails[0]).center(20)} -- {str(pdetails[1]).center(5)} G -- Stock: {str(pdetails[2]).center(4)}")
        print()
        print("=" * 60)
        print("\n")

    @classmethod
    def add(cls):
        system("cls")
        product_created = False
        while not product_created:
            ff.print_ribbon("Create New Product")
            pname = ff.input_str("Enter Product Name: ")
            pprice = ff.input_int("Enter Price: ")
            pstock = ff.input_int("Enter Stock: ")
            print()
            print(f"You are adding [{pstock}] {pname} worth {pprice} G")
            print("Is this information correct?")
            choice = ff.yes_or_no()
            print()
            if choice == "1":
                print("Product successfully added")
                Product(pname, pprice, pstock)
                cls.update_plist()
                product_created = True
            else:
                print("Would you like continue adding the product?")
                choice2 = ff.yes_or_no()
                if choice2 == "2":
                    print("Understood")
                    product_created = True
                elif choice2 == "1":
                    system("cls")
                    product_created = False

    @classmethod
    def edit(cls):
        system("cls")
        product_edited = False
        while not product_edited:
            ff.print_ribbon("Edit Existing Product")
            cls.view()
            while True:
                pid = ff.input_int("Enter Product ID to edit: ")
                if pid in super().product_list.keys():
                    pname = ff.input_str("Enter Product Name: ")
                    pprice = ff.input_int("Enter Product Price: ")
                    pstock = ff.input_int("Enter Product Stock: ")
                    print()
                    print(f"You are editing [{pstock}] {pname} worth {pprice} G")
                    print("Is this information correct?")
                    choice = ff.yes_or_no()
                    if choice == "1":
                        print("\nProduct successfully edited")
                        super().product_list[pid] = [pname, pprice, pstock]
                        cls.update_plist()
                        product_edited = True
                        break
                    else:
                        print("Would you like continue editing products?")
                        choice2 = ff.yes_or_no()
                        if choice2 == "2":
                            print("Understood")
                            product_edited = True
                            break
                        elif choice2 == "1":
                            system("cls")
                            ff.print_ribbon("Edit Existing Product")
                            cls.view()
                            product_edited = False
                else:
                    ff.error("Product not found")


    @classmethod
    def delete(cls):
        system("cls")
        product_deleted = False
        max_len = len(super().product_list)
        while not product_deleted:
            ff.print_ribbon("Delete Existing Product")
            cls.view()
            while True:
                pid = ff.input_int("Enter Product ID to delete: ")
                if pid in super().product_list.keys():
                    pname = super().product_list[pid][0]
                    print()
                    print(f"You are deleting {pname}")
                    print("Is this information correct?")
                    choice = ff.yes_or_no()
                    if choice == "1":
                        for i in range(pid, max_len):
                            super().product_list[i] = super().product_list[i + 1]
                        del super().product_list[max_len]
                        print("\nProduct successfully deleted")
                        cls.pcode -= 1
                        cls.update_plist()
                        product_deleted = True
                        break
                    else:
                        print("Would you like continue deleting products?")
                        choice2 = ff.yes_or_no()
                        if choice2 == "2":
                            print("Understood")
                            product_deleted = True
                            break
                        elif choice2 == "1":
                            system("cls")
                            ff.print_ribbon("Delete Existing Product")
                            cls.view()
                            product_deleted = False
                else:
                    ff.error("Product not found")


class Customer(Store):
    ccode = 1

    def __init__(self, cusername, cclass):
        self.cusername = cusername
        self.cclass = cclass

        Store.customer_list[self.ccode] = (cusername, cclass)
        Customer.ccode += 1

    @classmethod
    def scan_clist(cls):
        with open(ff.get_path('clist.txt'), 'r') as clist:
            for line in clist.readlines():
                cdetails = str(line).split()
                name = ff.word_convert(cdetails[0], "uts")
                cclass = ff.word_convert(cdetails[1], "uts")
                Customer(name, cclass)

    @classmethod
    def update_clist(cls):
        with open(ff.get_path('clist.txt'), 'w') as clist_reset:
            clist_reset.write("")
        with open(ff.get_path('clist.txt'), 'a') as clist_add:
            for customer in super().customer_list.keys():
                cdetails = super().customer_list[customer]
                name_convert = ff.word_convert(cdetails[0], "stu")
                class_convert = ff.word_convert(cdetails[1], "stu")
                if customer == len(super().customer_list):
                    clist_add.write(f"{name_convert} {class_convert}")
                    Customer.scan_clist()
                else:
                    clist_add.write(f"{name_convert} {class_convert}\n")
    
    @classmethod
    def view(cls):
        print("=" * 60)
        print()
        for customer in super().customer_list.keys():
            cdetails = super().customer_list[customer]
            print(f"{str(customer).zfill(3)} -- {str(cdetails[0]).center(20)} -- {str(cdetails[1]).center(20)}")
        print()
        print("=" * 60)
        print("\n")

    @classmethod
    def add(cls):
        system("cls")
        customer_created = False
        while not customer_created:
            ff.print_ribbon("Create New Customer")
            name = ff.input_str("Enter Customer Name: ")
            job = ff.input_str("Enter Occupation / Class: ")
            a_word = ff.a_or_an(job)
            print()
            print(f"You are {name} and you are {a_word} {job}")
            print("Is this information correct?")
            choice = ff.yes_or_no()
            print()
            if choice == "1":
                print("Welcome to the forge, adventurer!")
                Customer(name, job)
                cls.update_clist()
                customer_created = True
            elif choice == "2":
                print("Would you like continue creating an account or exit?")
                choice2 = ff.yes_or_no()
                if choice2 == "2":
                    print("Understood")
                    customer_created = True
                elif choice2 == "1":
                    system("cls")
                    customer_created = False
        print()

    @classmethod
    def edit(cls):
        system("cls")
        customer_edited = False
        while not customer_edited:
            ff.print_ribbon("Edit Existing Account")
            cls.view()
            while True:
                cid = ff.input_int("Enter Account ID to edit: ")
                if cid in super().customer_list.keys():
                    cname = ff.input_str("Enter Name: ")
                    cclass = ff.input_str("Enter Class/Occupation: ")
                    a_word = ff.a_or_an(cclass)
                    print()
                    print(f"The account is for {cname}, {a_word} {cclass}")
                    print("Is this information correct?")
                    choice = ff.yes_or_no()
                    if choice == "1":
                        print("\nAccount successfully edited")
                        super().customer_list[cid] = (cname, cclass)
                        cls.update_clist()
                        customer_edited = True
                        break
                    else:
                        print("Would you like continue editing accounts?")
                        choice2 = ff.yes_or_no()
                        if choice2 == "2":
                            print("Understood")
                            customer_edited = True
                            break
                        elif choice2 == "1":
                            system("cls")
                            ff.print_ribbon("Edit Existing Accounts")
                            cls.view()
                            customer_edited = False
                else:
                        ff.error("Account not found")

    @classmethod
    def delete(cls):
        system("cls")
        account_deleted = False
        max_len = len(super().customer_list)
        while not account_deleted:
            ff.print_ribbon("Delete Existing Account")
            cls.view()
            while True:
                cid = ff.input_int("Enter Account ID to delete: ")
                if cid in super().customer_list.keys():
                    pname = super().customer_list[cid][0]
                    print()
                    print(f"You are deleting {pname}")
                    print("Is this information correct?")
                    choice = ff.yes_or_no()
                    if choice == "1":
                        for i in range(cid, max_len):
                            super().customer_list[i] = super().customer_list[i + 1]
                        del super().customer_list[max_len]
                        print("\nAccount successfully deleted")
                        cls.ccode -= 1
                        cls.update_clist()
                        account_deleted = True
                        break
                    else:
                        print("Would you like continue deleting accounts?")
                        choice2 = ff.yes_or_no()
                        if choice2 == "2":
                            print("Understood")
                            account_deleted = True
                            break
                        elif choice2 == "1":
                            system("cls")
                            ff.print_ribbon("Delete Existing Account")
                            cls.view()
                            account_deleted = False
                else:
                    ff.error("Account not found")

def login_menu():
    system("cls")
    ff.main_ribbon("VENZ's BATTLEFORGE")
    print("Greetings! Are you a Customer or an Admin?")
    print()
    choice = ff.yes_or_no("Customer (Regular Log in)", "Admin (Manage Store)")
    if choice == "1":
        main()
    elif choice == "2":
        admin_menu()

def admin_menu():
    system("cls")
    programRunning = True
    while programRunning == True:
        ff.main_ribbon("VENZ's BATTLEFORGE")
        print("Welcome Admin, how can I help you?\n")
        choiceAction = ff.complex_choice("Arsenal Management", "Account Management", "Generate Sales Report", "Exit")
        if choiceAction == "1":
            system("cls")
            ff.print_ribbon("Arsenal Management")
            Product.view()
            print("Management Options:")
            choice = ff.complex_choice("Add Product", "Edit Product", "Delete Product", "Exit")
            if choice == "1":
                Product.add()
                ff.press_key()
            elif choice == "2":
                Product.edit()
                ff.press_key()
            elif choice == "3":
                Product.delete()
                ff.press_key()
            else:
                ff.press_key()
        elif choiceAction == "2":
            system("cls")
            ff.print_ribbon("Accounts Management")
            Customer.view()
            print("Management Options:")
            choice = ff.complex_choice("Add Account", "Edit Account", "Delete Account", "Exit")
            if choice == "1":
                Customer.add()
                ff.press_key()
            elif choice == "2":
                Customer.edit()
                ff.press_key()
            elif choice == "3":
                Customer.delete()
                ff.press_key()
            else:
                ff.press_key()
        elif choiceAction == "3":
            system("cls")
            ff.print_ribbon("Sales Report")
            Sale.generate_sales_report()
            ff.press_key()
        elif choiceAction == "4":
            ff.press_key("Exiting")
            programRunning = False

def main():
    system("cls")
    programRunning = True
    while programRunning == True:
        ff.main_ribbon("VENZ's BATTLEFORGE")
        print("Welcome Adventurer, how can I help you?")
        choiceAction = ff.complex_choice("Buy Weapon", "View Arsenal", "View / Add Accounts", "Exit")
        if choiceAction == "1":
            system("cls")
            Store.buyproduct()
            ff.press_key()
        elif choiceAction == "2":
            system("cls")
            ff.print_ribbon("Viewing Arsenal")
            Product.view()
            ff.press_key()
        elif choiceAction == "3":
            system("cls")
            ff.print_ribbon("Viewing Accounts")
            Customer.view()
            print("Would you like to add an account?")
            choice = ff.yes_or_no()
            if choice == "1":
                Customer.add()
            ff.press_key()
        elif choiceAction == "4":
            ff.press_key("Exiting")
            programRunning = False

Product.scan_plist()
Customer.scan_clist()
Sale.scan_slist()
login_menu()