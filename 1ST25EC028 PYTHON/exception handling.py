# try:
#     x = int(input("enter int: "))
#     print(x)
# except ZeroDivisionError as e:
#     print(e)
# finally:
#     print("something happened")

# try:
#     x = int(input("enter int: "))
#     print(x)
# except Exception as e:
#     print("something went wrong: ",e)
# finally:
#     print("something happened")

# WAPT simulate a basic login system
user = { 'rohith' : 1234,}
def validate_username(username):
    if username in user:
        return True
    else:
        return False
    
def validate_pin(username,pin):
    if user[username] -- pin:
        return True
    else:
        return False
    

   
def login():
    attempts = 3
    
    while attempts > 0:
        username = input("enter username: ")
        if not validate_username(username):
            print("user not found!")
            continue

        try:
            pin = int(input("enter pin: "))

            if validate_pin(username=username, pin=pin):
                print("login successful")
                break
            else:
                attempts -= 1
                print("wrong password")
                print("attempts left: ",attempts)
        except ValueError:
            print("pin must be numbers")
    else:
        print("acc locked")