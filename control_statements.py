
# Learning control statements in Python

#if else statements are used to execute a block of code based on a condition. 
# The if statement checks a condition, and if it evaluates to True, the code block 
# inside the if statement is executed. If the condition evaluates to False, 
# the code block inside the else statement is executed.

print ("Welcome to rollercoaster ride");
height = int(input(" Enter your height in cm: "));

if height >= 120:
    print("Your can ride the rollercoaster !!");
else:
    print("Sorry you have to grow taller before you can ride.");

#elif statements are used to check multiple conditions. If the first condition is False, the elif statement checks the next condition. If the condition evaluates to True, the code block inside the elif statement is executed.
age = int(input("Enter your age : "));
if age < 12:
    print("Pay $5");
elif age <= 18:
    print("Pay $7");
else:
    print("Pay $12");

# Comparison operators are used to compare two values. The result of a comparison is a boolean value (True or False). The most common comparison operators are: ==, !=, >, <, >=, <=.   
# Write me few examples of comparison operators in Python.
print(5 == 5)  # True
print(5 != 5)  # False
print(5 > 3)   # True
print(5 < 3)   # False
print(5 >= 5)  # True
print(5 <= 3)  # False

#Modulo operator is used to find the remainder of a division operation. The modulo operator is represented by the % symbol. For example, 5 % 2 will return 1, because when 5 is divided by 2, the remainder is 1.
print(5 % 4);
print(6 % 3);
print(10 % 3);

number = int(input("Enter the number :"));

if number % 2 == 0:
    print("The number is even");

else:
    print("The number is odd");

#Nested if else statements are used to check multiple conditions.
# A nested if statement is an if statement that is inside another if statement. 
# The inner if statement is only executed if the outer if statement evaluates to True.
#Example of nested if else statements in Python:
age = int(input("Enter your age : "));
if age >= 18:
    print("You are eligible for voting");
    citizenship = input("Are you a citizen of the country ? (yes/no) : ");
    if citizenship.lower() == "yes":
        print("You can vote)");
    else:
        print("You are not eligible for voting");
else:
    print("You are not eligible for voting");

print("Welcome to the rollercoaster ride");
height = int(input("Enter your height in cm: "));

if height >= 120:
    print("You can ride the rollercoaster!");
    age = int(input("Enter your age: "));
    if age < 12:
        print("You have to pay $5. ");
    elif age <= 18:
        print("You have to pay $7. ");
    else:
        print("You have to pay $12. ");
else:
    print("Sorry you have to grow taller before you can ride.");

#Multiple if statements are used to check multiple conditions. 
# Each if statement is independent of the others, and all of them will be 
# evaluated. If a condition evaluates to True, the code block inside that if statement will be executed.

print("Welcome to the rollercoaster ride");
height = int(input("Enter your height in cm: "));
if height >= 120:
    print("You can ride the rollercoaster!");
    age = int(input("Enter your age: "));
    if age < 12:
        click_photos = input("Do you want to click photos? (yes/no) : ");
        if click_photos.lower() == "yes":
            print("You have to pay $5 for the ride and $3 for the photos.");
        else:
            print("You have to pay $5 for the ride.");  
    elif age <= 18:
        click_photos = input("Do you want to click photos? (yes/no) : ");
        if click_photos.lower() == "yes":
            print("You have to pay $7 for the ride and $3 for the photos.");
        else:
            print("You have to pay $7 for the ride.");
    elif age > 18:
        if age >= 45 and age <=55:
            print("You can ride for free.");
        else:          
            click_photos = input("Do you want to click photos? (yes/no) : ");
            if click_photos.lower() == "yes":
                print("You have to pay $12 for the ride and $3 for the photos.");
        
else:
    print("Sorry you have to grow taller before you can ride.");




#Whats next - After learning control statements, the next topic to learn could be loops in Python. Loops allow you to execute a block of code multiple times based on a condition. The two main types of loops in Python are for loops and while loops.
#Loops are used to execute a block of code multiple times. The two main types of loops in Python are for loops and while loops. For loops are used to iterate over a sequence (like a list, tuple, or string) and execute a block of code for each item in the sequence. While loops are used to execute a block of code as long as a condition is True.