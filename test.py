fileObj=open("test.txt",'w')
fileObj.write("This is my first file.\n")
fileObj.write("This is the file.\n\n")
fileObj.write("It contains three lines.\n")

fileObj.close()
fileObj=open("test.txt",'w')
myLIST=("This is my second type of file.\n","\nThis is the file.\n\n","It contains three lines\n")
fileObj.writelines(myLIST)
fileObj.close()

fileObj=open("test.txt",'r')
a=fileObj.read()
b=fileObj.read()
c=fileObj.read()
# print(a,b,c)
fileObj.close()

fileObj=open("test.txt",'r')
a=fileObj.readlines()
# for line in a:
print(a)
fileObj.close()