# 1. List – 10 Questions
# 2. Create a list of 5 numbers and print the first and last elements.
# 3. Create a list of 10 numbers and print the elements from index 2 to 6 using slicing.
# 4. Create a list of 5 fruits and add a new fruit at the end.
# 5. Create a list of 6 numbers and insert 100 at index 2.
# 6. Create a list of 5 names and remove the third element.
# 7. Create a list of numbers and find the maximum and minimum values.
# 8. Create a list of 5 numbers and sort them in ascending order.
# 9. Create a list of numbers and reverse the list.
# 10. Create two lists and concatenate them into a single list.
# 11. Create a list of numbers and count how many times a particular number appears.
# 12. Tuple – 10 Questions
# 13. Create a tuple of 5 numbers and print the first and last elements.
# 14. Create a tuple of 10 elements and print the elements from index 2 to 7.
# 15. Create a tuple of 5 fruits and find its length.
# 16. Create a tuple of numbers and find the maximum and minimum values.
# 17. Create a tuple containing repeated numbers and count the occurrence of a particular number.
# 18. Create a tuple of 5 names and find the index of a particular name.
# 19. Create two tuples and concatenate them.
# 20. Create a tuple of 10 numbers and print the last 5 elements using slicing.
# 21. Create a tuple containing different data types (int, float, string, Boolean).
# 22. Convert a list into a tuple and print the result.
# 23. Set – 10 Questions
# 24. Create a set of 5 numbers and print it.
# 25. Create a set containing duplicate values and observe the output.
# 26. Create two sets and perform union operation.
# 27. Create two sets and perform intersection operation.
# 28. Create two sets and find their difference.
# 29. Create two sets and perform symmetric difference.
# 30. Create a set of 5 fruits and add a new fruit.
# 31. Create a set of numbers and remove a particular element.
# 32. Create two sets and check whether the first set is a subset of the second set.
# 33. Create two sets and check whether they are disjoint.
# 34. Dictionary – 10 Questions
# 35. Create a dictionary containing student name, age, and course. Print all values.
# 36. Create a dictionary of 5 students and print the name of the third student using its key.
# 37. Create a dictionary and add a new key-value pair.
# 38. Create a dictionary and update the value of an existing key.
# 39. Create a dictionary and remove a particular key.
# 40. Create a dictionary of 5 products with their prices and print all keys.
# 41. Create a dictionary and print all values using the values() method.
# 42. Create a dictionary and check whether a particular key exists.
# 43. Create two dictionaries and merge them into one dictionary.
# 44. Create a dictionary of a student containing name, roll number, and marks. Calculate the total marks of three subjects.
# 45. String – 10 Questions
# 46. Take a string from the user and print its length.
# 47. Take a string and print its first and last characters.
# 48. Take a string and reverse it using slicing.
# 49. Take a string and convert it into uppercase and lowercase.
# 50. Take a string and count the number of occurrences of a particular character.
# 51. Take a string and replace all spaces with hyphens.
# 52. Take a string and check whether it starts with the letter A.
# 53. Take a string and print the characters from index 2 to 8.
# 54. Take a full name and convert it into title case.
# 55. Take a string and check whether it is a palindrome using slicing.


# 1 

l=[1,2,3,4,5]
print(l[0])
print(l[4])

# 2
l=[1,2,3,4,5,6,7,8,9,10]
print(l[2:7])

# 3
fruits=["apple","grapes","guava","pears"]
print(fruits)
fruits.append("jackfruit")
print(fruits)

# 4
l=[45,8,7,9,6,8]
l.insert(2,100)
print(l)

# 5

l=["jatin","aditya","gourav","suman"]
l.remove(l[3])
print(l)

# 6
l=[45,8,7,9,6,8]
print(max(l))

# 7

l=[45,8,7,9,6,8]
print(min(l))

# 8

l=[45,8,7,9,6,8]
l.sort()
print(l)

# 9

l=[45,8,7,9,6,8]
l.reverse()
print(l)

