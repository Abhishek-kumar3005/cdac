# file copy program

with open("iris.txt","r") as f1,open("temp.txt","w") as f2:
    data=f1.read()
    f2.write(data)
print("done with copy")