# 1. Compare Two Strings (G/B Pattern)

# word1="good"
# word2="book"
# result=""
# for i in range(len(word1)):
#     if word1[i]==word2[i]:
#         result+="G"
#     else:
#         result+="B"
# print(result)


# def highest_total(names, sub1, sub2, sub3):
#     max=0
#     result=""
#     for i in range(len(names)):
#         if sub1[i]>=80 and sub2[i]>=80 and sub3[i]>=80:
#             total=sub1[i]+sub2[i]+sub3[i]
#             if total>max:
#                 max=total
#                 result=names[i]
#     print(result)
# highest_total(
#         ["ram", "teena", "kumar"],
#         [85, 70, 92],
#         [81, 88, 95],
#         [90, 60, 91]
# )


# str=["ink", "python", "apple", "tree", "orange"]
# for i in str:
#     if i[0] in "aeiou":
#         print(i)


# 3. Largest Number Without max()

# a=[12, 5, 8, 20, 7]
# max=a[0]
# for i in a:
#     if i>max:
#         max=i
# print(max)

# 6. Count Elements Greater Than 50

# a=[10, 55, 60, 20]
# count=0
# for i in a:
#     if i >50:
#         count+=1
# print(count)


# a=[1,2,3,4]
# result=[]
# for i in range(len(a)-1,-1,-1):
#     result.append(a[i])
# print(result)


# 8. Check if List is Sorted Ascending

# asc = [2,4,6,8]
# first = asc[0]
# found=True
# for i in range(len(asc)):
#     if asc[i]<first:
#         found=False
#         break
#     first=asc[i]
# print(found)







# 9. Replace All Zeros with -1

# a=[0,4,0,9]
# for i in range(len(a)):
#     if a[i]==0:
#         a[i]=-1
# print(a)


# a=[12, 5, 21, 9]
# max=a[0]
# min=a[0]
# for i in a:
#     if i>max:
#         max=i
#     if i<min:
#         min=i
# print(max-min)



# a=["ink","tree","owl","grape"]
# for i in a:
#     if i[0] !="a" and i[0] !="e" and i[0] !="i" and i[0] !="o" and i[0] !="u":
#         print(i)


# a=[5,-1,0,4,-3]
# positive_count=0
# negative_count=0
# zero_count=0
# for i in a:
#     if i>0:
#         positive_count+=1
#     elif i<0:
#         negative_count+=1
#     else:
#         zero_count+=1
# print("positive:",positive_count)
# print("negative:",negative_count)
# print("zero count:",zero_count)



# a=[10,20,30,40,50]
# result=[]
# for i in range(len(a)):
#     if i%2==0:
#         result.append(a[i])
# print(result)


# a=[1,2,3,4,5,6,7,8,9]
# for i in a:
#     if i%3==0:
#         print(i, end=",")



# a=[1,2,3,4]
# b=[3,4,5,6]
# result=[]
# for i in range(len(a)):
#     for j in range(len(b)):
#         if a[i] == b[j]:
#             result.append(a[i])
# print(result)

# or

# a=[1,2,3,4,8]
# b=[4,8,2]
# result=[]
# for i in a:
#     if i in b:
#         result.append(i)
# print(result)



# 21. Students Who Scored ≥ 75 in Math & Science

# names=["ram","anu","divya"]
# math=[80,90,76]
# science=[78,75,60]
# result=[]
# for i in range(len(names)):
#     if math[i]>=75 and science[i]>=75:
#         result.append(names[i])
# print(result)
    


# 22. Student With Highest Total (3 subjects)

# names=["a","b","c"]
# math=[90,70,85]
# phy=[88,75,80]
# chem=[91,60,70]
# max=0
# name=""
# for i in range(len(names)):
#     total=math[i]+phy[i]+chem[i]
#     if total>max:
#         max=total
#         name=names[i]
# print(name)


# 23. Gender-wise Highest Average

# gender=['M','F','F','M']
# marks=[80,90,85,70]
# fadd=0
# fcount=0
# madd=0
# mcount=0
# for i in range(len(gender)):
#     if gender[i]=="M":
#         fadd+=marks[i]
#         fcount+=1
#     else:
#         madd+=marks[i]
#         mcount+=1
# favg=fadd/fcount
# mavg=madd/mcount
# if favg>mavg:
#     print(favg)
# else:
#     print(mavg)
        

# 24. Check Two Strings Differ by Exactly One Character

# a="coding"
# b="coting"

# if len(a)!=len(b):
#     print("invalid")
# else:
#     count=0
#     for i in range(len(a)):
#         if a[i]!=b[i]:
#             count+=1
#     if count==1:
#         print("True")
#     else:
#         print("Invlaid")
        


