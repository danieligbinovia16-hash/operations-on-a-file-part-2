#create a new file
new_file = open('New_File.txt', 'r')
new_file.close()

 # check if a file exists
import os 
print("Checking if my_file exists or not...")
if os.path.exists("my_file.txt"):
 os.remove("my_file.txt")
else:
  print("The file does not exists")

 #create a new if it dosen't
my_file.write("Hi! I am penguin")
my_file.close()

 #delete file named codingal
os.remove('codinal.txt')

 #delete the folder
os.rmdir('Folder')
