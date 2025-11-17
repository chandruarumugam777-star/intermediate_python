#type conversion
a=10
print(bin(a))
print(hex(a))
print(oct(a)
      )
#bigger number
n=10
if n>5:
    print("n is greaterthan 5")
if n>=10:
    print("above 10")
else:
    print("n is smaller")

#arithmetic operators(except add,mul,div,sub)
#modulus operator is used to find the remainder
a=10
b=3
c=a%b
print(c)

#exponential operator is used to find the square
a=2
b=4
c=a**b
print(c)

#Floor division is used to find the quotient
a=8
b=2
c=a//b
print(c)

#identity operator(is operator)
x=5
y=5
id(x)
id(y)
print(x is y)

#looping
#ex1
count=0
while(count<3):
    count=count+1
    print("lion")

#ex2
a=[1,2,3,4,5]
while a:
 print(a.pop())

#ex3
count=0
while(count<5):
   count=count+1
   print("hello")

#ex4 (range stop)
for i in range(5):
   print(i,end="")
   print()

#ex5 (range start stop)
for i in range(1,10):
   print(i,end="")
   print()

#ex6 (start stop step)
for i in range(1,20,3):
   print(i)

#calling function
def my():
   print("welcome to python function")
my()

#variable length in arguments
def myfunc(*argv):
   for arg in argv:
      print(arg)
myfunc("Hello","welcome","to","python","programming")

#docstring
def evenodd(x):
   """function to check whether even or odd"""
   if (x%2==0):
      print("even")
   else:
      print("odd")
print(evenodd.__doc__)
evenodd(10)

#return statements
def square_value(num):
   """The function return the square value of entered number"""
   return num**2
print(square_value(2))
print(square_value(4))


#pass by reference or pass by value
def myfunc(x):
   x[1]=20

lst=[1,2,3,4,5]
myfunc(lst)
print(lst)

#Accesscing character in python string
String1= "python is easy"
print("initial string:",String1)
#printing First character of the string
print("first character of the string is:",String1[0])
#printing last character of the string
print("Last character of the string is:",String1[-1])


#reversing in python
s="randy ortan"
print(s[::-1])

#String Slicing
String1="python is good proramming"
print("initial string is :",String1)
print("\n slicing character for 3-12 is:",String1[3:12])
print("\n slicing character between 3-12",String1[3:12] + "3rd and 2nd last character is:",String1[3:-2])

#character function()//print unique character for the given number
print(chr(97))