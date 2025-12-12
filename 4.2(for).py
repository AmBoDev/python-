words=['cat','window','aman']
#for w in words:
  #print(w,len(w))
# range function in thepython
# if we want to iterate over the range of nummber we can us the range function 
#for i in range (5):
# print(i)
for i in range(5,10):
  print(i)
# so if we write the range it doesn't include that number 
# in the output
for i in range (5,10,3):
  print(i)  
# the 3 here increase the value if i by 3
# enumerate function in the python 
mark=[2,56,32,98,12,45,78,65,34]
# we have to write the index before the mark if we wnat to index of the the element in the list it is a in built thing 
for index,mar in enumerate(mark) :
  print(mar)
  if( index==3):
    print("aman")
# enumerate function is the in-built function in the python that allows you to loop 
# over a sequence (suck as list,tuple,string)and get the index and value of each element in the index 
 
  