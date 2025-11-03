import os 

f1 = open('file handling terms.txt', 'r')
f1.seek(0)
p1 = f1.readlines()
f1.close()

print(p1[:5])

print("This is the new line that is added")
