# import pyjokes

# print("Joke is :::")
# print(pyjokes.get_joke())

# print("""
# hello this is a multi line Poem...
#       twinkle twinkle Little star 
#       How I wonder What you are..
# """)

# this is a Python code to print the contents in a Directory.....
# import os

# def print_directory_contents(dir_path):
#     try:
#         entries = os.listdir(dir_path)  # list of names (files + subdirectories)
#         print(f"Contents of directory '{dir_path}':")
#         for name in entries:
#             print(name)
#     except Exception as e:
#         print("Error:", e)

# # Example usage:
# if __name__ == "__main__":
#     path = input("Enter the directory path: ")
#     print_directory_contents(path)
# ------------------Code Ends Here

# operators  > < >= <= == !=
# logical operators::::and, or,  not

# type function... to find the type of dataType of a variable you can use type()
# a = 2.5
# print(type(a))#float

# type casting... to cast one datatype to another ..provided it is posible.
# a = 5.41
# d=8
# b= int(a) 
# print(b)# it takes only 5 , the decimal values will be ignored
# c = str(a) 
# print(c,type(c)) # converts it to string
# e = float(d)
# print(e,type(e)) # 8.0 converts to float value


# to take the input from the user you can use input() function. this takes the input as str

# name = input("Enter your name: ");
# print("entered name is :",name);

# fistNum = int(input("Enter the firstNum:"))
# secondNum = int(input("Enter the SecondNum:"))
# print("First Number is::",fistNum)
# print("Second Number is::",secondNum)

# print("Sum of two given Numbers is ::",fistNum+secondNum)

# List and tuple
# List is to store the list and can incle any dataType of values
# myList = ["apple","ball","Cat"]
# print(type(myList)) #class 'list'
# myList
# myList2 = ["apple",2,False]
# print(type(myList2)) #class 'list'

# List methods
myList = ["apple","ball","Cat"]
print(myList)
myList.append("Dog") #this inserts the value at the last of the list
print(myList)