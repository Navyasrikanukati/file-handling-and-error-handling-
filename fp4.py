# Write a functional to find weather the given number is divisible by 7 or not in the given range 1 to 100
def divisible_by_7(num):
    if 1 <= num <= 100:
        return num % 7 == 0
    else:
        return "Number not in range"

print(divisible_by_7(49))

# Create a function square(num) that takes one argument and returns its square.
def square(num):
    return num * num

print(square(5))

# Write a function to print all the odd numbers from a given range x and y
def print_odds(x, y):
    for i in range(x, y + 1):
        if i % 2 != 0:
            print(i)

print_odds(1, 20)

# Write a function to calculate the age according to birth year
def birthday(year):
    currentyear=2025
    print(currentyear-year)
birthday(2000)
# Write a function which return all the vowels from string taken as argument
def get_vowels(s):
    vowels = "aeiouAEIOU"
    result = ""
    for ch in s:
        if ch in vowels:
            result += ch
    return result

print(get_vowels("Programming"))

# Write a function which return all the vowels from string taken as argument and remove duplicates
def unique_vowels(s):
    vowels = "aeiouAEIOU"
    result = set()
    for ch in s:
        if ch in vowels:
            result.add(ch)
    return list(result)

print(unique_vowels("Education"))

# write a function to check entered  two strings are anagram or  not ?
def is_anagram(s1, s2):
    return sorted(s1.lower()) == sorted(s2.lower())

print(is_anagram("listen", "silent"))

# write a function which will calculate a factorial of it.
def factorial(n):
    fact = 1
    for i in range(1, n + 1):
        fact *= i
    return fact

print(factorial(5))

# write a function which finds weather the given number is prime or not ?
def is_prime(n):
    if n <= 1:
        return False
    for i in range(2, n):
        if n % i == 0:
            return False
    return True

print(is_prime(7))
