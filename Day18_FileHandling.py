#File = Notebook
#open = Open notebook
#read = Read notebook
#write = Write notebook
#append = Add more notes
#close = Close notebook

# Write in the file

file = open("sample.txt","w")
file.write("Hello rajesh")
file.close()

# read the file

file = open("sample.txt","r")
context = file.read()
print(context)
file.close()

# append data

file = open("sample.txt","a")
file.write("\nPython learning")
file.close()

#read

file = open("sample.txt","r")
context = file.read()
print(context)
file.close()

