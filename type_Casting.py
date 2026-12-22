len("Hello");
len("12345");

#type casting - is the process f converting a variable from one data type to another.
print(int("123"));

print(float("123.456"));
print(str(123));

print("123" + "456"); # string concatenation
print(int("123") + int("456")); # integer addition

print(int("abc")); # This will raise a ValueError because "abc" cannot be converted to an integer.

print("Number of letters in your name: " + str(len(input("Enter your name: "))));

a = int("345")
print(a)
print(type(a))