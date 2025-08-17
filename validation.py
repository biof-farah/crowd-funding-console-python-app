import re
def RegFun():
    done = 0
    fname = input(f"please enter your first name: ")
    if re.match("^[A-Za-z]+$", fname):
        lname = input(f"please enter your last name: ")
        if re.match("^[A-Za-z]+$", lname):
            email = input("please enter your email: ")
            if re.match(r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$', email):
                password = input("please enter your password *at least for characters: ")
                if len(password) >= 4:
                    repass = input("please confirm your password: ")
                    if repass == password:
                        mobile = input("enter your mobile phone: ")
                        if re.match("^01[0-2,5]\d{8}$", mobile):
                            print("user was added successfully!")
                            done = 1
                        else:
                            print("invalid mobile number, please try again")
                    else:
                        print("password does not match, please try again.")
                else:
                    print("your password is less than four characters, please try again")
            else:
                print("your email format is incorrect")
        else:
            print("invalid name,YOUR NAME MUST CONTAIN LETTERS ONLY, AND CANNOT BE EMPTY! please try again.")
    else:
        print("invalid name, please try again.")
    return done, fname, lname, password, email, mobile
#------------------------------#
def projectdata():
    done = 0
    title = input(f"note that you can add one project, you can delete it or edit it \nenter title of your project: ")
    if len(title) >=1:
        details = input("write your details, make sure that your description is at least 30 characters long: ")
        if len(details) >=30:
            try:
                totalTarget = int(input("enter you target (et. 25000): "))
                if totalTarget > 0:
                    startTime = input("enter your start date (in this format mm-dd-yyyy): ")
                    if re.match("^(0[1-9]|1[012])[-](0[1-9]|[12][0-9]|3[01])[-](19|20)\d\d$", startTime):
                        endTime = input("enter your end date (in this format mm-dd-yyyy): ")
                        if re.match("^(0[1-9]|1[012])[-](0[1-9]|[12][0-9]|3[01])[-](19|20)\d\d$", endTime):
                            print("your project was added successfully!")
                            done =1
                        else:
                            print("your format is not accepted, please try again.")
                    else:
                        print("your format is not accepted, please try again.")
                else:
                    print("and your charge can not be zero")
            except Exception as TypeError:
                print("make sure you enter numbers only")
        else:
            print("your details is too short, please try again.")
    else:
        print("your title can not be empty")
    return done, title, details, totalTarget, startTime, endTime