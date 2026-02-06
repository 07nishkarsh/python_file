#list[] ttuple() dict{} set() 


import dictionary


t = (True, 'c', 'car', 4, 4.78) # this is tuple which can be edit later
print (t)
print (t[3])


liste = [1,4,5,7,'c']
print(tuple(liste)) #converting this list into tuple

name = 'nishkarsh'
n = tuple(name)
print (n)


t1 = (5,7,'t') 
t2 = (t1+t)  #to put value of tuplee in another and dublicate are allowed!!!
print (t2)


a, b, *c = t
print("a = ", a)
print("b = ", b) #use of * is to store all other ele of tuple wich is not store in other
print("c = ", *c)



# to reverse tuple
ty = (1,'t',3,'c',5)
print(ty[::-1])
tr = tuple(reversed(ty))
print(tr)

lst = list(ty) #converted tuple into list
print("in list", lst)
lst.remove(3)
print(lst)


# to append
lst.append(6)
print(lst)



#to append at index 2 without removing
lst.insert(2, 8)
print(lst)

#count() is used to count how many times a value appears in a sequence.
#index() is used to find the index of the first occurrence of a value in a sequence.

new = (4,5,7,7,2,5,7,6,5,3,2,6,7,3)
print(new.count(7))
print(new.index(7))


#Q1) Write a Python script to convert a list of tuples into a dictionary.
lt = [("a", 1), ("b", 2), ("c", 3)]
d = dict(lt)
print(d)

file = {"name": "nishkarsh", "age": 19, "city": "delhi"}



