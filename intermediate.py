 # Check Armstrong number
num = 153 
s = sum(int(digit)**3 for digit in str(num))
if s == num:
  print("Armstrong Number") 
else:
  print("Not Armstrong")

#Remove duplicates from a list
nums = [1, 2, 2, 3, 4, 4, 5] 
unique = list(set(nums))
print(unique)

#Find the sum of digits of a number
num = 1234 
sum_digits = sum(int(d) for d in str(num))
print(sum_digits)

# Count words in a sentence
s = "Python is fun to learn" 
count = len(s.split())
print("Word count:", count)

# Print patterns (pyramid example)
rows = 5 
for i in range(1, rows+1):
 print(" "*(rows-i) + "*"*(2*i-1))

#print patterns
for i in range (1,6):
  print("*"*i)

#factorial using loop5

num = int(input("Enter a number: "))
factorial = 1

for i in range(1, num + 1):
    factorial *= i

print("The factorial of", num, "is", factorial)

#factorial using recurrsion
def factorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n - 1)

num = int(input("Enter a number: "))
print("The factorial of", num, "is", factorial(num))

#find factorial using built-in method
import math
num = int(input("Enter a number: "))
print("The factorial of", num, "is", math.factorial(num))

#Find all even numbers in a given range
start = int(input("Enter start: "))
end = int(input("Enter end: "))
evens = [i for i in range(start, end+1) if i % 2 == 0]
print("Even numbers:", evens)

#count the frequency of each character
s = input("Enter a string: ")
freq = {}
for ch in s:
    freq[ch] = freq.get(ch, 0) + 1
print(freq)

#reverse a string using slicing
s = input("Enter a string: ")
rev = ""
for ch in s:
    rev = ch + rev
print("Reversed string:", rev)

#check if two strings are anagram or not
from collections import Counter

def is_anagram(s1, s2):
    return Counter(s1) == Counter(s2)

