# types
name = "string"
print(type(name))

age = 15
print(type(age))

#str
print("Your Age is:" + str(age))
print(type(age))
age = str(age)
print(type(age))
#age = age +15 #this will give an error because age is now a string and cannot be added to an integer

#math

password = "1234abcd"
length = len(password)
print("The length of the password is: " + str(length))

if len(password) < 8:
    print("Password is too short")

text = """  
Python is easy to learn.
Python is powerful.
Many people love python.
"""
print(text.count("Python"))

#replace
date = "2024/06/15"
date = date.replace("/", "-")
print(date)

#transformations

price = "1234,56"
print(price.replace(",","."))

phone = "176-1234-56"
print(phone.replace("-","/"))
print(phone.replace("-",""))

price = "$1,299.99"
print(price.replace("$","").replace(",",""))

Mobile = "+49 (176) 123-4567"
print(Mobile.replace("+","00").replace(" ","").replace("(","").replace(")","").replace("-",""))

#Joint Transformations

first_name = "Shane"
last_name = "Warne"
full_name = first_name + " " + last_name
print(full_name)

#f-string

name = "Sachin"
age = 42
print(name + " is one of the Legendary Cricketer, " + name + " Retired from internation Cricket at " + str(age) + '.')
print(f"{name} is one of the Legendary Cricketer, {name} Retired from internation Cricket at {age}.")
print(f"2 + 3 = {2 + 3}")
print(f"{{This is Me}}")

#Split
A = "Adam-24-USA"
print(A.split("-"))

csv_file = "1234,Max,USA,1970-10-05,M"
print(csv_file.split(","))

#string repetition
print('ha'*3)
print("="*10)

#Indexing & Slicing

A = "Python"
print(A[0])
print(A[0:4])
print(A[-1])
print(A[1:])
print(A[0:4:2])

date = "2026-09-20"
print(date[0:4])
print(date[:4])
print(date[5:7])
print(date[8:])
print(date[-2:])

#Data Cleaning
name = '     Raju Yadav        '
print(name.lstrip())
print(name.rstrip())
print(name.strip())

data = "###abc###"
print(data.strip("#"))
print(len(data))
print(len(data.strip("#")))

#case conversion
text = 'python Programming'
print(text.lower())
print(text.upper())

search = 'Email '
data = ' emAil'

print(search.lower().strip() == data.lower().strip())

#searching

phone = "+49-176-12345"
print(phone.startswith("+91"))
email = "python@aol.com"
print(email.endswith("aol.com"))
file = "data_backup.csv"
print(file.endswith(".csv"))
print("@" in email)
Mobile = "91-987-7896-257"
other = "0091-987-7896-257"
print(phone[4:])
print(Mobile[3:])
print(phone.find("-"))
print(phone[phone.find("-"):])
print(phone[phone.find("-")+1:])
print(Mobile[Mobile.find("-")+1:])
print(other[other.find("-")+1:])

#Validation
country = "USA"
# country = "USA1" it will be False because of '1'
print(country.isalpha())

Phone = "00918976549987"
# Phone = "3.19" it will be False because of "."
print(Phone.isnumeric())