#looping techniques in the python
# let's create a dictionary
aman={'wow':'very good','love':'the brave'}
for key,value in aman.items():
  print(key,value)
# we can iterate the dictionary with the items fucntion and we can access the key and value in the dictionary
# zip function 
list=["aman","singh"]
list2=["first name","last name"]
for a,b in zip(list,list2):
  print("what is your {}:{}".format(b,a))  
#reversed function in the python
reverse=[1,2,3,4,5,7,8]
for i in reversed(reverse):
  print(i)