#Logical operators in Python are used to combine conditional statements. 
# The most common logical operators are: and, or, not.

#Examples of logical operators in Python:
a = 21;

if a > 10 and a < 20:
    print("a is in between 10 and 20");
elif a < 10 or a > 20:
    print("a is not between 10 and 20");

#not operator is used to reverse the logical state of its operand. If a condition is True, then the not operator will make it False, and vice versa.
a = False;
if not a: # how this evaluates to False because a is True, so not a is False, if a is False, so not a is True
    print("a is true");
else:
    print("a is false");

# What next topic should I learn after logical operators? After learning logical operators, the next topic to learn could be control flow statements, which include conditional statements (if, elif, else) and loops (for, while). These concepts allow you to control the execution of your code based on certain conditions and repeat actions multiple times.
# Tell me