p1,p2=input("what r ur parameters :").split()
print("give value according to ur input..:")
v1,v2=map(float,input(f"now put the value of {p1} and {p2} ...").split())
print("now u enter what u want...")
v3=float(input("entr ur value.."))
if ((p1=="day" and p2=="man") or (p1=="man" and p2=="day")):
      re=(v1*v2)/v3
else:
      re=(v2/v1)*v3
print(re)      
