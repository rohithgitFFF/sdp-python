

# file = open("student.txt",'r')
# print(file.read())

# line1 = file.readline()
# print(line1)

# lines = file.readline()
# print(lines)

# file.close()

# file = open("student.txt",'w')
# file.writelines([
#     sup!
# ])
# file.close()

# with open('student.txt','r')

import re       
email = input("Enter email id: ")
pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
if re.match(pattern, email):
    print("Valid Email ID")
else:
    print("Invalid Email ID")
    