#Write a program to check whether the given number is in between 1 and 100 or not.

number =int(input("Enter the number = "))

if number <= 100:
    print("It is between 1 to 100.")
else:
    print("It is not between 1 and 100.")




#Check whether the user input number is even or odd and display it to user.

num = int(input("Enter the number:"))

if (num % 2 == 0):
    print("It is even")
else:
    print("It is odd")




#Write a program that asks the user for a number in the range of 1 to 12. 
#The program should display the corresponding month, where 
#1=january, 2=february,3=march,4=april,5=may,6=june,7=july, 
#8=august,9=september,10=october,11=november,12=december. The program should display an error 
#message if the user enters a number that is outside the range of 1 to 12


months = ["January", "February", "March", "April", "May", "June",
          "July", "August", "September", "October", "November", "December"]

num = int(input("Enter a number (1-12): "))

if 1 <= num <= 12:
    print(months[num - 1])
else:
    print("Error: Number must be between 1 and 12")





#4. A school has following rules for grading system:
#a. Below 25 - F
#b. 25 to 45 - E
#c. 45 to 50 - D
#d. 50 to 60 - C
#e. 60 to 80 - B
#f. Above 80 - A
#Ask user to enter marks and print the corresponding grade.


marks = int(input("Enter the marks = "))

if marks >= 80:
    print("Your grade is \"A\"")
elif marks >= 60:
    print("Your grade is \"B\"")
elif marks >= 50:
    print("Your grade is \"c\"")
elif marks >= 45:
    print("Your grade is \"D\"")
elif marks >= 25:
    print("Your grade is \"E\"")
elif marks <= 25:
    print("Your grade is \"F\"")
else:
    print("You Failed!!")   




#Write a program to check whether a number is divisible by 7 or not.

num = int(input("Enter a number: "))

if num % 7 == 0:
    print("The number is divisible by 7")
else:
    print("The number is not divisible by 7")




#Write a program to accept two numbers and mathematical operators and perform operation accordingly.
#Like:
#Enter First Number: 7
#Enter Second Number : 9
#Enter operator : +
#Your Answer is : 16

a = int(input("Enter First Number: "))
b = int(input("Enter Second Number: "))
op = input("Enter operator: ")

if op == '+':
    print("Your Answer is:", a + b)

elif op == '-':
    print("Your Answer is:", a - b)

elif op == '*':
    print("Your Answer is:", a * b)

elif op == '/':
    if b == 0:
        print("Cannot divide by zero")
    else:
        print("Your Answer is:", a / b)

else:
    print("Wrong operator")




# Write a Python program to check car loan eligibility:Salary >= 50,000 and Credit Score >= 700: "Eligible" Otherwise: "Not Eligible"

salary = int(input("Enter salary: "))
score = int(input("Enter credit score: "))

if salary >= 50000:
    if score >= 700:
        print("Eligible")
    else:
        print("Not Eligible")
else:
    print("Not Eligible")



#Write a Python program that takes an integer input n n. From given number, check if it is divisible by both 3 and 5, and print "FizzBuzz" 
#if true. 
#If the number is divisible only by 5, print "Buzz." If it is 
#divisible only by 3, print "Fizz." 
#Finally, if the number is not divisible by either 3 or 5, 
#print the number itself.

n = int(input("Enter number: "))

if n % 3 == 0 and n % 5 == 0:
    print("FizzBuzz")

elif n % 3 == 0:
    print("Fizz")

elif n % 5 == 0:
    print("Buzz")

else:
    print(n)





#Write a Python program that takes a character input and checks whether it is a vowel or consonant.

ch = input("Enter a character: ")

if ch == 'a' or ch == 'e' or ch == 'i' or ch == 'o' or ch == 'u':
    print("Vowel")
elif ch == 'A' or ch == 'E' or ch == 'I' or ch == 'O' or ch == 'U':
    print("Vowel")
else:
    print("Consonant")




