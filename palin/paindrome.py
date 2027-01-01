# st="m@3095$o**0__%"
# st2=""

# for i in st:
#     if i.isalpha():
#         st2+=i


# if st2==st2[::-1]:
#     print("palindrome")
# else:
#     print("not palindrome")


# len 
        
# l=[1,2,3,4,5]
# cnt=0
# for i in l:
#     cnt=cnt+1
# print(cnt)

# max


# l=[1,2,3,4,5]
# mx=l[0]
# for i in range(len(l)):
#     if l[i]>mx:
#         mx=l[i]

# print(mx)


# min



# l=[1,2,3,4,5]
# min=l[0]
# for i in range(len(l)):
#     if l[i]<min:
#         min=l[i]

# print(min)

# sum
# l=[1,2,3,4,5]
# sum=0
# for i in range(len(l)):
#     sum=sum+l[i]

# print(sum)

# sort

# l=[5,4,3,2,1]

# for i in range(len(l)):
#     for j in range(i+1,len(l)):
#         if l[i]>l[j]:
#             l[i],l[j]=l[j],l[i]


# print(l)




# l=[2,3,5,9,1]

# for i in range(len(l)):
#     for j in range(i+1,len(l)):
#         if l[i]<l[j]:
#             l[i],l[j]=l[j],l[i]


# print(l)


# reverse


# l=[4,5,6,7,8,9]

# k=l[::-1]
# print(k)

# p=[]
# for i in range(len(l)-1,-1,-1):
#     p.append(l[i])


# print(p)


# st="m@3095$o**0__%"
# st2=""

# for i in st:
#     if i.isalpha():
#         st2+=i


# if st2==st2[::-1]:
#     print("palindrome")
# else:
#     print("not palindrome")


# len 
        
# l=[1,2,3,4,5]
# cnt=0
# for i in l:
#     cnt=cnt+1
# print(cnt)

# max


# l=[1,2,3,4,5]
# mx=l[0]
# for i in range(len(l)):
#     if l[i]>mx:
#         mx=l[i]

# print(mx)


# min



# l=[1,2,3,4,5]
# min=l[0]
# for i in range(len(l)):
#     if l[i]<min:
#         min=l[i]

# print(min)

# sum
# l=[1,2,3,4,5]
# sum=0
# for i in range(len(l)):
#     sum=sum+l[i]

# print(sum)

# sort

# l=[5,4,3,2,1]

# for i in range(len(l)):
#     for j in range(i+1,len(l)):
#         if l[i]>l[j]:
#             l[i],l[j]=l[j],l[i]


# print(l)


# l=[2,3,5,9,1]

# for i in range(len(l)):
#     for j in range(i+1,len(l)):
#         if l[i]<l[j]:
#             l[i],l[j]=l[j],l[i]


# print(l)


# reverse


# l=[4,5,6,7,8,9]

# k=l[::-1]
# print(k)

# p=[]
# for i in range(len(l)-1,-1,-1):
#     p.append(l[i])


# print(p)


# l=[10,20,30,40,50]

# for i in range(len(l)):
#     print(l[i])



# l = [4, 5, 6, 7, 8, 9]

# left = 0
# right = len(l) - 1

# while left < right:
#     l[left], l[right] = l[right], l[left]

#     left += 1
#     right -= 1

# print(l)



# l = [1, 2, 3, 3, 4, 4, 5]

# unique = []
# duplicate = []

# for i in l:
#     if i not in unique:
#         unique.append(i)
#     else:
#         duplicate.append(i)

# l = unique + duplicate
# print("count of duplicates",len(duplicate))
# print(l)

# l = [1, 2, 3, 3, 4, 4, 5]


# for i in range(len(l)):
#     for j in range(i+1,len(l)-1):
#         if l[i]==l[j]:
#             l[i+1],l[j+1]=l[j],l[i]


# print(l)

# s = input("Enter a string: ")
# i = 0
# j = len(s)-1
# while i < j:
#     if s[i] != s[j]:
#         print("Not Palindrome")
#         break
#     i += 1
#     j -= 1
# else:
#     print("Palindrome")


# s = input("Enter a string: ")
# rev=""
# for i in rev:
#     rev=i+rev
# if s==rev:
#     print("palindrome")
# else:
#     print("not palindrome")


# s = input("Enter a string: ")

# count_num = 0
# count_alpha = 0
# count_special=0
# for i in s:
#     if i.isdigit():
#         count_num += 1
#     elif i.isalpha():
#         count_alpha += 1
#     else:
#         print("enetr only alpha num ")
    
  
    
    
    

# print("Alphabets:", count_alpha)
# print("Numbers:", count_num)

# l1=[1,2,3,4,5,6]
# l2=[1,2,4,6,7]
# l3=[]

# for i in l1:
#     for j in l2:
#         if i==j:
#             l3.append(i)

# print(l3)


# st=input("enetr string : ")
# v=['a','e','i','o','u','A','E','I','O','U']
# new=""
# for i in st:
#     if i in v:
#         new=new+'*'
#     else:
#         new=new+i

# print(new)




# st=input("enetr string : ")
# v=['a','e','i','o','u','A','E','I','O','U']
# new=""
# for i in st:
#     if i in v:
#         pass
#     else:
#         new=new+i

# print(new)



# st=input("enetr string : ")
# v=['a','e','i','o','u','A','E','I','O','U']
# new=""
# for i in st:
#     if i in v:
#         pass
#     else:
#         new=new+i

# print(new)

# st=input("enetr string : ")
# v=['a','e','i','o','u','A','E','I','O','U']
# new=""
# for i in st:
#     if i in v:
#         pass
#     else:
#         new=new+i

# print(new)




st=input("enetr string : ")
v=['a','e','i','o','u','A','E','I','O','U']
new=""
for i in st:
    if i in v:
        pass
    else:
        new=new+i

print(new)
