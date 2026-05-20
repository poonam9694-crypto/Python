mylist=[1,2,45,67,34,23,67,8,34,24,5678,454]

x=67
y=345

print("my list:",mylist)
#  using in operator
if (x in mylist): 
    print("X is present in the list")
else:
    print("X is not present in the list")


# using not in operator
if (y not in mylist):
    print("Y is not present in the list")

else:
    print("Y is present in the list")