# names = ["Arun", "Bala", "Cathy", "David", "Elena", "Farhan", "Gita", "Hari"]
# birthdates = ["05/01", "19/07", "23/03", "30/06", "11/11", "02/05", "15/06", "01/12"]
# result=[]
# for i in range(len(birthdates)):
#     if int(birthdates[i][-1])<=6 and int(birthdates[i][-2]=="0"):
#         result.append(names[i])
# print(result)
   


# 55 is greater than 60 and less than 50, so it has to be placed at index 3


# def book_shelf(books, newBook):
#     store = -1
#     for i in range(len(books) - 1):   
#         if books[i] > newBook and newBook> books[i + 1]:
#             store = i
#             break

#     if store != -1:
#         print(store + 2) 
#     else:
#         print(store) 

# books = [98, 75, 60, 50, 40, 25]
# newBook = 55
# book_shelf(books, newBook)



# a=[1,0,3,0,5]
# first=[]
# second=[]
# result=[]
# for i in a:
#     if i==0:
#         second.append(i)
#     else:
#         first.append(i)
# result=first+second
# print(result)



# 28. Remove Duplicates (preserve order)

# a=[1,2,2,3,1,4]
# unique=[]
# for i in a:
#     if i not in unique:
#         unique.append(i)
# print(unique)


# Count How Many Elements Are Divisible by 3

# a=[3, 4, 9, 10, 12, 15]
# count=0
# for i in a:
#     if i%3==0:
#         count+=1
# print(count)


#  Find All Elements Greater Than the Average

# a=[10, 20, 30, 40, 50]
# sum=0
# count=0
# result=[]
# for i in a:
#     sum+=i
#     count+=1
# avg=sum/count
# for i in a:
#     if avg<i:
#         result.append(i)
# print(result)


#  Replace Every Negative Number With 0

# a=[3, -2, 7, -9, 4]
# for i in range(len(a)):
#     if a[i]<0:
#         a[i]=0
# print(a)



# Count How Many Strings Have Length > 4

# a=["cat", "apple", "orange", "dog"]
# count=0
# for i in a:
#     if len(i)>4:
#         count+=1
# print(count)


# Concatenate Two Lists Manually (no +, no extend)

# a=[1,2]
# b=[3,4,5]
# result=[]
# for i in range(len(a)):
#     result.append(a[i])
# for i in range(len(b)):
#     result.append(b[i])
# print(result)




# Count Strings Starting With the Same Letter

# a=["apple", "ant", "ball", "bat", "cat"]
# b="a"
# count=0
# for i in a:
#     if i[0]==b:
#         count+=1
# print(count)


# Remove All Even Numbers

# a=[1,2,3,4,5,6]
# result=[]
# for i in a:
#     if i%2!=0:
#         result.append(i)
# print(result)


# Multiply All Elements Except the Current (no division)

# a=[1,2,3,4]
# result=[]
# for i in range(len(a)):
#     product=1
#     for j in range(len(a)):
#         if a[i]!=a[j]:
#             product*=a[j]
#     result.append(product)
# print(result)


# str="this animal is an insect"
# word=str.split(" ")
# for i in word:
#     if i[0] in "aeiouAEIOU":
#         print(i)
        




s1 = "ABCDE"
s2 = "ACDEB"
result=""
for i in s1:
    result+=i
for j in s2:
    result+=j
if s2 in result:
    print("true")
else:
    print("false")


# s = "aru,20|mani,40|bala,50|kavi,50|jana,30"
# pairs = s.split("|")

# # find highest
# high = 0
# for p in pairs:
#     n, a = p.split(",")
#     a = int(a)
#     if a > high:
#         high = a

# # find second highest
# second = 0
# for p in pairs:
#     n, a = p.split(",")
#     a = int(a)
#     if a > second and a < high:
#         second = a

# print(second)


# str_scores = "a,60|b,95|c,70|d,99"
# first = str_scores.split("|")

# full = first[0].split(",")
# maxm = int(full[1])
# name = full[0]

# for i in range(3):
#     sen = first[i].split(",")
#     if int(sen[1]) > maxm:
#         maxm = int(sen[1])
#         name = sen[0]

# print(name, maxm)





# num=[4, 2, 7, 2, 9]
# found=0
# for i in range(len(num)):
#     for j in range(1,len(num)):
#         if num[i]==num[j]:
#             found=num[i]
# print(found)



