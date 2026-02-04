# # # #functional programing:-
# # def add(x,y):
# #     print(x+y)
# # add(2,3)# positional
# # add(y=3,x=7)#key world
# # positional
# # keyword 
# # dewfalut  
# # def sub(a,b=2):
# #     print(a-b)
# # sub(12)
# # sub(12,6) 
# # variable length
# # variable length keyword
# # #                  #positional argument
# # # def student_info(firstname,lastname,age,contact):
# # #     print(f"my name is{firstname} {lastname}\n i am {age} years old\nmy contact number is {contact} ")
# # # student_info('navya','sri',45,8790409758)
# # #                   #keyword arguments
# # # def hakuna_matata(orginal:str,country:str,iswild:bool,usedfor:str,weight:int):
# # #     print("hello my name is navyasri")
# # #     print(f"i am from {country} {orginal}")
# # #     if iswild:
# # #        print("i am wild")
# # #     else:
# # #        print(f"iam not wild")
# # #     print(f"useed for {usedfor} purpose")
# # #     print(f"my weight is {weight}")
# # # hakuna_matata(weight=12,iswild=False,country="iandia",orginal="africa",usedfor="medicine")

# # #             #default arguments 
# # # def greet(name="buddy"):
# # #     print(f"hello {name}")
# # # greet()
# # # greet("navyasri")
# # #      #variable legth arguments
# # # def addition(*args:int):
# # #     print(sum(args))
# # # addition(1,2,3,4,5,6,7,8)
# # # def get_only_ints(*args):
# # #     for i in args:
# # #         if type(i)==float:
# # #             print(i)
# # #         else:
# # #             pass
# # # get_only_ints(1,2.2,3,'jemimah',5 )

# # # def get_only_ints(*args):
# # #     for i in args:
# # #         if isinstance(i, int):
# # #             print(i)

# # # get_only_ints(1, 2.2, 3, 'jemimah', 5)

# #      #keyword variable length arguments
# # # def get_my_marks(**kwargs):
# # #     for i,j in kwargs.items():
# # #         print(i,j)
# # # get_my_marks(sumi=22,neha=37,fara=88,navitha=234,navua=8734)
# # write a function which prints the vowels from the give argument
# # def vowels_frome_string(values):
# #    for i in values:
# #       if i in 'aeiouAEIOU':
# #          print(i, end='')
# #       else:
# #         pass
# # vowels_frome_string("python wayu")
# #write a function to print  the prime number
# def prime_number_comprehension(num):
#     if num>1 and all(num%i!=0 for i in range(2,num)):
#         print(f"{num} is a prime number")

#     else:
#         print(f"{num} is not a prime number")
# prime_number_comprehension(7)
# ✔️ num > 1

# Prime numbers must be greater than 1

# Example: 0 and 1 are NOT prime

# ✔️ all(num % i != 0 for i in range(2, num))

# Let’s break this down 👇

# 🔸 range(2, num)

# Generates numbers from 2 to num-1

# For num = 7 → 2, 3, 4, 5, 6

# 🔸 num % i != 0

# Checks if num is NOT divisible by i

# Example for 7:

# 7 % 2 ≠ 0 ✔
# 7 % 3 ≠ 0 ✔
# 7 % 4 ≠ 0 ✔
# 7 % 5 ≠ 0 ✔
# 7 % 6 ≠ 0 ✔

# 🔸 all(...)

# Returns True if all conditions are True

# Since 7 is not divisible by any number → all() returns True

# 3️⃣ Print Result (If Prime)
# print(f"{num} is a prime number")


# Executes when both conditions are True
   # write a funtion to print the vowels but it should not have any dublicates
#anagram
# listen silent
# sorted()
# def angram_check(str1,str2):
#     if sorted(str1.lower())==sorted(str2.lower()):
#         print(f"{str1}is an anagram of{str2}")
#     else:
#         print(f"{str1} is not an angram of {str2}")
# angram_check("Listen","silent")

# angram_check("ten",'eat')
# Two words are anagrams if:

# They contain the same letters

# Same number of letters

# Order does not matter

# Examples:

# ✅ listen ↔ silent

# ❌ ten ↔ eat

# 🔹 Your Code
# def angram_check(str1, str2):
#     if sorted(str1.lower()) == sorted(str2.lower()):
#         print(f"{str1}is an anagram of{str2}")
#     else:
#         print(f"{str1} is not an angram of {str2}")

# angram_check("Listen", "silent")
# angram_check("ten", "eat")

# 🔹 Line-by-Line Explanation
# 1️⃣ Function Definition
# def angram_check(str1, str2):


# Defines a function named angram_check

# Takes two strings: str1 and str2

# 2️⃣ Convert to Lowercase
# str1.lower()
# str2.lower()


# Converts both strings to lowercase

# This avoids case issues
# (Listen ≠ silent without this)

# 3️⃣ Sort the Characters
# sorted(str1.lower())
# sorted(str2.lower())


# sorted() converts strings into sorted lists of characters

# Example:

# sorted("listen") → ['e', 'i', 'l', 'n', 's', 't']
# sorted("silent") → ['e', 'i', 'l', 'n', 's', 't']

# 4️⃣ Compare Both Lists
# if sorted(str1.lower()) == sorted(str2.lower()):


# If both sorted lists are exactly the same

# Then both words contain the same letters → Anag


# write a function wich fids most frequent number in list
list1=[1,5,9,3,1,8,5,5,0,3]
# def frequent_num(list):
#     frequent=0
#     num=0
#     for i in list:
#         count=0
#         count=list.count(i)
#         if count>frequent:
#             frequent=count
#             num=i
#     print(num)
# frequent_num([1,2,3,3,3,3,2])
# frequent_num(list1)
# def frequent_num(lst):
#     freq = {}
#     for i in lst:
#         freq[i] = freq.get(i, 0) + 1
#     print(max(freq, key=freq.get))
# frequent_num([1,2,3,3,3,3,2])
# frequent_num(list1)
