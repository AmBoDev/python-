name='aman'
age=21
print("name:{},age:{}".format(name,age))
nums=[1,2,3,5,6,7]
from functools import reduce
print(list(map(lambda x:x*2,nums)))
print(reduce(lambda x,y:x+y,nums))
print(list(filter(lambda x:x%2==0,nums)))