def shanglist():
    vl=["math","phesical","Qran"]
    print(vl)
    vl[1]="march"
    print(vl)

def apeendlist():
    vl=["jan","feb","march"]
    vl.append("abril")
    print(vl)

def apendlist():
    vl=["father","mather","sister",12]
    print(vl)
    vl.insert(0,"brother")
    print(vl)

def deletlist():
    vl=["korean","japanese","Arbic"]
    print(vl)
    del vl[0]
    print(vl)

def pooedlist():
    vl=["eren","rainer","mekasa"]
    popped=vl.pop()
    print(vl)
    print(popped)

def coslist():
    me=["coffee","pizza","ice coffee"]
    frind=me[:]
    print("my favorit food are :")
    print(me)
    print("my frinds food are :")
    print(frind)

def cars():
    car=["su","lx","tu","bmw"]
    car.sort(reverse=True)
    print(car)

def numbers():
    num=list(range(1,9))
    print(num)

def minnumber():
    vl=[1,2,3,4,5,6,7,8]
    print(min(vl))

def maxnumber():
    vl=[55,77,99,34,90,23]
    print(max(vl))
    print(sum(vl))

def ss():
    for i in range(5):
        for i in range(5+1):
            print("#",end="")


    



