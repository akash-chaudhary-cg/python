# Q-1

# def Message(n):
#     if n==0:
#         return
#     print("Hello")
#     return Message(n-1)
# Message(3)

# Q-2

# def Even(n):
#     if n==0:
#         return 
#     Even(n-1)
#     if n%2==0:
#         print(n,end=" ")
# Even(10)

# Q-3

# sum = 0
# def Addition_Odd(n):
#     global sum
#     if n%2!=0:
#         sum += n
#     if n==0:
#         return sum
#     return Addition_Odd(n-1)
# print(Addition_Odd(7))  

# Q-4

# def Appears(n,m):
#     if n==0:
#         return 0
#     if n%10==m:
#         return 1 + Appears(n//10,m)
#     else:
#         return Appears(n//10,m)
# print(Appears(52525,5))

# Q-5

# mul = 0
# def Product(n):
#     global mul
#     if n==1:
#         return mul
#     if n==0:
#         return 1
#     return n%10 * Product(n//10) 
# print(Product(234))

# Q-6

# def First_digit(n):
#     if n<10:
#         return n 
#     return First_digit(n//10)
# print(First_digit(5837))

# Q-7

# def Contains(n,m):
#     if n==0:
#         return False
#     if n%10==m:
#         return True
#     return Contains(n//10,m)
# print(Contains(4826,8))

# Q-8

# count = 0
# def length(str):
#     global count
#     if str=="":
#         return count
#     if str[0]!="":
#         count += 1
#     return length(str[1:])
# print(length("coding"))

# Q-9

# Vowels_count = 0
# def Vowels(str):
#     global Vowels_count
#     if str == "":
#         return Vowels_count
#     if str[0] in "aeiou":
#         Vowels_count += 1
#     return Vowels(str[1:])
# print(Vowels("education"))

# Q-10

# def Palindrome(Pali_str,f_index,l_index):
#     if f_index>=l_index:
#         return True
#     if Pali_str[f_index]==Pali_str[l_index]:
#         return Palindrome(Pali_str , f_index + 1 , l_index - 1  )
#     return False

# print(Palindrome("level",0,len("level")-1))