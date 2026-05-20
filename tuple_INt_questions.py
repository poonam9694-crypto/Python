# Exercise 1: Perform Basic Tuple Operations
# Create a Tuple: Create a tuple named my_tuple containing the numbers 1, 2, 3, 4, and 5.
my_tuple=(1,2,3,4,5)
#  Access Elements: Access and print the third element of my_tuple.
print(my_tuple[2])
# Tuple Length: Find and print the length of my_tuple.
print(len(my_tuple))

# Exercise 2: Tuple Repetition
repeattuple=my_tuple*2
print(repeattuple)

# Exercise 3: Slicing Tuples
print(my_tuple[1:4])
# Exercise 4: Reverse the tuple
print("tuples are im mutable")
print(my_tuple[::-1])
# Exercise 5: Access Nested Tuples
t1=(1,2,3,(17,18,19,20),(10,12,13,16))
print(t1[3][1])

# Exercise 6: Create a tuple with single item 50
t10=(50, )
print(t10)
# Exercise 7: Unpack the tuple into 4 variables
vari=(55,66,77,88)
a,b,c,d=vari
print(a)
print(b)
print(c)
print(d)
# Exercise 8: Swap two tuples in Python
t3=(2,3,4,5)
t4=("a1","b12","c13",14,15)
t3,t4=t4,t3
print("t3 :", t3)
print("t4 :",t4)
# Exercise 9: Copy Specific Elements From Tuple
marks=(20,30,36,40)
copy=marks[0]
print(copy)
# Exercise 10: Convert List to Tuple
list1=[1,2,3,4,5,6]
print(list1)
tup1=tuple(list1)
print(tup1)