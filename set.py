#set is an unordered collection of different datatype which is
#mutable , unindexed and dont allow duplicate values


#list[] ttuple() dict{} set() 



s = {1, 2, 9, 4, 'nishkarsh', 5.6, True}
print(s)
print(type(s))
print("\n")

t = (1,3,6,7) #tuple
print(set(t))
print("\n")

#to add value in set
s.add('car') #only one value can be added at a time but update() can
print(s)
print("\n")

s.update([4,5,6,'bike']) #multiple values can be added using update()
print("by update:", s)
print("\n")



# to convert dic into set
d = {'a':1, 'b':2, 'c':3}
print( "converting dict to set:", set(d))  
print("\n") 

#to remove value from set
s.remove(2) #if value not found it will give error
print("after remove: ", s)
print("\n")


x = s.pop()
print("after pop ", x)
print("\n")

#frosen set is similar to the set with one key difference which is immutable



