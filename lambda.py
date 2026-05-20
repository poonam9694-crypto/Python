# a=lambda x,y,c:x+y+c
# print(a(2,3,4))

# Write a Python program to sort tuples using Lambda.
a=(1,5,7,9,0,9,4,4)
# a tuple is created
b=list(a)
# tuple is converted into a list
c=sorted(b,key=lambda x:x)
# lamda functiosn value is stored in "key" keyword  , we have to use key keyword to store lambda functions value
print(c)

# Write a Python program to square and cube every number in a given list of integers using Lambda
# mylist=[3,4,5,6,8,7,9]
# squared=list(map(lambda x:x*x,mylist))
# cube=list(map(lambda x:x*x*x,mylist))
# print(squared)
# print(cube)

# Write a Python program to count the even and odd numbers in a given list of integers using Lambda.
# mylist2=[5,6,7,8,9,10,20]
# even_numbers=list(filter(lambda x:x%2==0,mylist2))
# print(even_numbers)

# odd_numbers=list(filter(lambda x:x%2==1,mylist2))
# print(odd_numbers)


# Write a Python program to add two given lists using map and lambda.
# from functools import reduce
# number1=[1,2,3,5]
# number2=[2,3,4,5,7]
# product=list(map(lambda x,y:x+y,number1,number2))
# print(product)