# User Registration validation system 
def valid_name(name):
    name=name.strip()
    if not name:
        return False,"Name cannot be empty"
    if len(name)<3:
        return False,"Minimum 3 characters"
    if not name.isalpha():
        return False,"Only alphabets allowed"
    return True,"valid Name"
def valid_age(age):
    if age<18 or age>60:
        return False,"Must be between 18 and 60"
    return True,"valid Age"
def user_nameregistration(name):
    name_status,name_message=valid_name(name)
    if not name_status:
        print(name_message)
        return
    try:
        user_age=int(input("Enter Your Age:- "))
        age_status,age_message=valid_age(user_age)
        if not age_status:
            print(age_message)
            return
        print("🎉 User registered successfully")
    except ValueError:
        print("Age must be a Number")
    

user_name=input("Enter your Name:- ")
user_nameregistration(user_name)

