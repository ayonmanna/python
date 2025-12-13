class Error(Exception):
    print("fuck u")
class transitionerror(Error):
    def __init__(self,prev,val,msg):
        self.prev=prev
        self.val=val 
        self.msg=msg
try:
   raise(transitionerror(2,6,"ry again") )
except transitionerror as err:
    print(err.msg)       