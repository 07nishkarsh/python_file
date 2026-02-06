l = [1,2,5,4,3]
i =0
n =4
max = 0
while i < n:
    if l[i] > max:
        max = l[i]
    i += 1
print("largest element is:", max)