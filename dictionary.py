d1={
    "first name":"john",
    "last name ":"doe",
    "age":25,
    "gender":"m"

}
# print(d1)
# print(d1["first name"])
d1["city"]="noida"
# d1["age"]=28
# print(d1)
# Exercise 1: Perform basic dictionary operations

d1["profession"]="doctor"
print(d1)
d1["age"]=40
print(d1)
print(d1["city"])
# Exercise 2: Perform dictionary operations{]}
# Remove Key-Value Pair : Remove the profession 
del d1["profession"]
print(d1)
# key-value pair from the dictionary.

# Get Items (Key-Value Pairs): Print all key-value pairs (items) in the dictionary.
# Check if Key Exists in the dictionary

print("profession" in d1)
d2="age" in d1
print(d2)
# Exercise 3: Dictionary from Lists
l1=["name","age","city","id","profession"]
l2=["paul","36","newyork",101,"actor"]
dictfromlist=dict(zip(l1,l2))
print(dictfromlist)
# Exercise 4: Clear Dictionary
# dictfromlist.clear()
print(dictfromlist)

# Exercise 5: Merge two Python dictionaries into one
d3={**d1,**dictfromlist}
print(d3)

# Exercise 6: Count Character Frequencies
name="Poonam Awasthi"
d4={}
for i in name:
    if i in d4:
        d4[i]+=1 #"a":2

    else:
        d4[i]=1 #"B":1
print(d4)
# Exercise 7: Access Nested Dictionary
nested_student_dict = {
    "class": {
        "student": {
            "name": "Jessa",
            "marks": {
                "physics": 70,
                "history": 80
            }
        }
    }
}
print(nested_student_dict["class"]["student"]["name"])
# Exercise 8: Print the value of key ‘history’ from nested dict
print(nested_student_dict["class"]["student"]["marks"]["history"])

# Exercise 9: Modify Nested Dictionary
print(nested_student_dict["class"]["student"]["marks"]["history"])

# Expected output:

# {'Kelly': {'designation': 'Developer', 'salary': 8000}, 'Emma': {'designation': 'Developer', 'salary': 8000}}
# Exercise 10: Initialize dictionary with default values
employees = ['Kelly', 'Emma']
defaults = {"designation": 'Developer', "salary": 8000}

var=dict.fromkeys(employees,defaults)

print(var)