#Write a Python program to input marks and determine the grade based on the following conditions:
#90-100: A
#80-89: B
#70-79: C
#Below 70: Fail

marks = int(input("Enter marks: "))

if marks >= 90 and marks <= 100:
    print("A")
elif marks >= 80 and marks <= 89:
    print("B")
elif marks >= 70 and marks <= 79:
    print("C")
else:
    print("Fail")




#Write a Python program to categorize a person’s age:
#Age < 13: Child
#13 <= Age <= 19: Teenager
#Age > 19: Adult

age = int(input("Enter age: "))

if age < 13:
    print("Child")
elif age >= 13 and age <= 19:
    print("Teenager")
else:
    print("Adult")




#Write a Python program to check if a given character is uppercase, lowercase, or a digit.

ch = input("Enter a character: ")

if ch.isupper():
    print("Uppercase letter")

elif ch.islower():
    print("Lowercase letter")

elif ch.isdigit():
    print("Digit")

else:
    print("Special character")





#Write a Python program that takes a color as input ("Red", "Yellow", "Green") and outputs the corresponding action ("Stop", "Get Ready", "Go").
 
color = input("Enter color (Red, Yellow, Green): ")

if color == "Red":
    print("Stop")

elif color == "Yellow":
    print("Get Ready")

elif color == "Green":
    print("Go")

else:
    print("Invalid color")





#Write a Python program to check eligibility for a job based on age and experience:
#Age > 18 and Experience >= 2 years: Eligible
#Otherwise: Not Eligible

age = int(input("Enter age: "))
exp = int(input("Enter experience in years: "))

if age > 18 and exp >= 2:
    print("Eligible")
else:
    print("Not Eligible")





#Write a Python program to give advice based on the temperature:
#Temperature > 30°C: "It's hot, stay hydrated!"
#Temperature between 15-30°C: "Enjoy the weather!"
#Temperature < 15°C: "It's cold, wear warm clothes!"

temp = int(input("Enter temperature: "))

if temp > 30:
    print("It's hot, stay hydrated!")
elif temp >= 15 and temp <= 30:
    print("Enjoy the weather!")
else:
    print("It's cold, wear warm clothes!")





#Write a Python program that takes a menu option ("Pizza", "Burger", "Pasta") and prints its price:
#Pizza: $10
#Burger: $7
#Pasta: $8

item = input("Enter menu item (Pizza, Burger, Pasta): ")

if item == "Pizza":
    print("Price: $10")

elif item == "Burger":
    print("Price: $7")

elif item == "Pasta":
    print("Price: $8")

else:
    print("Invalid item")





#Write a Python program to select players based on height:
#Height >= 6 feet: Selected
#Height < 6 feet: Not Selected


height = float(input("Enter height in feet: "))

if height >= 6:
    print("Selected")
else:
    print("Not Selected")





#Write a Python program to check if a person is eligible to watch a movie based on their age:
#Age >= 18: Allowed
#Age < 18: Not Allowed

age = int(input("Enter age: "))

if age >= 18:
    print("Allowed")
else:
    print("Not Allowed")




#Write a Python program to check login credentials:
#Username: "admin", Password: "password123"
#If correct, print "Access Granted"; otherwise, print "Access Denied."

username = input("Enter username: ")
password = input("Enter password: ")

if username == "admin" and password == "password123":
    print("Access Granted")
else:
    print("Access Denied")






#Write a Python program that takes a month number (1–12) and outputs the corresponding season:
#12, 1, 2: "Winter"
#3, 4, 5: "Spring"
#6, 7, 8: "Summer"
#9, 10, 11: "Autumn"

month = int(input("Enter month number (1-12): "))

if month == 12 or month == 1 or month == 2:
    print("Winter")

elif month == 3 or month == 4 or month == 5:
    print("Spring")

elif month == 6 or month == 7 or month == 8:
    print("Summer")

elif month == 9 or month == 10 or month == 11:
    print("Autumn")

else:
    print("Invalid month")