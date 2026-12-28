#Transformatons

# replace()
text = "Hello, World!"
print(text.replace("World", "Python"))

phNo = "6354211456-54565465541-8546"
print(phNo.replace("-", ""))

#concat

fname = "Alice"
lname = "Johnson"
full_name = fname + " " + lname
print(full_name)

#fstring
age = 30
print("Full name: " +  fname+ lname+ ", Age: " + str(age))
print(f"Full name: {fname} {lname}, Age: {age}")
print(f"2+3 = {2+3}")

#split

text = "Hello, World!"
print(text.split("l"))

#string Multiple

text = "Hello, World!"  
print("ha"*2)

#indexing and slicing 

text = "Hello, World!"
print(text[0])  # Output: H
print(text[7:12])  # Output: World
print(text[:5])  # Output: Hello
print(text[7:])  # Output: World!
print(text[-6:])  # Output: World   
print(text[-6:-1])  # Output: World   


#Whitespace cleanup

#lstrip
text = "   Hello, World!   "
print(text.lstrip())  # Output: "Hello, World!   "

#rstrip
print(text.rstrip())  # Output: "   Hello, World!"

#strip
print(text.strip())  # Output: "Hello, World!"




#cleanCases

#upper
print(text.upper())  # Output: "   HELLO, WORLD!   "

#lower
print(text.lower())  # Output: "   hello, world!   "

#title
print(text.title())  # Output: "   Hello, World!   "

#capitalize
print(text.capitalize())  # Output: "   hello, world!   "




#search()
print(text.find("World"))  # Output: 7
print(text.find("Python"))  # Output: -1
print("World" in text)  # Output: True


#endswith()
print(text.endswith("World!"))  # Output: True
print(text.endswith("Python"))  # Output: False

#startswith()
print(text.startswith("Hello"))  # Output: True
print(text.startswith("Python"))  # Output: False

#in
email = "john.doe@example.com"
print("@" in email)  # Output: True




#Validation
text = "aaaa"
print(text.isalnum())  # Output: True
print(text.isalpha())  # Output: True
print(text.isdigit())  # Output: False
print(text.isnumeric())  # Output: True

num = "12345"
print(num.isnumeric())  # Output: True