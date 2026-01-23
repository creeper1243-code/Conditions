import random

age = random.randint(1, 100)

print(age < 35)

if age < 35:
    print("you are younger than 35")

if age == 35:
    print("you are 35")

if age > 35:
    print("you are older than 35")

print(age)

testAge = 13
if testAge >= 14:
    print("you are 14 or older")

if testAge <= 14:
    print("you are 14 or younger")

if testAge != 14:
    print("your not 14😡😡")

personAge = 67
if personAge > 60:
    #print("you are older than 60")
    if personAge < 70:
        #print("you are younger than 70")
        print("you in between of 60 and 70")

if  60 < personAge < 70:
    print("you in between of 60 and 70")

if "five" == "five":
    print("hi")

if "5" == 5:
    print("hello thiere")

things = "there are 2 books and food on the table"
if "food" in things:
    print("you like food because you bigback")

if "caca" not in things:
    print("you dont caca on table")