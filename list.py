#List introduction
  #python list are dynamically sized and always declared on other languages(c,c++,java)
# it is a collection of things enclosed whith [] and separated by comma ,
 
#example 1
var=["python","contains","list"]
print(var)

#creating a list
list=[]
print("blank list:",list)
lst=[1,22,3,4,4]
print("list the numbers:",lst)

#Accessing element from the list
l=["python","element","access"]
print("Access the element:",l[1])

#Getting length of the list
l=[1,2,3,4,5,6]
print(len(l))

#add elements using append method
ls=[]
print("Initial the list:",ls)
ls.append(1)
ls.append(2)
ls.append(3)
ls.append(4)
print("After append the elements:",ls)

#append using for loop method
a=[]
for i in range(1,6):
    a.append(i)
    print(a)

#using insert method
b=[1,2,3,7]
b.insert(3,4)
print(b)

#count elements in list
c=[1,1,2,2,2,2,2,3,3,3,3,4,4,4,]
print("count of 2:",c.count(2))

#Delete keywords in list
d=[1,2,3,4,5,6,7,8]
print(d.pop(3))
print(d)

#maxium value of list
e=[1,3,4,5,3,7,89]
print(max(e))

#reverse method in list
f=[1,2,3,4,5,6,7,8,9,0]
f.reverse()
print(f)