# cities=["ukt","thiruvallur","avadi","chennai"]
# winter=[12.3, 34.5, 56.4, 23.5]
# monsoon=[34.2, 33.2, 23.5, 21.5]
# summer=[67.4, 56.2, 23.4, 33.4]
# max=0
# name=0
# str=input("enter your season:")
# if str=="winter":
#     for i in range(len(winter)):
#         if max<winter[i]:
#             max=winter[i]
#             name=i
# if str=="summer":
#     for i in range(len(summer)):
#         if max<summer[i]:
#             max=summer[i]
#             name=i
# if str=="monsoon":
#     for i in range(len(monsoon)):
#         if max<monsoon[i]:
#             max=monsoon[i]
#             name=i
# print(cities[name])


# a= [10,20,30,40,50]
# sum=0
# for i in a:
#     sum+=i
# avg=sum/len(a)
# count=0
# for j in a:
#     if avg<j:
#         count+=1
# print(count)



# a="programming"
# unique=""
# for i in a:
#     if i not in unique:
#         unique+=i
# print(unique)


# a=["level", "hello", "madam", "world"]
# for word in a:
#     result=""
#     for i in range(len(word)-1,-1,-1):
#         result+=word[i]
#     if result==word:
#         print(word)



# str=[1, "hi", 3, "bye", 9]
# num=[]
# string=[]
# for i in str:
#     if i==i+0:
#         num.append(i)
#     if i==i+"":
#         string.append(i)
# print(num)
# print(string)


# a= "rajinianth is the superstar of kollywood"
# word=a.split(" ")
# first=word[0]
# for i in word:
#     if len(first)<len(i):
#         first=i
# print(first)


# a="Learning Python is interesting"
# word=a.split(" ")
# vowels="aeiouAEIOU"
# count=0
# max=0
# result=""
# for i in word:
#     for j in i:
#         if j in vowels:
#             count+=1
#     if count>max:
#         max=count
#         result=i
# print(result)


# a="This is a python program"
# word=a.split(" ")
# for i in word:
#     if len(i)>4:
#         print(i)


#  Remove Element at Index K

# num=[10,20,30,40]
# k=2
# result=[]
# for i in range(len(num)):
#     if i!=k:
#         result.append(num[i])
# print(result)


# a=["cat", "ball", "dog"]
# result=[]
# for word in a:
#     rev=""
#     for i in range(len(word)-1,-1,-1):
#         rev+=word[i]
#     result.append(rev)
# print(result)


# Find index of last occurrence

# a=[10, 20, 30, 20]
# find=20
# first=0
# for i in range(len(a)):
#     if a[i]==find:
#         first=i
# print(first)


# Reverse a list using slicing

# a=[1,2,3,4]
# print(a[::-1])


# Count words that contain letter 'a'

# a=["bat","dog","apple","rice"]
# count=0
# for word in a:
#     for j in word:
#         if j=="a":
#             count+=1
# print(count)
    
    
# Multiply each element by 2

# a=[1,2,3]
# result=[]
# for i in a:
#     product=i*2
#     result.append(product)
# print(result)


# Add two lists index-wise

# a=[1,2,3]
# b=[4,5,6]
# result=[]
# for i in range(len(a)):
#     for j in range(len(b)):
#         if i==j:
#             result.append(a[i]+b[j])
# print(result)

# Find length of longest word

# a=["hi","banana","apple"]
# max=""
# for i in a:
#     if len(max)<len(i):
#         max=i
# print(len(max))
        
        
# Remove duplicates but keep order

# a=[1,2,2,3,1]
# unique=[]
# for i in a:
#     if i not in unique:
#         unique.append(i)
# print(unique)


# Union of two lists (no duplicates)

# a=[1,2,3]
# b=[3,4,5]
# unique=[]
# for i in a:
#     if i not in unique:
#         unique.append(i)
# for j in b:
#     if j not in unique:
#         unique.append(j)
# print(unique)


# Print first 3 elements

# a=[10,20,30,40]
# result=[]
# for i in a[:3]:
#     result.append(i)
# print(result)


#  Print last 3 elements

# a=[1,2,3,4,5]
# value=3
# result=[]
# store=len(a)-value
# for i in range(store,len(a)):
#     result.append(a[i])
# print(result)


# Print elements at even indices

# a=[10,20,30,40,50]
# result=[]
# for i in range(len(a)):
#     if i%2==0:
#         result.append(a[i])
# print(result)


#  Find second largest

# a=[-10,0,10]
# max=0
# second_max=0
# for i in a:
#     if i>max:
#         max=i
# for j in a:
#     if j>second_max and j!=max:
#         second_max=j
# print(second_max)


# Find second smallest

