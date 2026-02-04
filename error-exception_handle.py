# #different types of errors
# 1.SyntaxError
# print("hello"#missing the closing parenthesis
      
#     2.NameError
#     print(undeclared_variadble)

#     3 TypeError
#     result="2"+3

#     4 IndexError
#     lst=[1,2,3]
#     print(lst[5])

#     5 keyerror
#     d={"a":1}
#     print(d["b"])

#     6 ValueError
#     int("abc")

#     7 AttributeError
#     x=5
#     x.append(3)

#     8 zerodivisionerror
#     print(10/0)


#     9.modulenotfounderror(ImportError)

#     import non_existent_module

#     10 FileNotFoundError
#     open(non_existent_file.txt)

#     11 IndentationError
#           print("hello world")

#           
# 
################3error andexception handeling########################3

# What is an Exception?

# An Exception is a runtime problem that occurs while the program is running, and it can be handled using try-except.

# Examples of Exceptions:

# ZeroDivisionError

# ValueError

# TypeError

# IndexError

# KeyError
# #1.try-except block 
# try:
#     print(10/2)
# except ZeroDivisionError:
#     print("division by zero error occurred.")
  


#  2.try,except,else and finally block
try:
    print(15/5)
except ZeroDivisionError or TypeError as e:
   print("this is a error", e)
else:
    print(a)
finally:
    print("code is executed without any error")
num=int(input("enter a number: "))
try:
    a=20/num
except ZeroDivisionError e: