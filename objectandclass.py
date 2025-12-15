#class is a blueprint for creating objects.
#  it is basically a feature which defien the 
# property for the object.
# class name should be in the capital letter.
class Student:
  name="Karan kumar"
# creating object instance 
s1=Student()
s2=Student()
print(s2.name)
print (s1.name)  
class Car:
  color="blue"
car1=Car()
print(car1.color)  
#constructor
#all class have a function __init__(),which is always executed
#when the class is being initiated.
#creating class 
class Student:
  #self it is mandatory parameter in the python 
  # it is basically like a this keyword which refernce to the current instance of the class.

  #default constructor
  def __init__(self):
    pass
  # class attribute 
  # it is common for all the other class 
  name="bahubali"
  def display(self):
    print("welcome student",self.name)
  def __init__(self,name):
    #paramterized constructor
    print(self)
    self.name=name# obj attribute which is
    # defined for every class.
    print("add new student in the database:{}".format(name))
s1=Student("Aman")
print(s1)
s1.display()
#obj attribute> class attribute



