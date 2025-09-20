# ---- VENZ RUNNEIL A. MILADO - BSIT - 1A ----

from os import system
from os import path
from time import sleep

#ff = function files

def get_path(file):
    curr_dir = path.dirname(__file__)
    file_path = f"{curr_dir}\{file}"
    return file_path

def main_ribbon(string):
    print("-=o=-" * 10)
    print("=" * 50)
    print()
    print(string.center(50))
    print()
    print("=" * 50)
    print("-=o=-" * 10)
    print()

def word_convert(string, mode):
    #stu = space to underscore
    if mode == "stu":
        if " " in string:
            return string.replace(" ", "_")
        else:
            return string
    #uts = underscore to space
    if mode == "uts":
        if "_" in string:
            return string.replace("_", " ")
        else:
            return string

def yes_or_no(pos = "Yes", neg = "No"):
    print(f"   [ 1 ] {pos}\n   [ 2 ] {neg}\n")
    while True:
        choice = input("Choice: ")
        if choice == "" or len(choice) != 1:
            error()
        elif choice in "12":
            return choice
            break
        else:
            error()
        
def complex_choice(arg1, arg2, arg3, arg4):
    print(f"   [ 1 ] {arg1}\n   [ 2 ] {arg2}\n   [ 3 ] {arg3}\n   [ 4 ] {arg4}\n")
    while True:
        choice = input("Enter Choice Action: ")
        if choice == "" or len(choice) != 1:
            error()
        elif choice in "1234":
            return choice
            break
        else:
            error()

def print_ribbon(string):
    print("-=o=-" * 10)
    print()
    print(string.center(50))
    print()
    print("-=o=-" * 10)
    print()

def a_or_an(string):
    try:
        if string[0].lower() in "aeiou":
            return "an"
        else:
            return "a"
    except:
        error()

def press_key(string = "Returning"):
    print()
    print("Press ENTER key to continue...", end = "")
    input()
    print(string, end = "")
    for i in range(3):
        print(".", end = '')
        sleep(0.7)
    print()
    system("cls")

def error(string = "Invalid Input"):
    sleep(0.3)
    print(f"\033[1A\033[K        {string}")
    sleep(1.25)
    print("\033[1A\033[K", end="")

def input_int(string):
    while True:
        try:
            return int(input(string))
        except:
            error("Value Error: Please enter proper value")

def input_str(string):
    while True:
        try:
            st_val = input(string)
            if len(st_val) <= 0:
                error("String cannot be empty")
            elif len(st_val) > 18:
                error("String cannot be more than 18 characters")
            else:
                return st_val
        except:
            error("Value Error: Please enter proper value")

def temporary_print(dictionary, code):
    print("\n\n\n")
    for i in dictionary.keys():
        print(f"{i} -> {dictionary[i]}")
    print(f"\n Current Code: {code}")
    print(f"max_len Value = {len(dictionary)}")