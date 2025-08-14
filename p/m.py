def mm(tpl):
    print(f'direct print :\n{tpl}')
    for i in tpl:
        idx=tpl.index(i)
        print(f'tpl[{idx}]={i}')
    for i in tpl:
        print(f'\nTuple[{tpl.index(i)}]={i}',end='')
    print()


def Inputlist(n):
    print(f"enter{n}")
    for i in range(n):
        x=input("enter here")
        mk=list(x)
        mk.clear()
        mk=tuple
#Inputlist(5)

def num(lst,n):
    for i in range(n):
        x=input("enter")
        lst.append(x)
    #print(x)
    print(lst)
#num(["p"],4)
def maam():
    for i in range(5):
        for a in range(10):
            print(" *",end=" ")
        print()

def pp():
    m=("h",8,"u",5)
    print(m)
    o=list(m)
    o.clear()
    m=tuple(o)
    print(m)

def add(lst,n):
    for i in range(n):
        x=input("enter")
        lst.append(x)
    print(lst)
#add(["d",4],4)
def ss():
    s=("maaaarm")
    s2="thvcc"
    ls=list(s)
    ls.insert(0,"k")
    s=tuple(ls)
    print(s) 




m={"m","p",5,6,4,9,10,7}
b={"m","p",4,5,6,0,11,7}











t=[2,10,9,4,8]
t.copy()




n=(9,0,7,8,5)
h=n+(1,2,3,4)
print(n.count(9  ))


 

                



        

