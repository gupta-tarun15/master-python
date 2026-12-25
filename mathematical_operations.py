print ("My Age is: " + str(41));
print (45 + 5);
print (55-5);
print (6*729);
print (6/3);
print(6//3); #floor division
print(6%3); #modulus operator
print(6**3); #exponentiation operator
print(6**0.5); #square root operator

#Tell me the difference between square root and exponentiation operator. The square root operator is used to find the square root of a number, while the exponentiation operator is used to raise a number to a power. For example, 6**0.5 calculates the square root of 6, while 6**3 calculates 6 raised to the power of 3.
print(6**0.5); #square root operator
print(6**3); #exponentiation operator

print(type(6//3));

weight = 70.5   
height = 1.75
bmi = weight/(height**2)
print(bmi);

print ("BMI is :" + str(round(bmi, 5)));

print (round(3.4));
print (round(3.5));
print (round(3.6));
print (round(3.14159, 3));

#Assignment operators are used to assign values to variables. The most common assignment operator is the equal sign (=), which assigns the value on the right to the variable on the left. 
#Other assignment operators include +=, -=, *=, /=, //=, %=, and **=, which perform an operation on the variable and then assign the result back to that variable.

value = 10
# This adds 5 to the value of 'value'
value += 5 # value = value + 5
# This subtracts 3 from the value of 'value'
value -= 3 # value = value - 3
# This multiplies the value of 'value' by 2
value *= 2 # value = value * 2
# This divides the value of 'value' by 4
value /= 4 # value = value / 4
# This performs floor division on the value of 'value' by 2
value //= 2 # value = value // 2
# This calculates the remainder when the value of 'value' is divided by 3
value %= 3 # value = value % 3
# This raises the value of 'value' to the power of 2
value **= 2 # value = value ** 2
print(value)

#f-strings are a way to format strings in Python.
# They allow you to embed expressions inside string 
# literals, using curly braces {}. The expressions 
# are evaluated at runtime and formatted using the format() protocol.
# F-strings are prefixed with the letter 'f' or 'F' before the opening quotation mark.

score = 95;
height = 1.75;
is_winning = True;  
print(f" My score is: {score}, My height is: {height} and my chances of winning a game are: {is_winning}");
print(f"The value of 'value' is: {value}")

#What should be the next topic to learn after mathematical operations? The next topic to learn after mathematical operations could be control flow statements, which include conditional statements (if, elif, else) and loops (for, while). These concepts allow you to control the execution of your code based on certain conditions and repeat actions multiple times.

#Exercise: Create a simple calculator that takes two numbers and an operator (+, -, *, /) as input from the user and performs the corresponding operation. Use f-strings to display the result.
print("Welcome to the tip calculator!");
input_bill = float(input("What was the total bill?"));
input_tip_percentage = int(input("How much tip would you like to give?"));
input_number_of_people = int(input("How many people to split the bill?"));
tip_percentage_amount = float(input_bill * (input_tip_percentage/100));
Total_bill_with_tip = input_bill + tip_percentage_amount;
bill_per_person = round(Total_bill_with_tip / input_number_of_people, 2);
print (f"Each person has to pay : {bill_per_person}");