# error and exception 
#syntax error also known as parsing error 
# we used try and expet to handling the error 
try:
  a=1/0
  print(a)
except Exception as e:
  print("inalid input:{}".format(e))  