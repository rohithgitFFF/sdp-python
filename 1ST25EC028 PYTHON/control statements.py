# # 1 WAPTC if number is even
# n = int(input("enter integer number: "))
# if n % 2 == 0:
#     print(f"{n} is even")
# else:
#     print(f"{n} is not even")

# # 2 WAPTC if a string is a palindrome
# s = input("enter string: ")
# if (s[-1:-10:-1]) == s :
#     print("the string is a palindrome")
# else:
#     print("its not")

# 3 WAP to check if a character is a vowel
# c = input("enter the character: ")
# if c in { 'a', 'i', 'e', 'o', 'u', 'A', 'E', 'I', 'O', 'U'}:
#     print("its a vowel")

# c = input("enter a character: ")
# if c in 'aeiouAEIOU':
#     print(f"'{c}' is a vowel")

# 4 WAPTC if character is uuppercase.
# c = input("enter a character: ")
# if 65 <= ord(c) <= 90 :
#     print(f"'{char}' is uppercase.")
# else :
#     print(f"'{char}' is not uppercase.")

# 5 WAPTC whether the string is a keyword or not
# import keyword
# s = input("enter string: ")
# if s in keyword.kwlist:
#     print("its a keyword")
# else:
#     print("its not")n

#-----------------------------------------------------------------------------------------------------
# if elif else

# 1 WAPTC number is +ve, -ve or 0
# num = int(input("enter number: "))
# if num > 0:
#     print(f"'{num}' is +ve")
# elif num < 0:
#     print(f"'{num}' is -ve")
# else:
#     print(f"'num' is zero")
 
#-----------------------------------------------------------------------------------------------------
# MATCH CASE 
# 1 WAPT numbers (1 to 3) in words
# n = int(input("enter a number  1 to 3: "))
# match n:
#     case 1:
#         print("one")
#     case 2:
#         print("two")
#     case 3:
#         print("three")
#     case _:
#         print("not valid!!!!") 

# 2 WAP to build a calculator to perform
# n1 = int(input("enter number 1: "))
# n2 = int(input("enter number 2: "))
# operation = input("enter the operation (+,-,*,/):  ")
# match operation:
#     case '+' :
#         print(n1 + n2)
#     case '-' :
#         print(n1 - n2)
#     case '*':
#         print(n1 * n2)
#     case '/':
#         if n2 != 0:
#             print(n1/n2) 
#         else:
#             print("∞")
#     case _ :
#         print("not valid!!!") 





        

