# list function
list=[1,2,4,5,3,6,2]
# append function
list.append(8)
print(list)
list[len(list):]=[9]
print(list)
#remove function 
list.remove(9)# if the value is in the list it will gonna remove the value from thelist.

print(list)
#pop function 
list.pop()
list.pop(0)# pass the index from where you want to remove the item 
print(list)
# clear function which delete all the item from the list 
list.clear()
print(list)
list=[1,2,4,5,3,6,2]
print(list)
print(list.count(2))# return the number of time the element present in the list.
list.sort(reverse=True)# if we write the sort function it will gonna give the sort valu but if we write the reverse=true in the sort function it will gonna give the reverse list .
print(list)
print(list.index(2))# it will gonna return the index of the value in the list 
# and if there are duplicate element it will gonna print the first index value 
list.reverse()# reverse the list( it is basically a reverse function )
print (list)
list.insert(4,10)
print(list)
#using list as a stack 
stack =[3,4,2]
stack.append(5)
print(stack)
print(stack.pop())
#using list as queues
 