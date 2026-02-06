#list[] ttuple() dict{} set() 
d = { "name": "Kat", 1: "Python", (1, 2): [1,2,4] }
print(d)
print (d["name"])
print (d.get (1))
d.update(key= 5) # to append
print (d)
#dictionary is key vlue pair DS which store a key and its value of any type

del d['key'] #to delete
print(d)

del d #whole dic will be deleted

f = { "name": "Kat", 1: "Python", (1, 2): [1,2,4] }
f.pop("name")
print(f)

f.popitem() # to del last ele
print(f)

f.clear() #whole key will del but f dic will remain 
print(f)



## prac

dic = {'c': 3, 'type': 'alpha', 'lang': 'eng'}
#print(dic)
print(list(dic.items())[1][0])
print(list(dic.items())[1])


