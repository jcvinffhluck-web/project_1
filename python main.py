name = input("whats your name?")
age = int(input("how old are you?"))


age= age + 1

print(f"hello {name}")
print("happy birthday")
print(f"you are {age} years old")
#madlibs game

noun1 = input("enter a noun:")
noun2 = input("enter a noun:")
noun3 = input("enter a noun:")
adjective1 = input("enter a adjective:")
adjective2 = input("enter a adjective:")
adjective3 = input("enter a adjective:")
print(f"i visited {noun1} on dec 25")
print(f"i saw lot of {noun2},{adjective1}with toy eiffel tower")
print(f" i saw lot of{adjective2} ")
print(f"i saw {noun3} ")
print(f"i had {adjective3} time")

#calculator
#python calculator

operator = input("enter an operator (+,*,-,/): ")
x = float(input("enter a number for x: "))
y = float(input("enter a number for y: " ))

if operator == '+':
    print(x+y)
elif operator == '*':
    print(x*y)
elif operator == '-':
    print(x-y)
elif operator == '/':
    print(x/y)
else:
    print("please enter a valid operator")

#python weight converter

weight = float(input("please enter your weight: "))
height = float(input("please enter your height: "))

unit_weight = (input("please enter your for your weight lb/kg "))
unit_height = (input("please enter your for your height cm/foot "))

if unit_weight == 'lb':
    weight = weight * 0.454
elif unit_weight == 'kg':
    weight = weight
else:
    print("please enter a valid weight")


if unit_height == 'foot':
    height = height * 30.48

elif unit_height == 'cm':
    height = height
else:
    print("please enter a valid height")

bmi = weight / (height * height ) * 10000

print(bmi)

if bmi < 18.5: print("you are underweight")
elif bmi < 25: print("you are normal")
elif bmi < 28: print("you are overweight")
elif bmi < 30: print("you are obese")

# or
# and
# not

temp = 20
is_raining = True

if temp <= 20 and not is_raining:
    print("joe is gonna play football")
else:
    print("we are not gonna play football")

# this is my very first code
#strings

print("i like cola")
print("its really good")
first_name = "Vinffhluck"
last_name = "Jaferson vinish lal"
print(f"My name is {first_name }")

#integers
age = 20
print(f"i am {age} years old")

#float
loan = 40.5
loan_paid = 20.92
print(f"the total loan amount is : {loan}")
print(f"And the loan amount paid is : {loan_paid}")

#boolean

borrow = False
student = False
low_income = True

if borrow or student and low_income:
  print(f"you get low intrest rate")
else:
    print("you get usal intrest rate")

#input method

name = input("whats your name?:")

print(f"hello {name} (:")

reply = input("how are you?")

if reply.strip().lower() == 'good':
    print("great have a nice day")
else:
    print("hope tommrrow would be a good day for you")

date = int(input("enter the date you have been born: "))
month = int(input("enter the month you have been born: "))
year = int(input("enter the year you have been born: "))

if year == 2007 and month == 12 and date <= 11 :
    print("you are not an adult yet")
elif year <= 2007 and month <= 12 and date <= 31 :
    print("you are an adult")
else:
    print("you are a child")

#phone_number = input("Enter your phone number: ")

#result = phone_number.count("-")

#result = phone_number.replace(" ","-")
#print(result)

name = input("What is your name? (username mustnot be more than 12 characters,"
             " must not contain spaces and must not contain digits)")

if len(name) <= 12 and name.isalpha() == True :
    print(f"hallo {name} ")
else:
    print(f"username mustnot be more than 12 characters,"
          f" must not contain spaces and must not contain digits "
          f"enter a vaild username")
#name = input("What is your name?: ")

#result = name.isdigit()
#result = name.isalpha()
#print(result)

credit_card = "1234-5678-9012-3456"



print(f"XXXX-XXXX-XXXX-{credit_card[-4::]}")

price1 = 10.20
price2 =19.3892
price3 = 67.323

print(f"price 1 is {price1:10}")
print(f"price 2 is {price2:>10}")
print(f"price 3 is {price3:.1f}")

#timer stop times

import time

my_time = int(input("enter timer seconds: "))

if my_time > 0:
    for x  in range(my_time , 0 , -1):
        seconds = x % 60
        minutes = int(x / 60) % 60
        hours = int(x / 3600) % 24
        days = int(x / 86400)
        print(f"{days}:{hours:02}:{minutes:02}:{seconds:02}")
        time.sleep(1)
    print("times up")
else:
    print("enter a number greater than 0")
#nested loops
rows = int(input("enter number of rows: "))
cols = int(input("enter number of columns: "))
symbols = input("enter symbols: ")
for x in range(rows):
    for y in range(cols):
        print(symbols, end=" ")
    print()
#collection
#list
#set
#tuple

drinks = ["cola", "milk"]

drinks.append("fanta")
drinks.remove("milk")
drinks.insert(0, "cocnut")
drinks.sort()
#drinks.reverse()
print("cola" in drinks)
#print(drinks)

