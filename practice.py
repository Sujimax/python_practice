# # def bracket_match(bracket_string):
# #     openc=0
 
# #     for i in bracket_string:
# #         if i=="(":
# #             openc=openc+1
# #         if i==")":
# #             openc -=1
            
 
# #     if openc==0 and bracket_string[0]!=")" and bracket_string[-1]!="(":
# #         print("True")
# #     else:
# #         print("False")
        
# # bracket_match("((()))")
# # bracket_match("())(")
    
    
    
# #     # Count vowels in a string
# # # 👉 Input: "hello world" → Output: 3



# # # str="hello world"
# # # count=0
# # # for i in str:
# # #     if i in "aeiou":
# # #         count=count+1
# # # print(count)




# # # Reverse each word in a string
# # # 👉 Input: "hello world" → Output: "olleh dlrow"

# # # word="BAnana"
# # # askivalue=word[0]
# # # for i in word:
# # #     if i>askivalue:
# # #         askivalue=i
# # # print(askivalue)



# # # nums = [1, 2, 3, 2, 2, 4]
# # # target = 2
# # # count = 0
# # # for i in nums:
# # #     if i == target:
# # #         count += 1
# # # print(count)


# # text = "I love python"
# # for i in text:
# #     print(i)
    

# # # Find length of each word
# # # 👉 Input: "I love python" → Output: [1, 4, 6]

# # # input="i love python"
# # # for i in input:

# # text = "I love python"
# # word=[]
# # count=0
# # for i in text:
# #     if i != " ":
# #         count+=1
# #     else:
# #         word.append(count)
# #         count=0
# # word.append(count)  
# # print(word)

# # # Count how many times a word appears in a sentence
# # # 👉 Input: "apple mango apple banana", word = "apple" → Output: 2


# # text = "apple mango apple banana"
# # find="apple"
# # count=0
# # word=""
# # for i in text:
# #     if i !=" ":
# #         word+=i
# #     else:
# #         if word==find:
# #             count+=1
# #         word=""
# # if word==find:
# #     count+=1
# # print(count)




# # # Find the smallest and largest number in an array
# # # 👉 Input: [10, 3, 55, 2, 9] → Output: min=2, max=55


# # input=[1,2,3,4,89]
# # max=input[0]
# # min=input[0]
# # for i in input:
# #     if i>max:
# #         max=i
# #     elif i<max:
# #         min=i
# # print(min)
        



# # # Sum of all elements in a list
# # # 👉 Input: [1, 2, 3, 4] → Output: 10


# # input=[1,2,3,4,5]
# # sum=0
# # for i in input:
# #     sum+=i
# # print(sum)


# # # Print even numbers from a list
# # # 👉 Input: [1, 2, 3, 4, 5, 6] → Output: [2, 4, 6]


# # input=[1,2,3,4,5]
# # result=[]
# # for i in input:
# #     if i%2==0:
# #         result.append(i)
# # print(result)


# # # 🟡 Medium Level

# # # Remove duplicate elements from an array
# # # 👉 Input: [1, 2, 2, 3, 4, 4, 5] → Output: [1, 2, 3, 4, 5]

arr = [1, 2, 2, 3, 4, 4,5,6,7,4,2,1, 5]
unique = []
for i in arr:
    if i not in unique:
        unique.append(i)
print(unique)  


# # # Find the word with the maximum length
# # # 👉 Input: "I am learning programming" → Output: "programming"

# text = "I am learning programming"
# longest = ""
# word = ""
# max_len = 0

# for ch in text:
#     if ch != " ":
#         word += ch
#     else:
#         length = 0
#         for c in word:
#             length += 1
#         if length > max_len:
#             max_len = length
#             longest = word
#         word = ""

# # check the last word
# length = 0
# for c in word:
#     length += 1
# if length > max_len:
#     longest = word

# print(longest)   # Output: programming


# # # Check if two strings are anagrams
# # # 👉 "listen" and "silent" → Output: True


s1 = "listen"
s2 = "silent"

# Step 1: Check if lengths are same
if len(s1) != len(s2):
    print(False)
else:
    match = 0
    for ch in s1:
        found = False
        for c in s2:
            if ch == c:
                found = True
                break
        if found:
            match += 1
        else:
            break

    if match == len(s1):
        print(True)
    else:
        print(False)



# # # Find the second largest number in a list


# # nums = [10, 5, 8, 20, 15]

# # # Step 1: Find largest
# # largest = nums[0]
# # for n in nums:
# #     if n > largest:
# #         largest = n

# # # Step 2: Find second largest
# # second = nums[0]
# # for n in nums:
# #     if n != largest and n > second:
# #         second = n

# # print("Second largest:", second)




# # # Replace all spaces in a string with “-”
# # # 👉 "python is fun" → "python-is-fun"


