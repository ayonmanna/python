from queue import Queue
q=Queue()
n=int(input("entr ur ele nos :"))
def case1():
    if not q.full():
       return (q.put(int(input("entr ur ele :"))))
    else:
        print("qeue full...")
def case2():
    if not q.empty():
       return (f"element get:{q.get()}")
    else:
        print("qeue is empty...")
def case3():
    return q.empty()
def case4():
    return q.full()

def case5():
    return "default..."
def case6():
    for i in q:
        return(i)
def diplay(q):
    t=[]
    while not q.empty():
        ele=q.get()
        print(ele,end=" ")
        t.append(ele)
    for i in t:
        q.put(i)    

switch={
    1:case1,
    2:case2,
    3:case3,
    4:case4,
    5:case5,
    6:diplay
}
def switch_case(ch):
    return switch.get(ch,case5)()



while True:
    ch=int(input("1 for insert,2 for get,3 for is empty,4 for is full,6 for display,7 for stop..."))
    if ch!=7 and ch!=6:
      re=switch_case(ch)
      print(re)
    if ch==6:
        diplay(q)
    if ch==7:
        break    


