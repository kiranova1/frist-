def name2():
    #هذا البرنامج يقوم بتجزئه الاسم الذي ادخلته
    name=input("enter your name : ")
    for i in (name):
       print(i)
    print("you have beautiful name ^^")

def shape():
    for  i in range(7):
        for m in range(i+1):
            print("*",end="")
        print()
            

def studentdegree():
    '''برنامج يقوم بحساب درجات الطلاب ويطبع المجموع والمتوسط '''
    deg1=int(input("enter the number of sub1 : "))
    deg2=int(input("enter the number of sub2 : "))
    deg3=int(input("enter the number of sub3 : "))
    deg4=int(input("enter the number of sub4 : "))
    deg5=int(input("enter the number of sub5 : "))
    deg6=int(input("enter the number of sub6 : "))
    deg7=int(input("enter the number of sub7 : "))
    deg8=int(input("enter the number of sub8 : "))
    sum=deg1+deg2+deg3+deg4+deg5+deg6+deg7+deg8
    print("*******************")
    print("the sum is :" ,sum)
    avr=int(sum/8)
    print ("the avrege is : " , avr)
    if avr>=90 and avr<=100:
        print("Excellant") 
    elif avr>=80 and avr<90:
        print("very good*")
    elif avr>=70 and avr<80:
        print("very good")
    elif avr>=60 and avr<70:  
        print("good")
    elif avr>=50 and avr<60:
        print("pass")
    elif avr<50 :
        print("faild")
        print(" the avreg value not ture.... sory we cant give you the avrege")
    else  :
        print("try again")
    print("***************")
     

def yesorno():
    #برنامج يقوم بجمع الاعداد التي تدخلها
    value="m"
    sum=0
    num=0
    while(value=="m"):
        num=int(input("enter the number :"))
        print("if you want complete enter leter : m ,  else enter enay kay : ")
        value=input("    :")
        #value="m"\
        sum+=num
        if(value!="m"):
            print("the sum is :" , sum)
            break
    print("***************")

def password():
    #برنامج يدخل كلمه السر وينظر هل هي صح او لا
 name=input("enter your name ")
 i=0
 while(True):
    m=int(input("enter the password  :   "))
    if(m==5678):
        print("the password is true .....welcome", "*", name ,"*")
        break
    else:
        i=i+1
        if(i==5):
            print("you losde YOUR chance....tray again", name)
            break
 print("***************")

def num():
    #برنامج يقوم بحسا بالاعداد الفرديه من حيث الرقم المدخل
    n=int(input("enter the number :"))
    if n<=0:
        print("the value not true")
    else:
        while(True):
         print(n)
         n+=2
         if n>=10:
            break
    print("***************")

def word():
    m=input("enter the letter : ")
    #داله لمعرفه هل الحرف موجود في الكلمه او لا
    if m in ("m","a","r","a","m"):
        print(m, "is found here")
    else:
        print(m,"no its not found")

def numbers():
    #داله لطباعه من العدد 100 الى 1
    for i in range (100,1,-1):
        print(i , end=",")

def factnumber():
    #داله لحساب مضروب عدد مدخل
    re=1
    i=int(input("enter the number you want to find the factorial :"))
    for i in range(1,i):re*=i
    return re

def lettersize():
    #داله لطباعه الحروف الكبيره والصغيره
    n=input( " enetr the word : ")
    for m in n:
        print(m.upper(), m.lower())
5

def numnum():
    #داله لحساب الاس الذي يتم ادخاله
    n=int(input(" enter the number : "))
    m=int(input("enter the number ass : "))
    m=n**m
    return m

#print(factnumber())
#lettersize()
#print(numnum())
#numbers()
#word()
#shape()
#num()