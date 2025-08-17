#بسم الله
import json
#-------------------#
from validation import *
#-------------------#
class Newuser:
            userdataDict = {}
            backeddata = {}
            def __init__(self,fname, lname, password, email, mobile):
                self.fname = fname
                self.lname = lname
                self.password = password
                self.email = email
                self.mobile = mobile
                self.userdataDict[email] = [password, fname, lname, mobile]
            @classmethod
            def save(self):
                with open("userdata.txt") as myfile:
                    self.backeddata = json.load(myfile)

            @classmethod
            def load(self):
                with open("userdata.txt", "w") as myfile:
                    if len(self.backeddata) >0:
                        self.userdataDict = {**self.backeddata, **self.userdataDict}
                        json.dump(self.userdataDict, myfile)
                    else:
                        #myfile.write(f"{self.userdataDict}")
                        json.dump(self.userdataDict, myfile)

#-------------------#
loggedinuser = {}
op = input(f"welcome!, please choose on of those options to proceed: \n 1)Registration \n 2)Login \n \n")
if op == '1':
    done, fname, lname, password, email, mobile =  RegFun()
    if done == 1:
        user1 = Newuser(fname, lname, password, email, mobile)
        #print(user1.fname)
elif op == '2':
        useremail = input("please enter your email: ")
        userpass = input("please enter your password: ")
        with open("userdata.txt") as myfile:
            usersdata = json.load(myfile)

        try:
            if usersdata[useremail][0] == userpass:
                loggedinuser[useremail] = usersdata[useremail] #logging in
                print("logged in successfully")
            else:
                print("your credentials do not match, please check your password and try again")
        except Exception as KeyError:
             print("your user does not exist, check your credentials and try again")
else:
    print("Unrecognizable choice!, please refresh and try again")
#--------------------#
class Newproject:
                projectsDict = {}
                retrievedprojects = {}
                def __init__(self, title, details, totalTarget, startTime, endTime):
                    self.title = title
                    self.details = details
                    self.totalTarget = totalTarget
                    self.startTime = startTime
                    self.endTime = endTime
                    self.projectsDict[next(iter(loggedinuser))] = [title, details, totalTarget, startTime, endTime]

                @classmethod
                def save(self):
                    try:
                        with open ("projectsdata.txt") as myfile:
                            self.retrievedprojects = json.load(myfile)
                    except:
                         print("there is no projects found to retrieve")
                         
                @classmethod
                def load(self):
                    with open("projectsdata.txt", "w") as myfile:
                        #if len(self.retrievedprojects) >0:
                            self.projectsDict = {**self.retrievedprojects, **self.projectsDict}
                            json.dump(self.projectsDict, myfile)
                        # else:
                        #     json.dump(self.projectsDict, myfile)
#--------------------#
with open("projectsdata.txt") as myfile:
     allProjects = json.load(myfile)

if len(loggedinuser) > 0:
    op2 = input(f"1)upload my project \n 2) view others' projects \n 3) edit my project \n 4) delete my project \n 5) search for a project \n enter a choice: " )
    if op2 == '1':
        with open("projectsdata.txt") as file0:
              testuser =json.load(file0)
        if next(iter(loggedinuser)) in testuser: print("you already added your project, you an delete or edit it")
        else: 
            donee, title, details, totalTarget, startTime, endTime = projectdata()
            if donee == 1:
                project1 = Newproject(title, details, totalTarget, startTime, endTime)
    elif op2 == '2':
         for i in allProjects:
              print(f"\ndeveloper email: {i} \nproject title: {allProjects[i][0]} \nproject description: {allProjects[i][1]} \nFund targe: {allProjects[i][2]} \nstart date: {allProjects[i][3]} \nend date: {allProjects[i][4]} \n -------------------------------")
        #print(allProjects)
    elif op2 == '3':
        with open("projectsdata.txt") as file1:
             projecttoedit = json.load(file1)
        op3 = input(f"choose the field you want to edit:\n1)title\n2)Fund\n3)description\n4)start date\n5)end date")
        if op3 == '1':
            newtitle = input("enter the new title: ")
            if len(newtitle) > 0:
                projecttoedit[next(iter(loggedinuser))][0] = newtitle
            else:
                 print("the title can not be empty, edits declined")
        elif op3 == '2':
            try:
                newfund = int(input("enter your new fund: "))
                if newfund > 0:
                    projecttoedit[next(iter(loggedinuser))][2] = newfund
                else:
                    print("fund can not be zero, edits declined")
            except Exception as TypeError:
                print("make sure you enter numbers only")
        elif op3 == '3':
            newdesc = input("enter your new description")
            if len(newdesc) >=30:
                projecttoedit[next(iter(loggedinuser))][1] = newdesc
            else:
                print("your description is too short, edits declined")
        else:
            print("invalid choice, please try again")


        with open ("projectsdata.txt", "w") as file2:
            json.dump(projecttoedit, file2)


    elif op2 == '4':
        sure = input("are you sure you want to delete your project? y/n")
        if sure == 'n':
            print("your project was NOT deleted")
        if sure == 'y':
            with open("projectsdata.txt") as file:
                datatodelete = json.load(file)
                del datatodelete[next(iter(loggedinuser))]
            with open("projectsdata.txt", "w") as filee:
                json.dump(datatodelete, filee)
                # print(datatodelete)
                # print(type(datatodelete))
    elif op2 == '5':
        with open("projectsdata.txt") as file3:
            projecttosearch = json.load(file3)
            values = list(projecttosearch.values())

        qu = input("enter a start date to search with (in this format: mm-dd-yyyy)")
        n = 0
        for i in values:
            
            if i[3] == qu:
                print(f"\ndeveloper email: {list(projecttosearch)[n]} \nproject title: {i[0]} \nproject description: {i[1]} \nFund targe: {i[2]} \nstart date: {i[3]} \nend date: {i[4]} \n -------------------------------")
            n+=1
        if n > len(values):
             print("no projects found!")
            

    
    else:
         print("invalid choice, please try again")
         
#--------------------#
#----- uploading and testing --->
#print(user1.fname)
Newuser.save()
#print(type(Newuser.backeddata))
#print(Newuser.backeddata)
#print(Newuser.userdataDict)
Newuser.load()
#print(loggedinuser)
Newproject.save()
#print(Newproject.retrievedprojects)
#print(Newproject.projectsDict)

Newproject.load()