foods = []
prices = []
total = 0
while True:
    food = input("enter food you wanna purchase (press q to quite): ")
    if food.lower() == "q":
        break
    else:
        price = float(input(f"enter the price of the {food}: "))
        foods.append(food)
        prices.append(price)
print("-------Thats your shopping carts-------")

for food in foods:
    print(food, end=" ")
print()
total = sum(prices)
print(total)




for question in questions:
    print("-----------------------")
    print(question)
    for option in options[question_num:]:
        print(option)



    guess = input("Enter your guess: ").upper()
    if guess == answers[question_num]:
        score += 1
        guesses.append(guess)
        print("You got it!")
    else:

        print("Sorry, you did not guess the correct answer!")
    question_num += 1



menu = {"pizza" : 5.99,
       "cupcake" : 2.99,
       "cola" : 3.99,
       "popcorn" : 6.99}

cart = []

total = 0

print("________MENU_______")

for key, value in menu.items():
    print(f"{key:10}: ${value:.2f}")

while True:
    food = input("How what food would you like? ").lower()
    if food == 'q':
        break
    elif menu.get(food) is not None:

        cart.append(food)


for food in cart:
    total += menu.get(food)
    print()
    print(food , end= ' ')

print(f"Your total is {total}")


import random
numberofguesses = 0
lowest_num =1
highest_num =50
answer = random.randint(lowest_num,highest_num)

while True:
    guess = int(input("Guess a number: "))
    if guess == answer:
        print("Correct!")
        break
    elif guess > answer:
        print("You guessed too high!")
        numberofguesses += 1
    elif guess < answer:
        print("You guessed too low!")
        numberofguesses += 1

print(f" it took you {numberofguesses} gusses the correct answer!")



import random



while True:
    options = ("rock", "paper", "scissors")
    computer = random.choice(options)
    score = 0
    computer_score = 0
    guess = input("rock, paper or scissors: ")
    if guess == "rock" and computer == "scissors":
        print("You win!")
        score += 1
    elif guess == "q":
        break
    elif guess == computer:
        print("its a tie")
    elif guess == "paper" and computer == "rock":
        print("You win!")
        score += 1
    elif guess == "scissors" and computer == "paper":
        print("You win!")
        score += 1
    else:
        print("you lose")
        computer_score += 1


print(f"Your score is: {score}")
print(f"Computer score is: {computer_score}")
if score == computer_score:
    print(" the game ended in a tie")
elif score > computer_score:
    print("you win")
else:
    print("you lose")

import time



def count( start, end):
    for x in range(start , end+1, 2):
        y = x * 2
        time.sleep(0.5)
        print(x,end = " ")
        print(y, end =")" )


count(-10, 10)

def adress(**kwargs):
    for key,value in kwargs.items():
        print(f"{key} : {value}")


adress(street="im lichtenfelde 72",city="paderborn",state="NRW",country="germany")


def shipping_label(*args, **kwargs):
    for arg in args:
        print(arg , end=" ")
    print()
    for kwarg in kwargs.values():
        print(kwarg)


shipping_label("vinnfhluck" , " jaferson",
               street="im lichtenfelde 72",city="paderborn",state="NRW",country="germany")

grades = {"Andrew":"D", "Bobby": "F", "Krish": "A"}

student = input("What is your name? ")

if student in grades:
    print(f"Hello {student}, your score is {grades[student]}")

else:
    print(f"hallo {student} your name is not found on the list")

email = input("Enter your email: ")



if "@" in email and "." in email:
    print(f"Your email {email} is valid")
else:
    print(f"Your email {email} is not valid")



grades = [85, 42, 79, 90, 56, 61, 301]
passing_grades = [grade for grade in grades if grade >= 60]

print(passing_grades)


grades = [40, 50, 62, 59, 90, 20]

passing_grade = [grade for grade in grades if grade >= 60]

print(passing_grades)




balance = 0

def show_balance():
    print(f"Your balance is ${balance}")

def deposit():
    global balance
    amount = input("Enter your amount: ")
    if not amount.isdigit():
        print("Sorry, you can only enter numbers")

    else:
        amount = int(amount)
        if amount < 0:
            print("Sorry, you cannot deposit negative amount")
        else :
            balance += amount
            print(f"${amount} deposited successfully")
            print(f"Your current balance is ${balance}")
def withdraw():
    global balance
    amount = int(input("Enter the amount you want to withdraw: "))
    if amount < 0:
        print("Sorry, you cannot withdraw negative amount")
    elif amount > balance:
        print(f"Sorry, you cannot withdraw more than your current balance of {balance}")
    else:
        balance -= amount
        print(f"Your current balance is ${balance}")


is_running = True
while is_running:
    print("Welcome to the Sparkasse ATM ")

    print("**********************")
    print()

    print("1. show balance")
    print("2. deposit")
    print("3. withdraw")
    print("4. exit")

    choice = int(input("Enter your choice: "))
    if choice == 1:
        show_balance()
    elif choice == 2:
        deposit()
    elif choice == 3:
        withdraw()
    elif choice != 1 or 2 or 3 or 4:
        print("select an number between 1 and 4")
    elif choice == 4:
        is_running = False
        print("Thank you for using Sparkasse ATM")
        break


