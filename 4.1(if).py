#if statement in the python
# input give the string so we just write the int before to it to convert the string into the int 
x=int(input("enter the number"))
if x<0:
  x=0
  print("it is negative number")
elif x==0:
  print('zero')
elif x==1:
  print('single')
else:
  print('more')      