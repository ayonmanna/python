'''info={'name':'ayon','age':'22','id':33}
print(info['name'])
print(info.keys())
for k in info.keys():
    print(info[k])'''
ep1={1:49,2:80,3:58,3:98}
ep2={4:25,5:87}
ep1.update(ep2)
print(ep1)
# if i remove any key as well corresponding values
ep1.pop(1)
print(ep1)
# if we use delete the dictionary the syntax of del dectionary_name
