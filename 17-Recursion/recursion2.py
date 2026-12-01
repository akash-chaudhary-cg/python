# Q-1

# def Even_sum(n):
#     if n == 0:
#         return 0
#     return n%10 + Even_sum(n//100)
# print(Even_sum(583246))

# Q-2

# rev = 0
# def Reverse_num(n):
#     global rev
#     if n == 0 :
#         return 0
#     digit = n % 10 
#     rev = rev*10 + digit
#     Reverse_num(n//10) 
#     return rev    

# print(Reverse_num(4827))

# Q-3

# output=True
# def palindrome(text):
#     if len(text) <=1:
#         return True
#     if text[0] != text[-1]:
#         return False
#     return palindrome(text[1:-1])
# print(palindrome("level"))

# Q-4

# counter=0
# def count_char(word, character):
#     global counter
#     if len(word) == 0:
#         return counter
#     if character == word[0]:
#         counter += 1
#     return count_char(word[1:], character)
# print(count_char("programming", "m"))

# Q-5

# def gcd(a,b):
#     if b==0:
#         return a
#     return gcd(b,a%b)
# print(gcd(18,12))
    # if n == 1:
    #     return True
# Q-6


# def prime(n,d=2):
#     if d*d>n :
#         return True
#     if n%d==0:
#         return False
#     return prime(n,d+1)
# print(prime(1))

# Q-7

# new_str= ""
# def Occurrence(n,m):
#     global new_str
#     if n=="":
#         return new_str
#     if n[0]!=m:
#         new_str += n[0]
#     return Occurrence(n[1:],m)
# print(Occurrence("mississippi","s"))

# Q-8

# def binary(n):
#     if n==0:
#         return 
#     binary(n//2)
#     print( n%2, end="")
# binary(13)

# Q-9

# def check_digits(num):
#     if num == "":
#         return True

#     if num[0] < "0" or num[0] > "9":
#         return False

#     return check_digits(num[1:])

# print(check_digits("50291"))

# Q-10

# def Digit_root(n):
#     if n==0:
#         return 0
#     n = n%10 + Digit_root(n//10)
#     return n%10 + Digit_root(n//10)
# print(Digit_root(9875))