# # text = "python is fun"
# # result = ""

# # for ch in text:
# #     if ch == " ":
# #         result += "-"
# #     else:
# #         result += ch

# # print(result)   # Output: python-is-fun


# # # Count frequency of each element in a list
# # # 👉 [1, 2, 2, 3, 1] → Output: {1: 2, 2: 2, 3: 1}

# # # Check if a string is palindrome
# # # 👉 "madam" → Output: True

# # # 🔴 Hard Level

# # # Rotate an array by k positions
# # # 👉 Input: [1, 2, 3, 4, 5], k=2 → Output: [4, 5, 1, 2, 3]

# # # Find common elements between two lists
# # # 👉 [1,2,3,4] and [3,4,5,6] → [3,4]


# a = [1, 2, 3, 4]
# b = [3, 4, 5, 6]
# common = []

# for i in a:
#     for j in b:
#         if i == j:
#             found = False
#             for k in common:
#                 if k == i:
#                     found = True
#                     break
#             if not found:
#                 common.append(i)
# print(common)   # [3, 4]


# # # Find all words that start with a vowel
# # # 👉 "apple is a fruit and orange is tasty" → ["apple", "is", "and", "orange", "is"]

# # # Find all unique characters in a string
# # # 👉 "programming" → ['p', 'r', 'o', 'a', 'i', 'n', 'g']

# # # Remove all characters except alphabets from a string
# # # 👉 "He!!o W@rld 123" → "HeoWrld"

# # # Find the most frequent character in a string
# # # 👉 "success" → Output: 's'

# # # Merge two sorted lists without using sort()
# # # 👉 [1,3,5] and [2,4,6] → [1,2,3,4,5,6]


# # # def bracket_match(bracket_string):
# # #     count=0
# # #     for i in bracket_string:
# # #         if i=="(":
# # #             count+=1
# # #         if i==")":
# # #             count-=1
# # #         if count<0:
# # #             print(False)
# # #             return
# # #     if count==0:
# # #         print("true")
# # #     else:
# # #         print("false")
# # # bracket_match("(((())))")



# # nums = [8, 3, 10, 5]
# # min_val = nums[0]
# # max_val = nums[0]

# # for n in nums:
# #     if n < min_val:
# #         min_val = n
# #     if n > max_val:
# #         max_val = n

# # print("Difference:", max_val - min_val)


# ### Problem 5

# You are given two tuples. The first tuple contains the names of countries, and the second tuple contains their corresponding capital cities.
# Convert these two tuples into a single dictionary where the country names are the keys and the capital cities are the values.

# ```python
# # test case 1
# Input: countries = ('USA', 'France', 'Japan'), capitals = ('Washington D.C.', 'Paris', 'Tokyo')
# Output: {'USA': 'Washington D.C.', 'France': 'Paris', 'Japan': 'Tokyo'}

# # test case 2
# Input: countries = ('India', 'Brazil'), capitals = ('New Delhi', 'Brasília')
# Output: {'India': 'New Delhi', 'Brazil': 'Brasília'}


# tuple1=('USA', 'France', 'Japan')
# tuple2=('Washington D.C.', 'Paris', 'Tokyo')
# if len(tuple1)!=len(tuple2):
#     raise ValueError ("does not mathch this tuple")
# else:
#     dict={}
#     for i in range(len(tuple1)):
#         dict[tuple1[i]]=tuple2[i]
# print(dict)    



# ```python
# # Refer the below input and Read the following questions.
# inventory = {
#     'apples': 50,
#     'bananas': 100,
#     'carrots': 75,
#     'dates': 20,
#     'eggplant': 40
# }
# ```

# Write Python code to perform the following actions on the inventory dictionary:

# 1. Increase the stock level of 'bananas' by `25`.
# 2. Introduce a new item, `figs`, with a stock level of `60`.
# 3. Print the updated stock level for `bananas` and the new stock level for `figs`.
    
# item=input("enter your item")
# stock=int(input("enter the item stock"))
# inventory = {
#     'apples': 50,
#     'bananas': 100,
#     'carrots': 75,
#     'dates': 20,
#     'eggplant': 40
# }
# if item in inventory:
#     total=inventory[item]+stock
# else:
#     inventory.update({item:stock})
# print(inventory)


### Problem 3

#### A dictionary contains student names as keys and a list of their marks as values.<br />
# Find and print the average marks of each student.

# ```python
# # test case
# Input:
# students = {
#   "Arun": [78, 82, 90],
#   "Divya": [65, 70, 72],
#   "Rahul": [90, 92, 88]
# }

# Output:
# {'Arun': 83.33, 'Divya': 69.0, 'Rahul': 90.0}




s = "PYTHON"
first=""
second=""
for i in range(len(s)):
    if i%2==0:
        first+=s[i]
    elif i%2!=0:
        second+=s[i]
