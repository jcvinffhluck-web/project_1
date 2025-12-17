txt_date = "i like pizza"

file_path = "output.txt"

with open(file_path, "w") as file:
    file.write(txt_date)
    print(txt_date)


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
