
def fun():
	try:
		f=open("d:\FileDemo1.java","r")
	except FileNotFoundError:
		print("File not Found")
	finally:
		print("I will always execute")
	print("Done")
fun()


def tup():
    try:
        f=open("D:\python\Python_Day_1\Python_Day_1\How to Install Python on Windows.doc","r")
    except FileNotFoundError:
        print("file not found")
    finally:
        print("i will always get executed")
    print("done")
tup()
