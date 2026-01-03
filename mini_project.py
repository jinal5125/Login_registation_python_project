db = {} #main dictionary

def registration(name,email,password,subject,city):
    global db
    sub_dict = {}
    sub_dict["name"]=name
    sub_dict["subject"]=subject
    sub_dict["email"]=email
    sub_dict["password"]=password
    sub_dict["city"]=city

    if email in db.keys():
        return "user already exist..!!"
    else:
        db[email] = sub_dict
        return "Successfully registation done..!!"

def login(email,password):
    global db
    if email in db.keys():
        if password == db[email]["password"]:
            return f"welcome {db[email]["name"]}"
        else:
            return "password does not match..!!"
    else:
        return "invalid email address..!!"
    

menu ="""
    1)Registation
    2)login
"""
status = True
while status:
    print(menu)
    choice = int(input("Enter your choice:"))
    if choice == 1:
        name = input("Enter your name:")
        email = input("Enter your email:")
        password = int(input("Enter your password:"))
        subject = input("Enter your subject:")
        city = input("Enter your city:")

        res = registration(name,email,password,subject,city)
        print("RESPONS :",res)

    else:
        email = input("Enter your email:")
        password = int(input("Enter your password:"))

        res = login(email,password)
        print(res)
    
    print("----------------------------")

    choice_exit = input("Do you want to perform more operations? press 'y' or 'n' ").lower()
    if choice_exit == 'n' or choice_exit == 'no':
        status = False
