# WAPTP any message 10 times
# i = 1
# while i <= 10 :
#     print("learning loop")
#     i += 1

# 2 WAPTP N NATURAL NUMBERS
# n = int(input("enter n: ")) 
# i = 1
# while i <= n: 
#     print(i)
#     i += 1

# 3 WAPTP even numbers between the range 1 to 100
# i = 2
# while i <= 100 :
#     print(i)
#     i += 2

# 4 WAP TO DISPLAY THE MULTIPLES OF A GIVEN NO.
# n = int(input("enter the number: "))
# i = 1
# while i <= 10:
#     print(n * i)
#     i += 1

# 5 waptf the sum of individual digits of a given number

    

# 6 WAPT REVERSE A GIVEN INTEGER WITHOUT CONVERTING TO STRING
# n = int(input("enter the number: "))
# d1 = 0
# while n > 0:
#     d2 = n % 10 
#     d1 = d1 * 10 + d2
#     n = n // 10

# print(d1)

# 7 WAPT FIND REQUIRED 
# s1 = input("enter string: ")
# s2 = input("enter string: ")
# i = 0
# o = 0
# while  i < len(s1) :
#     if s1[i] == s2[i]:
#         o += 1
#     i += 1
# print(o)

#  WAPT ALL CHARACTERA PRESENT IN A STRING
# string = input("enter string: ")
# for char in string:
#     print(char)

# WAPT REVERSE A STRING WITHOUT USING SLICING
# string = input("enter string: ")
# rev = ''
# for char in string:
#     rev = char + rev
# print(rev)

# WAPT replace space by '*'
# string = input("enter string= ")
# string2 = string.replace(" ","*")
# print(string2)

# string = input("enter the string: ")
# string2 = ''
# for char in string :
#     if char != ' ' :
#         string2 = string2 + char 
#     else :
#         string2 = string2 + '*'
# print(string2)

# WAPT GET REQUIED O/P
# s1 = input("enter the string: ")
# word = ''
# out = {}
# for char in s1 :
#     if char != ' ' :
#         word += char
#     else:
#         out[word] = len(word)
#         word = '' 
# out[word] = len(word) 
# print(out)

# s1 = input("enter the string: ")
# out = {}
# for word in s1.split():
#     out[word] = len(word)
# print(out)    

# RANGE
# for num in range(1,11):
#     print(num)

# WAPTP the all character and its index value of a string
s = input("enter string: ")
for index in range(len(s)):
    print(f"{index} - {s[index]}")
    

    































