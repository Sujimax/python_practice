# number=[10,11,12,-7,-4,3,18]
# max=number[0]
# for i in range(1,len(number)):
#     if number[i]>max:
#         max=number[i]
# print(max)


# number=[10,3,-2,11,7,-1]
# min=number[0]
# for i in range(1,len(number)):
#     if number[i]<min:
#         min=number[i]
# print(min)


# # 1️⃣ ZeroDivisionError — dividing by zero
# try:
#     a = 10 / 0
# except ZeroDivisionError:
#     print("❌ Cannot divide by zero!")

# # 2️⃣ ValueError — wrong type of value
# try:
#     num = int("abc")   # cannot convert string to int
# except ValueError:
#     print("❌ Please enter a valid number!")

# # 3️⃣ TypeError — using incompatible types
# try:
#     result = "10" + 5   # cannot add string + int
# except TypeError:
#     print("❌ You mixed up data types!")

# # 4️⃣ IndexError — invalid list index
# try:
#     numbers = [1, 2, 3]
#     print(numbers[5])   # index 5 doesn’t exist
# except IndexError:
#     print("❌ That list index does not exist!")

# # 5️⃣ KeyError — invalid dictionary key
# try:
#     student = {"name": "Ravi", "age": 20}
#     print(student["grade"])   # key not found
# except KeyError:
#     print("❌ That key is not available in the dictionary!")

# # 6️⃣ FileNotFoundError — missing file
# try:
#     file = open("unknown.txt", "r")   # file does not exist
# except FileNotFoundError:
#     print("❌ File not found! Please check the filename.")

# # 7️⃣ NameError — using an undefined variable
# try:
#     print(x)   # x not defined
# except NameError:
#     print("❌ This variable is not defined!")




# activity 1

# fruits = ("apple", "banana", "cherry", "mango", "banana")
# print(len(fruits))


fruits = ("apple", "banana", "cherry", "mango", "banana")
f_index=fruits.index("banana")
print(f_index)



# fruits = ("apple", "banana", "cherry", "mango", "banana")
# fruits["cherry"]="grape"
# print(fruits)

# # reason:tuples are immutable in python so we cannot modify the tuple item and we cannot add or remove



# fruits = ("apple", "banana", "cherry", "mango", "banana")
# convert_list=list(fruits)
# convert_list[2]="grape"
# fruits=tuple(convert_list)
# print(fruits)


# # activity 2


# colors = ("red", "green", "blue")
# shapes = ("circle", "square", "triangle")
# art=colors+shapes
# print(art)


# colors = ("red", "green", "blue")
# print(colors*3)


colors = ("red", "green", "blue")
shapes = ("circle", "square", "triangle")
art=colors+shapes
art = art + ("Diamond",)
print("Updated art tuple with Diamond:", art)


# colors = ("red", "green", "blue")
# shapes = ("circle", "square", "triangle")
# art=colors+shapes
# middle=art[2:4]
# print(middle)


# colors = ("red", "green", "blue")
# shapes = ("circle", "square", "triangle")
# art=colors+shapes
# if "square" in art:
#     print("Yes, 'square' is present in art")
# else:
#     print("No, 'square' is not present in art")


# # activity 3


# marks=(78, 85, 69, 90, 85)
# high=max(marks)
# low=min(marks)
# print("Highest mark:",high)
# print("lowest mark:",low)


# marks = (78, 85, 69, 90, 85)
# count=0
# for m in marks:
#     if m==85:
#         count=count+1
# print(count)


# marks = (78, 85, 69, 90, 85)
# total=sum(marks)
# length=len(marks)
# avg=(total/length)
# print(avg)



# # activity 4


# monthly_rainfall = (120, 150, 120, 180, 120, 90, 110, 130, 100, 140, 120, 160)
# total=sum(monthly_rainfall)
# print(total)



# monthly_rainfall = (120, 150, 120, 180, 120, 90, 110, 130, 100, 140, 120, 160)
# total=sum(monthly_rainfall)
# length=len(monthly_rainfall)
# avg=total/length
# print(avg)


# monthly_rainfall = (120, 150, 120, 180, 120, 90, 110, 130, 100, 140, 120, 160)
# months_with_120 = []
# for index, value in enumerate(monthly_rainfall):
#     if value == 120:
#         months_with_120.append(index + 1)
# print("Months with 120 mm rainfall:", months_with_120)




# monthly_rainfall = (120, 150, 120, 180, 120, 90, 110, 130, 100, 140, 120, 160)
# high=max(monthly_rainfall)
# low=min(monthly_rainfall)
# print("highest monthly_rainfall",high)
# print("lowest monthly_rainfall",low)