print(f"\"{first}\",\"{second}\"")


# input="N10AB1234"
# sum=0
# for i in input[-4:]:
#     sum=sum+int(i)
# print(sum)



# book_appointment(patient, doctor, time)
# cancel_appointment(id)
# reschedule_appointment(id, new_time)
# view_all_appointments()
#Defining the baseclass
# class AppointmentList:
#     def __init__(self):
#         self.appointments = []


# class AppointmentBooking(AppointmentList):
#     def __init__(self):
#         super().__init__()
#         self.counter = 0
        
        
#     def book_appointment(self, patient, doctor, time):
#         #{"id": int, "patient": str, 
#         #"doctor": str, "time": str, "status": str}
#         self.counter = self.counter + 1
#         appointment = {}
#         appointment["id"] = self.counter
#         appointment["patient"] = patient
#         appointment["doctor"] = doctor
#         appointment["time"] = time
#         appointment["status"] = "BOOKED"
#         self.appointments.append(appointment)
        
#     def view_all_appointments(self):
#         print(self.appointments)


#     def cancel_appointment(self):
#         self.counter=self.counter-1
#         AppointmentBooking.append(self.counter)



# ap_booking = AppointmentBooking()
# ap_booking.book_appointment("Ravi", "Mary", "1030 HRS")
# ap_booking.book_appointment("Yalini", "Priya","1830 HRS")
# ap_booking.view_all_appointments()
# ap_booking.cancel_appointment()




### Strings

#### Given a date in String Format , find the month inside the date. If the month number is valid , print `YES` else `NO`

# ```python
# Input: "03/12/1997"
# Output: "Yes"
# # here month is 12, so valid

# Input: "31/15/2003"
# Output: "No"
# # here month is 15, so
# ```

input= "03/06/1997"
empty=""
for i in input[3:5]:
    empty=empty+i
if int(empty)>0 and int(empty)<=12:
    print("yes")
else:
    print("no")

    



### You are given a string s that contains both letters and digits. The following are the requirements:

# - Print all the characters in the order they appear (excluding digits).
# - Then print the sum of all digits present in the string.

# ```python
# #test case 1
# Input: abc123
# Output: abc6
# # explanation : abc123 - here 123 are the numbers so 1+2+3 = 6
# # and remaining letters as it is are abc, so the result is abc6


# # test case 2
# Input: AC30BD40
# Output: ACBD7
# ```


# input="abc123"
# sum=""
# add=0
# words=""
# for i in input:
#     if i>="a" and i<="z":
#         words=words+i
#     elif i>0:
#         sum=sum+i
#         add=add+int(sum)

# joining=words+add
# print(joining)

# #### Given a string S, retain the character(s) once irrespective of number of times it occurs in the given string.

# ```python
# Input: aabbaa
# Output: ab
# ```

# #### Given a string and a number K. Print every kth character from the beginning.

# You are given a string S and an integer K.
# Your task is to print every Kth character from the beginning of the string.

# ```python
# Input: S = "abcdefghi", K = 2
# Output: "bdfh"
# # here k refers 2nd character (not the index-2)
# # so the letters are b , d, f, h
# # hence the output is "bdfh"
# ```

# ### Lists

# #### You are given an list of integers. Find whether it is a "Lucky" list or not

# Print "Lucky Array" if for every element `nums[i]`, the product of that element and its index `i` (i.e., `nums[i] * i`) is also present in the same array.
# Otherwise, print "Not Lucky Array".
# **Exception -> for the last element , check is not required**

# ```python
# # test case 1
# Input: [0,1,2,4]
# Output: "Lucky list"
# #Explanation :
# # 0 * 0 -> 0 -is present
# # 1*1 -> 1 -is present
# # 2*2 -> 4 -> is present

# # test case 2
# Input: [1,3,5,7]
# Output: "Not Lucky list"
# ```

# #### In a busy parking lot, the security system keeps a list of all car numbers that entered during the day — this is called the Entry Log.

# Later, the manager gives you another list — the Check List — containing specific car numbers he wants to verify.

# Your task is to find how many times each car number from the Check List appeared in the Entry Log.
# If a car number from the Check List did not appear at all, print `Not Found` for that number.

# ```python
# Input:
# Entry_Log = [101, 102, 102, 103, 104, 102, 105]
# Check_List = [102, 104, 106]

# Output:
# [3,1,"Not Found"]

# ```

# class cart():
#     def __init__(self):
#         add_products=[]

#     def add_product(self):
#         add_pro

# add=
        


# class Product():
#     def __init__(self):
#         self.id=self.id
#         self.name=self.name
#         self.price=self.price
#         self.quantity=self.quantity
#         self.image=self.image
#         self.description=self.description

