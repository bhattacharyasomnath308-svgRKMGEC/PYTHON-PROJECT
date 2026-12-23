import mysql.connector as m
import random
from prettytable import PrettyTable 
print("Welcome to my CS project Session 2024-25")
def Connect():
   try:
    global hst,usr,pwd,db,con1
    hst=input("\nEnter the host:")
    usr=input("Enter the username:")
    pwd=input("Enter the password of sql:")
    db=input("Enter the database to work on:")
    con1=m.connect(host=hst,user=usr,password=pwd)
    cur=con1.cursor()
    cur.execute("Create database if not exists "+db)
    con1.close()
   except:
      print("Any one of the above input is incorrect please enter again")
      hst=input("\nEnter the host:")
      usr=input("Enter the username:")
      pwd=input("Enter the password of sql:")
      db=input("Enter the database to work on:")
      con1=m.connect(host=hst,user=usr,password=pwd)
      cur=con1.cursor()
      cur.execute("Create database if not exists "+db)
      con1.close()
def Captcha():
   global cap,con1
   j=random.randint(1,4)
   if j==1:
     print("\nSo*MsA&n")
   elif j==2:
     print("\nN1t54ja#%")
   elif j==3:
     print("\nSu@!vaEE")
   elif j==4:
    print("\n720@^^+$")
   cap=input("Enter the above captcha:")
   con1=m.connect(host=hst,user=usr,password=pwd,database=db) 
def Mainbody():
 if con1.is_connected():
    cur=con1.cursor()
    if cap=="So*MsA&n" or cap=="N1t54ja#%" or cap=="Su@!vaEE" or cap=="720@^^+$":
       print("Login successfull!!")
       print("available trains are:")
       print("\nVandeBharat\nDurontoExpress\nRajdhaniExpress\nShatabdiExpress")
       while True:
        trn=input("Enter the train you want to book and see details for:")
        c=0
        while True:
         cur.execute("CREATE TABLE IF NOT EXISTS "+trn+" (Seatno INT Primary Key,Class Varchar(40),NameOfPass Varchar(40),Age INT,Gender Varchar(3),FoodChoice Varchar(30),Destination Varchar(40),Boarding Varchar(30))")
         print("\nPress 1 for seeing the details:")
         print("Press 2 for booking:")
         print("Press 3 for ticket cancellation")
         print("Press 4 for logging out:")
         ch=int(input("Enter you choice(1-4):"))
         if ch==1:
          if trn=="VandeBharat":
             tktprice=1200
             print("\n200 seats available")
             pr=input("Do you want to know details about the train price(Y/N):")
             if pr.lower()=="y":
                 print("\nExecutive Chair Car:Rs 2500 per")
                 print("Chair Car:Rs 1500 per")
          elif trn=="DurontoExpress":
             print("\n22 seats available")
             pr=input("Do you want to know details about the train price(Y/N):")
             if pr.lower()=="y":
                 print("\nAC1:Rs 2000 per\nAC2:Rs 1500 per\nAC3:Rs 1000 per")
                 print("\nS1:Rs 500 per\nSeating:Rs 200 per")
          elif trn=="RajdhaniExpress":
             print("\n24 seats available")
             pr=input("Do you want to know details about the train price(Y/N):")
             if pr.lower()=="y":
                 print("\nAC1:Rs 3000 per\nAC2:Rs 2500 per\nAC3:Rs 1500 per")
                 print("S1:Rs 1000 per\nSeating:Not Available")
          elif trn=="ShatabdiExpress":
             print("16 seats available")
             pr=input("Do you want to know details about the train price(Y/N):")
             if pr.lower()=="y":
                 print("\nExecutive Chair Car:Rs 2000 per")
                 print("Chair Car:Rs 1000 per")
          p="Select * from "+trn
          cur.execute(p)
          x=cur.fetchall()
          tab=PrettyTable(['seatno','class','name','age','Gen','Foodch','destination','boardin'])
          for i in x:
           tab.add_row(list(i))
          print(tab)
         elif ch==2:
          p="Select * from "+trn
          cur.execute(p)
          x=cur.fetchall()
          for i in x:
              j=i
          if x==[]:
            stno=1
          else:
            stno=j[0]+1
          ph=input("\nEnter phone number:")
          cls=input("Enter the class you want to travel:")
          name=input("Enter the name of the passenger:")
          age=int(input("Enter the age of the passenger:"))
          gen=input("Enter gender of the passenger(M/F):")
          fc=input("Enter the foodchoice(Veg/NonVeg):")
          dest=input("Enter the destination:")
          brd=input("Enter the boarding station:")
          ins="Insert into "+trn+" values ({},'{}','{}',{},'{}','{}','{}','{}')".format(stno,cls,name,age,gen,fc,dest,brd)
          cur.execute(ins)
          print("\nBooking done ,ticket sent to phone number:-",ph)
         elif ch==3:
           stn=int(input("Enter your seat number for ticket cancellation:"))
           for j in x:
               if j[0]==stn:
                l="Delete from "+trn+" where Seatno={}".format(stn)
                cur.execute(l)
                print("\nTicket cancellation done")
                break
           else:
                print("No such ticket no. found for cancellation!")
                stn=int(input("Enter again your seat number for ticket cancellation:"))
                l="Delete from "+trn+" where Seatno={}".format(stn)
                cur.execute(l)
                print("\nTicket cancellation done")
         elif ch==4:
           con1.commit()
           print("\nlogged out successfully")
           break
        cht=input("\nDo you want to search detail for any other train(Y/N):")
        if cht.lower()=='n':
         print("\nYou are signed out of the website,Thank you visit again")
         break
    else:
        print("Oops and error has occured")
        con1.commit()
 else:
      print("Some error has occured!!!!,connection not successful")
def Bottom():
   print("--------------------------------------------------------------------")
   print("This was my project!")
   print("Special thanks to our teacher Namita Sahu Madam")
   print("By-Somnath Bhattacharya of XII-A")
Connect()
Captcha()
Mainbody()
Bottom()
  