# a=[10,5,8,3]
# min=a[0]
# second_min=a[0]
# for i in a:
#     if i<min:
#         min=i
# for j in a:
#     if j<second_min and j!=min:
#         second_min=j
# print(second_min)



# Remove every 3rd element

# a=[10,20,30,40,50,60,70]
# result=[]
# for i in a:
#     if i%3!=0:
#         result.append(i)
# print(result)



#  Multiply every element by its index

# a=[3,5,2,7]
# result=[]
# for i in range(len(a)):
#     product=i*a[i]
#     result.append(product)
# print(result)


# Convert list of strings to integers

# a=["10","20","30"]
# result=[]
# for i in a:
#     result.append(int(i))
# print(result)


# a=[1,2,3]
# b=[1,2,3]
# if a==b:
#     print("true")
# else:
#     print("false")
    
# or


# if len(a) != len(b):
#     result = False
# else:
#     result = True
#     for i in range(len(a)):
#         if a[i] != b[i]:
#             result = False
#             break
# print(result)


#  Count strings ending with 's'
 
# a=["cats","dog","lions"]
# count=0
# for i in a:
#     if i[-1]=="s":
#         count+=1
# print(count)


#  Rotate right by 2
 
# a=[10,20,30,40,50]
# n=2
# length=len(a)
# result=[]
# for i in range(length-n,length):
#     result.append(a[i])
# for i in range(length-n):
#     result.append(a[i])
# print(result)


# str=input("enter your username:")
# result=""
# for i in str.lower():
#     if (i>="a" and i<="z")  or i in "_0123456789":
#         result+=i
# print(result)



# str=input("enter your username:")
# result=""
# for i in str.upper():
#     if (i>="A" and i<="Z")  or i in "0123456789":
#         result+=i
# print(result)


# 2. An e-commerce platform imports product descriptions from various vendors, but the text often includes unwanted punctuation marks.
#  You must remove all pundiagonal_reverse_flat(mat)ctuation and return only letters (case unchanged) and spaces.
# Input: Best-Selling! Laptop, 2024 Edition.
#  Output: BestSelling Laptop 2024 Edition
# Input: Fresh, Organic; Apples.
#  Output: Fresh Organic Apples



# str="Fresh, Organic; Apples."
# output=""
# for i in str:
#     if (i>="a" or i>="A") or i in " 0123456789":
#         output+=i
# print(output)




# arr=[10,20,30,40,50]
# k=3
# total=len(arr)-k
# result=[]
# for i in range(total):
#     result.append(arr[i])
# print(result)


# arr=[1,2,3,4,5]
# max=arr[0]
# min=arr[0]
# for value in arr:
#     if value>max:
#         max=value
#     if value<min:
#         min=value 
# print(max-min)


# arr=[1,2,3,4,5]
# sum=0
# for i in range(len(arr)):
#     sum+=arr[i]
# print(sum)



# list=[1,1,2,6,1]
# value=0
# for i in range(len(list)-1):
#    value+=list[i] + list[i+1]
# print(value)   
  
  
  
# arr = [-10,0,10]
# second_max=arr[0]
# max=arr[0]
# for i in arr:
#     if i>max:
#         max=i
# for j in arr:
#     if second_max<j and j!=max:
#         second_max=j
# print(second_max)
    
     
      

# str="programming"
# unique=""
# for i in str:
#     if i not in unique:
#         unique+=i
# print(unique)


# str="hariharan"
# unique=""
# count=0
# found="false"
# for i in range(len(str)):
#     for j in range(len(str)):
#         if str[i] in str[j]:
#             unique+=str[i]
#             count+=1
#         if count==1:
#             found="true"
# if found=="true":
#     print(unique) 
        

# cities=["Chennai","Bengalur","Delhi","Hyderabad"]
# user=input("enter your city: ")
# summer=[150,200,10,0]
# mansoon=[100,300,400,450]
# winter=[10,3,1,0]
# max=0
# name=""
# if user=="summer":
#     for j in range(len(summer)):
#         if max<summer[j]:
#             max=summer[j]
#             name=j
# if user=="mansoon":
#     for j in range(len(mansoon)):
#         if max<mansoon[j]:
#             max=mansoon[j]
#             name=j
# if user=="winter":
#     for j in range(len(winter)):
#         if max<winter[j]:
#             max=winter[j]
#             name=j
# print(cities[name])


# str=["hi","cat"]
# result=""
# list=[]
# for i in str:
#     result=i.upper()
#     list.append(result)
# print(list)


# value=[1,2,3,4]
# mid=99
# length=len(value)//2
# print(length)



