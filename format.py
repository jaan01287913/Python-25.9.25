name = "python"
version = "3.15"
print(name)
print("my fav lang is ", name)
#my fav lang python and it's version is 3.15
print('my fav lang',name,"it's version is",version)
#str.format
print("my fav lang {} it's version is {}".format(name,version))
print("my fav lang {} it's version is {}".format(version,name))
#f-string
print(f"my fav lang {name} it's version is {version}")
name = "Harshitha"
age = "17"
print(name)
print("my name is {}, my age is {}".format(name,age))
print(f"my name is {name}, my age is {age}")
print("python","python",sep="@?@")
print("rk",end="\t")
print("rk",end="\t")
print("hello")
name = input("enter your name: ") #input type always gives str type even if you give other types 
print(type(name),name)
#type casting 
a = int(input("enter a value"))
print(type(a),a)
#int should not be given float
