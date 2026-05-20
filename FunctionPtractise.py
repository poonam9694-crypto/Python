# WAP to define a function for sum, difference, multiplication and division
# def add(a,b):
#     print(a+b)

# def subtract(a,b):
#     print(a-b)

# def multi(a,b):
#     print(a*b)

# def div(a,b):
#     print(a/b)

# def rem(a,b):
#     print(a%b)

# def expo(a,b):
#     print(a**b)

# def calculator(a,b):
#     add(a,b)
#     subtract(a,b)
#     multi(a,b)
#     div(a,b)
#     rem(a,b)
#     expo(a,b)

# c=int(input("enter c value"))
# d=int(input("Enter d value"))
# calculator(c,d)



# WAP to print the even number from a range by defining functions


# def Print_even(c,d):

#     for i in range(c,d+1):
#         if i%2==0:
#             print("num are even",i)

# c=int(input("enter c value"))
# d=int(input("Enter d value"))


# Print_even(c,d)

    
# 1. Write a Python function to find the maximum of three numbers.
# num1=int(input("enter num1 value"))
# num2=int(input("Enter num2 value"))
# num3=int(input("enter num 3 value"))
# if (num1>=num2) and (num1>=num3):
#     print("Num 1 is maximum")
# elif (num2>=num1) and (num2>=num3):
#     print("num2 is maximum")
# else:
#     print("num 3 is maximum")



# 2. Write a Python function to sum all the numbers in a list.
# def sumoflist(numbers):
#     return sum(numbers)

# mylist={1,2,9,67,76,67}
# print(sumoflist(mylist))

# 3. Write a Python function to multiply all the numbers in a list.
# def multiply_list(numbers):
#     result=1
#     for x in numbers:
#         result=result*x
#     return result
# mylist={1,2,3,4,5}
# print(multiply_list(mylist))

# 4. Writa Python function to calculate the factorial of a number (a non-negative integer). The function accepts the number as an argument.
# def factorial(number):
#     if (number<=0):
#         print("Factorial can not be calculated number should be positive interger")
#     fact=1
#     for i in range(1,number+1):
#         fact=fact*i
#     return(fact)

# fact1=int(input("enter number to calculate factorial"))
# print(factorial(fact1))


# 5. Write a Python program to print the even numbers from a given list.
def even_from_list(mylist):
    for i in mylist:
        if i%2==0:
         print("num are even",i)

even_from_list([3,4,5,6,7,8,9])
    
