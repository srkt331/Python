print("Hello, this is srkt");

#print("Hello, World!");

# Store the final value of the variable in another variable
x = 5;
y=x;
print(y);
x = 10;
y = x; #final value of y
print(y);

print("Hi \"Python\" "); #double quotes are used to escape the double quote character
print('Hi \'Python\' '); #single quotes are used to escape the single quote character
print("Hi 'Python' ");
print("Patch: C:\\Users\\srkt"); #double backslash is used to escape the backslash character

print("Message1");

print("Message2");
print("---------------------------------")

print("Message1\n");
print("Message2");
print("---------------------------------")

print("Message1\n\nMessage2"); #\n is used to print the next message in a new line
print("---------------------------------")

print("Message1\tMessage2"); #\t is used to print the next message in a new tab space
print("---------------------------------")

print("Your Learning Path:\n\t -Python Basics\n\t -Data Engineering\n\t -AI");
print("---------------------------------")

print("""Your Learning Path:
\t -Python Basics
\t -Data Engineering
\t -AI""") #triple quotes are used to print the message in multiple lines

name = "srkt"
language = "Python"
print("My name is", name) #comma is used to print the variable value in the message
print(name, "is learning", language)
print(name, "wants to become",  language, "expert")

#input() function is used to take input from the user

name = input("enter your name: ")
print("Hello", name)