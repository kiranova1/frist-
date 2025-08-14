
def indexing_scliing():
    #indedx for string
    st="maram AyuoP"
    num=int(input("enetr the number for indexing : "))
    print("the index letter is :", st[num])
#

def indexing2():
    #index for tuple
 num=int(input("enetr the number for index tuple"))
 m="mom","dad","maram",1,"maria",8
 print(m[num])

def concaten():
    #داله تجمع صفين
    mex=("my name","/")
    mex2=('maram',1)
    re=mex+mex2
    print(re)

def mar():
    #داله تحدد موقع عنصر ما 
    o=("naan",6,7,8,"gt")
    rem=o[2]
    re=o.index("naan")
    print("the (naan) its place is :",re)
    print("the value of '2' is :" ,rem)


def repeet():
    #داله تقوم بتكرار صف
    non=["free palastain",20,"act"]
    num=int(input("enter number for repetting : "))
    print(non*num)

def nested_tupl():
    #داله تقوم بادخال صف داخل صف
    studing="math","python","good",99
    diffcult="c++","pheiscal",studing
    print(diffcult)

def lenfuncation():
    #داله تحسب المساحه
    se=["maram" , "mmmm"]
    print(len(se))

def all():
    #داله تقوئ باستخدام جميع الخواص
    me="studen","artist",18
    mm="haker","painter",20
    print(me+mm)
    re=me.count(18)
    print(re)
    print(me+mm[3:2])
    print(mm*3)

def clereing():
    tup=("m",33,44,55,"a",66)
    print("this is the oginal tyuple : " + str(tup))
    print ("now we want to delet it ....")
    shang=list(tup)
    shang.clear()
    tup=tuple(shang)
    print("this is the tuple after delet : ", tup)


def packing():
    m=["m","a","r","a","m"]
    v1,v2,v3,v4,v5=m
    print(v1,v2,v3,v4,v5)
    print(type(m))









