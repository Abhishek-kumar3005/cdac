print("Let's open a file")
try:
    open("d:\\sample1.txt","r")
except FileNotFoundError:
    print("File not found")
print("done")

#mycode

print("lets open a file")
try:
    open("D:\python\Python_Day_1\Python_Day_1\How to Install Python on Windows.doc","r")
except FileNotFoundError:
    print("i will always get executed")
print("done")