# str=["madam","car","level","bus"]
# count=0
# for word in str:
#     result=""
#     for ch in range(len(word)-1,-1,-1):
#         result+=word[ch]
#     if result==word:
#         count+=1
# print(count)
    
    
# str=["wow","no","mom","yes"]
# list=[]
# for word in str:
#     result=""
#     for ch in range(len(word)-1,-1,-1):
#         result+=word[ch]
#     if result==word:
#         list.append(result)
# print(list)


# str=["noon","racecar","dad"]
# max=str[0]
# for word in str:
#     result=""
#     for ch in range(len(word)-1,-1,-1):
#         result+=word[ch]
#     if result==word:
#         if len(result)>len(max):
#             max=result
# print(max)


# Find the Middle Element(s) of a List

# def middle(lst):
#     n = len(lst)
#     mid = n // 2
#     if n%2!=0:
#         return lst[mid]
#     else:
#         return lst[mid-1],lst[mid] 


# def insert_mid(lst, value):
#     mid = len(lst) // 2
#     new_list = []
#     for i in range(mid):
#         new_list.append(lst[i])
#     new_list.append(value)
#     for i in range(mid, len(lst)):
#         new_list.append(lst[i])
#     return new_list

# print(insert_mid([1,2,3,4], 99))



# str="hello world"
# word=str.split(" ")
# result=""

# for i in word:
#     empty=""
#     for ch in range(len(i)-1,-1,-1):
#         empty+=i[ch]
#     result+=empty+" "
# print(result)



# str="i love programming very much"
# word=str.split(" ")
# result=""
# for i in range(len(word)-1,-1,-1):
#     result+=(word[i])+" "
# print(result)


# def calculate_cart_total(cart):
#     m = 500
#     j = 3000
#     t = 1500
#     p = 10
#     total = 0
#     for i in cart:
#         full=i.split(" ")
#         if full[0]=="M":
#             total+=int(full[1])*m
#         if full[0]=="J":
#             total+=int(full[1])*j
#         if full[0]=="T":
#             total+=int(full[1])*t
#         if full[0]=="P":
#             total+=int(full[1])*p
#     print(total)
# calculate_cart_total(["M 3", "J 1", "T 2"]) 



# str = "suji,99|renuka,100|sujithra,100|yogi,80|sk,80|devi,78|raji,60|ragav,68|indhu,89|soori,90|karthik,100|siva,89"
# first=str.split("|")
# full=first[0].split(",")
# mark=int(full[1])
# name=full[0]
# for i in first:
#     sen=i.split(",")
#     if int(sen[1])>int(mark) :
#         mark=sen[1]
#         name=sen[0]
#     elif mark==sen[1] and sen[0]<name:
#         name=sen[0]
# print(name,mark)


# str = "suji,99|renuka,100|sujithra,100|yogi,80|sk,80|devi,78|raji,60|ragav,68|indhu,89|soori,90|karthik,100|siva,89"
# full=str.split("|")
# first=full[0].split(",")
# name=first[0]
# mark=first[1]
# for i in full:
#     second=i.split(",")
#     if int(second[1])>int(mark):
#         mark=second[1]
#         name=second[0]
#     elif mark==second[1] and second[0]<name:
#         name=second[0]
# print(name,mark)


# s = "hello world"
# words = s.split()    
# result = ""
# for w in words:
#     rev = ""        
#     for i in range(len(w)-1, -1, -1):
#         rev += w[i]
#     result += rev + " "
# print(result)   


# str="I am learning programming"
# word=str.split(" ")
# max=word[0]
# for w in word:
#     if len(w)>len(max):
#         max=w
# print(max)



# str="programming"
# res=""
# for ch in str:
#     if ch not in res:
#         res+=ch
# print(res)


# main="ababab"
# sub="aba"
# count=0
# for ch in range(len(main)):
#     if main[ch:ch+len(sub)]==sub:
#         count+=1
# print(count)
    
    
# num=100000
# count=0
# if num>1 and num<100000:
#     while num>0:
#         num=num//10
#         count+=1
#     print(count)
# else:
#     print("false")


# str="programming"
# sub="pro"
# result=""
# s_i=-1
# e_i=-1
# for ch in range(len(str)-len(sub)+1):
#     if str[ch:ch+len(sub)]==sub:
#         s_i=ch
#         break
    
# if s_i==-1:
#     print("false")
    
# else:
#     e_i=s_i+len(sub)
#     for i in range(len(str)):
#         if i<s_i or i>=e_i:
#             result+=str[i]
#     print(result)


# num = 1234
# reverse = 0

# while num > 0:
#     digit = num % 10
#     reverse = reverse * 10 + digit
#     num = num // 10

# print(reverse)

