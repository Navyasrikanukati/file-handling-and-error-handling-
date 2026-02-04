# why file handling?
# we use file heandling to:
#store data permanently
#read and process external data 
#save logs,results,user data,configs 
#work with  .txt,.csv,.json ,ect. 
# 
# 
# opening a file 
# use the open() function:
# file= open("text .txt",'r')
# common modes
# mode   meaning        use case 
# "r"    read           deflut,file must exit.
# "w"    write          create file.deleted old cotent
# "a"    append         adds text at the end
# "x"    create         create a new file error if File Exists
# "r+"   read+write     file must exist
# "w+"   write+read     overwrties
# "a+"   append+read    keeps content+reads



# reading  file :

# read entire file 
# f=open("data.txt","r")
# content =f.read()
# print(content)
# f.close() 

# read line by line 
# f=open("data.txt","r")
# line=f.readline()
# print(line)
# f.close()

# read all lines into list
# f=open("data.txt","r")
# lines=f.readlines()
# print(lines)
# f.close()

#writing to file
#writing new content (overwritte everything)
# f=open("demo.txt","w")
# f.write("hello navya")
# f.close()


# append content (without deleting old text)
# f=open("deom.txt","a")
# f.writen("\nnew line aded.")
# f.close()

# closing Files
# always close files to free memory:
# f.close()

# useing with (recommended best practice)
#     this is the pro-level, indstry staple way.
# with open("info.txt","r") as f:
#     data=f.read()
#     print(data)
# why this is better?
# auto closees file
# cleaner Code 
# fewer bugs

# checking if file exists
# import os 
# if os.path.exists("abc.txt"):
#     print("notfound")

# deleting a file
# import os 
# os.remove("abc.txt")

# rename a file
# import os 
# os.rename("old_name.txt","new_name.txt")


# exter: reading file in chunks
# useful for huge files.
# with open("bigfile.txt","r")as f:
#     chunk=f.read(100)
#     print(chunk)
  
# writing lists or multiple line

# data =["line1\n","line2\n,line3\n"]
# with open("mulit.txt","w") as f:
#     f.writeline(data)

# min summary for revision 
# open(filename,mode)->to access File
# .read().readline().readlines()->readinng
# .write().writelines()->writing
# alwats close files or use with
# use 'r'/"w"/"a" modes
# use os modeule for file checks /deletion
#---------------create file---------------------
#file1=open("first.txt","x")
# content=file1.read()
# print(content)
# file1.close()

 # ---------------------filewriten--------------
# file1=open("first.txt","w")
# file1.write("hello class")
# file1.close()

#------------writen and read-------------
# file1=open("first.txt","+w")
# file1.write("hello guys,\nthis is navya")
# file1.close()
#-----------------readline------------
# file1=open("first.txt","r")
# cont=file1.readline #hell guse
# print(cont)#built-in method readline of _io.TextIOWrapper object at 0x000001C71A665BA0>
# file1.close()
#---------------------read--------------
# file1=open("first.txt","r")
# cont=file1.readline()
# print(cont)#"hello guys,\nthis is navya
# file1.close() 
#-----------------read---------------------
# file1=open("first.txt","r")
# cont=file1.read()
# print(cont)
# file1.close()
#----------------------append=-------------------
# file1=open("first.txt","a")
# file1.write("very good evening \n hava a nice day students")
# file1.close()
# #----------------------append read-------------
# file1=open("first.txt",'+a')
# line=file1.write("\nbye bye")
# print(f"{line} iis printed")
# file1.close()
#---------------file create  other way--------
# with open("try.txt","w") as z:
#     z.write("this is a trial file")
# ------------------
# with open("try.txt","r") as a:
#     cont=a.read()
#     print(cont)


 ##############3 checking file
# import os
# if os.path.exists("first.txt"):
#     with open("first.txt","r")as a:
#         cont=a.read()
#         print(cont)
# else:
#     print("file is not there")
#    
# ################    renameing#################
# import os 
# os.rename("first.txt","new_first.txt")

###############remove#############333
# import os
# os.remove("try.txt")


# data=["\n my name is hari","\ni'm a tired","\nthese offline guys wants to go home"]
# aa=open("new_first.txt","a")
# aa.writelines(data)
# aa.close()
#######################################
#########################################3
###############

## 1. File Creation & Writing

# Write a Python program to create a new text file named demo.txt and write "Hello, Python!" inside it.

# Write a program that takes user input and writes it to a file called user_data.txt.

# Write a function write_list_to_file() that takes a list of strings and writes each item on a new line in a file.

# Create a program that writes numbers from 1 to 10 into a file, each on a separate line.

# Write a function append_text() that adds new content at the end of an existing file without deleting the old content.

# 2. Reading from Files

# Write a Python program to read and display the contents of demo.txt.

# Write a function read_first_line(filename) that reads and prints only the first line of a file.

# Write a program to read all lines of a file and print the number of lines.

# Create a function that reads a file line by line and prints each line with its line number.

# Write a function count_words(filename) that counts how many words are in a text file.

# 3. File Modes & Checking

# Write a program to open a file in read mode and check if it exists before reading.

# Write a function file_exists(filename) that returns True if the file exists, else False (hint: use os.path.exists()).

# Create a program that opens a file in both write and read mode ('w+') and prints its current cursor position using tell() and seek().

# 4. Appending & Updating

# Write a function add_student(name) that appends a student’s name to a file named students.txt.

# Write a program that adds a new line "End of file" at the end of an existing file.

# Create a program that reads a file, converts all text to uppercase, and writes it into a new file.

# 5. File Deletion & Renaming

# Write a program to rename a file named old.txt to new.txt using the os module.

# Bonus: Write a program to delete a file named temp.txt only if it exists.