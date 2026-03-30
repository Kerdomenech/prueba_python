'''name of the diccionary'''
z=[]


''' add new students function'''
'''1.addnewstudent'''
def add_news():
    ''' income data'''
    name =((input("what's your name?\n")))
    idcard =(int(input("what's you ID number?\n")))
    age = (int (input ("how old are you?\n")))
    program =(input(" what do you study?\n"))
    status =("the status is active")
    print ("-------------------------------------------------------------------------------------------------------------------------")
    print (f"{name} was added with the id {idcard} and age {age} in the program {program} and {status} with successful")
    print ("--------------------------------------------------------------------------------------------------------------------------")
    
    '''add of the list'''
    z.append ({"name":name,"id":id,"age":age,"program":program,"status":status})


''' this function show me the list of the students'''
'''2.list'''
def consult_list ():

    if not z:
        print ("the student isn't on the list")
    
    else:
        for e in z:
            print ("z[]")

''' this function is to find some student'''
'''3.find a'''
def find_e():
    ''' asking some data of the student'''
    idc =(float(input("what is your id card? \n")))
    ''' this a bool variable'''
    found= False
    ''' this "for" let me know what is the status of the id.'''
    '''  it's not found, return false and close the loop'''
    for e in z:
        if idc == (e["idcard"]):
            print (f"this idcard was found")
            found=True
            return e
        elif not found:
            print ("the idcard wasn't found")

''' this function let me change the students's name or id or some data that we need to change'''
'''4.update'''
def Up_date():
    newdata= add_news()
    
    if newdata is None:
        print ("student wasn't found")
        return

    print ("---What do you want to update---")
    print("1. id card")
    print ("2.Student's name")
    print("3.Go out ")
    
    update_choose = (int(input ("what is your choose?")))

    if update_choose == 1:
        name =(input("student's name"))
        newdata.update({"name":name})
    
    if update_choose == 2:
        id =(input("student's id"))
        newdata.update({"id":idcard}) 

    if update_choose == 3:
        print (" exiting sub menu")

''' this functions is to delete some student'''
'''5.delete'''
def delet_e():
    supr_e = add_news()
    
    if supr_e is None:
        print("the student isn't found")
        return
    z.remove(supr_e)
    print ("The student was remove")



    



adm=[True]


while adm:
    print ("---------------------------------")
    print ("---STUDENT'S MANAGEMENT SYSTEM---")
    print ("---------------------------------")
    print ("1.Add new student")
    print ("2.Consult the list")
    print ("3.Find a student")
    print("4.Update the student")
    print ("5.Delete ")
    print ("6. Exit")

    Select_op= (input(" which option do you choose?:\n "))

    if Select_op =="1":
        add_news()

    elif Select_op =="2":
        allist = consult_list()
        print ("allist")
    
    elif Select_op =="3":
        est= find_e()

    elif Select_op =="4":
        Up_date()

    elif Select_op =="5":
        delet_e()

    elif Select_op =="6":
        print(" Thanks for Using Student's Management System")


adm()
