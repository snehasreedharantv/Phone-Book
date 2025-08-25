main_dict={}
while True:
    choice=int(input("1.add contact\n 2.view contact\n 3.update contact\n 4.delete contact\n 5.exit\n select your choice:"))
    if choice==1:
        sub_dict={}
        na=input("enter the name:")
        sub_dict["name"]=na
        ph_list=[]
        x=int(input("how many phone no.s are inserted into the list:"))
        for i in range(x):
            ph=int(input("enter the phone no:"))
            ph_list.append(ph)
        sub_dict["phone"]=ph_list
        em_list=[]
        y=int(input("how many emails are inserted into the list:"))
        for i in range(y):
            em=input("enter the email id:")
            em_list.append(em)
        sub_dict["email"]=em_list
        main_dict[na]=sub_dict
        print("added successfully")
    elif choice==2:
        ch=int(input("1.view all contact\n 2.view a single contact\n select your choice:"))
        if ch==1:
            print(main_dict)
        elif ch==2:
            n=input("which contact do you want to view?")
            if n in main_dict:
                print(main_dict[n])
            else:
                print("contact doesn't exist")
        else:
            print("invalid choice")
    elif choice==3:
        y=input("which contact do you want to update:")
        if y in main_dict:
            print(main_dict[y])
            ch=int(input("1.update name\n 2.update phone no\n 3.update email\n select your choice:"))
            if ch==1:
                new_name=input("enter the new name:")
                main_dict[y]["name"]=new_name
                sub=main_dict.pop(y)
                main_dict[new_name]=sub
                print(main_dict[new_name])
            elif ch==2:
                print(main_dict[y]["phone"])
                pos=int(input("which position do you want to update:"))
                pos-=1
                new_ph=int(input("enter new phone no:"))
                main_dict[y]["phone"][pos]=new_ph
                print(main_dict[y]["phone"])
            elif ch==3:
                print(main_dict[y]["email"])
                pos=int(input("which position do you want to update:"))
                pos-=1
                new_em=input("enter the email:")
                main_dict[y]["email"][pos]=new_em
            else:
                print("invalid choice")
        else:
            print("contact doesn't exist")
    elif choice==4:
        y=input("which contact do you want to delete:")
        if y in main_dict:
            print(main_dict[y])
            ch=int(input("1.delete name\n 2.delete phone no\n 3.delete email\n select your choice:"))
            if ch==1:
                del main_dict[y]
                print(main_dict)
            elif ch==2:
                print(main_dict[y]["phone"])
                pos=int(input("which position do you want to delete:"))
                pos-=1
                del main_dict[y]["phone"][pos]
                print(main_dict[y]["phone"])
            elif ch==3:
                print(main_dict[y]["email"])
                pos=int(input("which position do you want to delete:"))
                pos-=1
                del main_dict[y]["email"][pos]
                print(main_dict[y]["email"])
            else:
                print("invalid choice")
        else:
            print("contact doesn't exist")
    elif choice==5:
            break
    else:
            print("invalid choice")