import random

balance = 1000

first = ("💸","👀","💁")
first_try = random.choice(first)

second = ("💸","👀","💁")
second_try = random.choice(second)

third = ("💸","👀","💁")
third_try = random.choice(third)

def withdraw():
    global balance
    amount = int(input("Enter the amount you want to withdraw: "))
    if amount < 0:
        print("Sorry, you cannot withdraw negative amount")
        main()
    elif amount > balance:
        print(f"Sorry, you cannot withdraw more than your current balance of {balance}")
        main()
    else:
        balance -= amount
        print(f"Your current balance is ${balance}")
        main()


def tryit():
    global balance
    first = ("💸", "👀", "💁")
    first_try = random.choice(first)

    second = ("💸", "👀", "💁")
    second_try = random.choice(second)

    third = ("💸", "👀", "💁")
    third_try = random.choice(third)

    for first in first_try:
        print(first, end= ' ')
    for second in second_try:
        print(second, end= ' ')
    for third in third_try:
        print(third, end= ' ')
        if first == second == third == "💸":
            print("you won $500")
            balance = balance + 500
        else:
            print("you lost $100")
            balance = balance - 100
        play_again = input("Do you want to play again? (y/n): ")
        if play_again == "y":
            tryit()
        else:
            main()
def main():

    is_running = True
    while is_running:
        global balance


        print("1. show balance")
        print("2. play")
        print("3. withdraw")
        print("4. exit")
        choice = int(input("Enter your choice: "))
        if choice == 1:
            print(balance)
            main()
        elif choice == 2:
            tryit()
        elif choice == 3:
            withdraw()
        elif choice != 1 or 2 or 3 or 4:
            print("select an number between 1 and 4")
        elif choice == 4:
            is_running = False
        print("Thank you for using Sparkasse ATM")
        break




if __name__ == "__main__":
    main()
import random
import string

chars =string.punctuation + string.digits + string.ascii_letters + " "
chars = list(chars)
key = chars.copy()

random.shuffle(key)
plain_text = input("enter messsage to enycrypt: ")
cipher = ""

for letter in plain_text:
    index = chars.index(letter)
    cipher = key[index]
    print(cipher, end="")

import random

hangman_art = {0: ("   ",
                                   "   ",
                                   "   "),
                             1: (" o ",
                                   "   ",
                                   "   "),
                             2: (" o ",
                                   " | ",
                                   "   "),
                             3: (" o ",
                                   "/| ",
                                   "   "),
                             4: (" o ",
                                  "/|\\",
                                   "   "),
                              5: (" o ",
                                   "/|\\",
                                   "/  "),
                              6: (" o ",
                                   "/|\\",
                                   "/ \\")}

words = ("apple", "orange", "banana" , "coconut", "pineapple")
answer = random.choice(words)
wrong_guesses = 0


def display_hangman():
    global wrong_guesses
    for wrong_guess in hangman_art[wrong_guesses]:
        print(wrong_guess)
def main():
    global wrong_guesses
    hint = len(answer) * "_"
    while True:
        global reply
        display_hangman()

        print(hint)
        reply = input("enter your guess: ")
        if reply in answer:
            for i in range(len(answer)):
                if answer[i] == reply:
                    hint = hint[:i] + reply + hint[i+1:]
            print(hint)
        else:
            print("Wrong!")
            wrong_guesses += 1

        if hint == answer:
            print("You win!")
            break

        if wrong_guesses == 6:
            display_hangman()
            print("You lost!")
            print("Answer was:", answer)
            break

main()

class student:
    age = 17
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def looks(self):
        print(f"{self.name} is looking good at age {self.age}")


student1 = student("nila", 19)
student2 = student("vin", 20)
print(student1.looks())
print(student2.name)

import math


class shape:
    def area(self):
        pass

class circle (shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return math.pi * self.radius * self.radius

class square (shape):
    def __init__(self, side):
        self.side = side

    def area(self):
        return self.side * self.side

class triangle (shape):
    def __init__(self, base, height):
        self.base = base
        self.height = height

    def area(self):
        return self.base * self.height

shapes = [square(2), triangle(2,4), circle(2)]

for shape in shapes:
    print(f"{shape.area()} cm^2")
import os

file_path = ".venv/test.text"

if os.path.exists(file_path):
    print("file exists")
else:
    print("file does not exist")

import json
import csv

file_path = ("output.csv")

employees = [["Name", "Age", "Job"],
["Spongebob", 30, "Cook"], ["Patrick", 37, "Unemployed"], ["Sandy", 27, "Scientist"]]


try:
    with open(file_path,"w") as csv_file:
        writer = csv.writer(csv_file)
        for employee in employees:
            writer.writerow(employee)


except FileExistsError:
    print("File already exists")
import datetime
import time
import pygame

today = datetime.datetime.now()
now = today.strftime("%H:%M:%S  %d-%m-%Y")
print(now)
import datetime
import time
import pygame

pygame.mixer.init(1)
