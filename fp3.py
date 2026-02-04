# def var():
#     print("hello navya")

# var()

# def second():
#     return 'hey sri'
# print(second())

# def num(a):
#     avinash='postive' if a>=0 else " zero can't bepostive or negitive" if a==0 else 'negitive'
#     print(avinash)
# num(-5)

# #type of argrments
# 1)position argument
# def sum(a,b):
#     return a+b
# print(sum(2,5))
# 2)keyword
# def sum(a,b):
#     return a+b
# print(sum(b=3,a=7))
# 3)defalut
# def sum(a,b=7):
#     return a+b
# print(sum(2))
# print(sum(8,9))
# 4)variable length
# def var_length(*name):
#     print(name)
# var_length('shai','navya','sri')
# 5)keyword variable var_length
# d1 ={'a':1,'b':2,'c':3}
# def var_len_kw(**kwargs):
#     for key,value in kwargs.items():
#         print(key, value)
# var_len_kw(d1)
