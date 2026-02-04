 #proceddural programing paradigm:n reverse order
 #functional programing paradigm:
# # write a program to print the string in reverse order
# str1=input("enter a string: ")
# print(str1[::-1])
# #writen a program wwhich will take integer and printwhether it is even or odd.
# num=int(input("enter a number:"))
# if num%2==0:
#     print("even")
# else:
#     print("odd")
# # write a program which will grreet you.
# print("hello.shalini.!")
#functinal programming pradigm:
#write a program to print the string in reverse order
# def rev_string(str1):
#     print(str1[::-1])
# rev_string("navya")
# rev_string("bunny")
# #writen a program wwhich will take integer and printwhether it is even or odd.
# def even_or_odd(num):
#     if num%2==0:
#         print("even")
#     else:
#         print("odd")
# even_or_odd(33)
# even_or_odd(22)

# # write a program which will grreet you.
# def greet():
#     print("hello shalini")
# greet() #call to the function
#----------------------practice----------------------------
#1)write a function which prints table of any number.
# def get_table(num):
#     for i in range(1,11):
#         print(f"{num}*{i}={num*i}")
# get_table(5)
#2) write a fuction which will print alphabetic charecters ascii code
# def print_ascil():
#     for i in range(ord("A"),ord("Z")+1):
#         print(chr(i),":",(i))
# print_ascil()
#3)wtie a function which does concatinnation of two different strings
# def concatination(s1,s2):
#     print(s1 + s2)
# concatination("hello "," world")

# #4)write a function which will conver any string to title string.
# def title(s1):
#     print(s1.title())
# title("hello navya sri how are you")
# #5)write a function which will print todays date.

import datetime
def todate():
    print(datetime.time())
todate()

# print(datetime.datetime.today())
# write a function which will take two different numbers as attributes and priint sum mutiliation division and substraction.
# def attribute(a,b):
#     print("sum {a+b}\n sub {a-b}\n mut {a*b}\n div {a/b}")
def operations(a, b):
    print("Sum:", a + b)
    print("Subtraction:", a - b)
    print("Multiplication:", a * b)
    print("Division:", a / b)

operations(10, 5)

# write a function which will take a number and find if the number is even or odd int or float.
def check_number(n):
    if isinstance(n, int):
        print("Integer number")
        if n % 2 == 0:
            print("Even")
        else:
            print("Odd")
    elif isinstance(n, float):
        print("Float number")
    else:
        print("Not a number")

check_number(10)
check_number(3.5)

#write a function which will take a tuple as an attribute and find the mode of it.
# tp=(1,2,1,4,6,8,7,4,1,1,9,11,100,8,9,9,3,9,5,7,9)
# def get_mode_of_tup(tup1:tuple):
#     final_num_count=0
#     num=None
#     for i in tup1:
#         num_count=tup1.count(i)
#         if final_num_count<num_count:
#             final_num_count =num_count
#             num=i
#         else:
#             pass
#     print(f"{num}is mode of tuple and appered {final_num_count} time")    
# get_mode_of_tup(tp)