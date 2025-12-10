# define functionn 
def fib(n):
  a,b=0,1
  while a<n:
    print(a,end=' ')# the end function is used to append the space
    a,b=b,a+b
  print()
fib(200)   
# functional argument 
# deafult argument 
def avg(a=4,b=9):
  print(a,b)
avg(5)   
#ketword argument 
#we dont have to worry about the order of the argument andwe can pass the arugment using the variable 
avg(a=9,b=21)
# required argument 
# it is a argument which you should have to give 
def avg(a,b,/):
#poistional argument- in this the argument should be passed without using the symbol
# it should be passed by poistional   
  print(a,b)
avg(10,20)  
def fun(*,x,y):
  # now in this we have to pass the argument with using the keyword 

  print(x,y)
fun(x=10,y=20)  
#*args and **kwargs in python 
#the * args stored any number of argument as a tuple
# the *kwargs stored any number of keyword argument as a dictionary
def aman(*number):
  print(number)
aman(1,2,3,4,5,6,8)
def amans(**keargs):
  print(keargs)
amans(a=20,b=30,c=40)  
# lambda funtion 
#funtion name=lambda  arguments:expressionn 
square=lambda x:x*x
print(square(5))