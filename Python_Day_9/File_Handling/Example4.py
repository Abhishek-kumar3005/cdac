
# we can define which specific file to include under archive. 


from zipfile import ZipFile

with ZipFile("temp.zip","w") as newzip:
		newzip.write("iris.txt")
		newzip.write("FileDemo.java")

""" 
newzip=ZipFile("temp.zip","w")
try:
    newzip.write("iris.txt")
    newzip.write("ForPandas.xls")
finally:
    newzip.close() 
"""

print("Done")

