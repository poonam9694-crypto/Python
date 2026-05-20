a={1,2,2,3,3,3,3,5,5,5,"poonam","AWa"}
a.add("poonam awasthi")
a.remove(2)
a.discard("AWa")
print(a)
# Exercise 1: Perform Basic Set Operations
# Create a Set: Create a set named fruits containing “apple”, “banana”, “mango”, and “orange”.
# Add Element: Add “grape” to the fruits set.
# Remove Element: Remove “banana” from the fruits set.
# Discard Element: Try to discard “mango” from the fruits set.
fruits={"apple","banana","mango","orange"}
print(fruits)
fruits.add("grapes")
print(fruits)
fruits.remove("banana")
print(fruits)
fruits.discard("mango")
print(fruits)


# Exercise 2: Union of Sets
set1={1,2,3}
set2={6,7,8}
union=set1|set2
print(union)
# Exercise 3: Intersection of Sets
set3 ={1,2,3,4}
set4={1,3,4,6,7,8,9}
intersect=set3&set4
print(intersect)
# Exercise 4: Difference of Sets
diff=set4-set3
print(diff)
# Exercise 5: Symmetric Difference 
symm=set3.symmetric_difference(set4)
print(symm)
# Exercise 6: Add a list of Elements to a Set
a=[8,9,0,"a","b","c"]
set1.update(a)
print(set1)
# Exercise 7: Set Difference Update
set7={1,2,0,"a","b"}
set1.difference_update(set7)
print(set1)
# Exercise 8: Remove Items From Set Simultaneously
set8={"poonam","bg",78,980}
set8.difference_update({"bg",78})
print(set8)
# Exercise 9: Check Subset
set10={13,45,67,78,23,11,46}
set11={13,11,45}
subset=set11.issubset(set10)
print(subset)
# Exercise 10: Check Superset 
superset=set10.issuperset(set11)
print(superset)