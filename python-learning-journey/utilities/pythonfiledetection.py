#Python_file_detection
#Exercise no: 01
# import os
# #file_loc="module.py"     #relative path 
# file_loc="C:/Users/hp/OneDrive/Desktop/2248"        #absolute path
# if os.path.exists(file_loc):
#     print(f"the location of '{file_loc}' exists")
#     if os.path.isfile(file_loc):
#         print("thos is file")
#     elif os.path.isdir(file_loc):
#         print("this is directory")
# else:
#     print("location does not exists")
#Exercise no: 02
# data_txt="i am creating the file"
# file_path="output.txt"
# with open(file_path,"a") as file:
#     file.write(data_txt)
# print(f"txt.file {file_path} was created")
#Exercise no: 03
# file_path = "notes.txt"
# # agar file exist nahi karti, to ye create kar dega
# with open(file_path, "w") as f:
#     f.write("Hello! This file is automatically created.")
#Exercise no: 03
file_path="otpt.txt"
with open(file_path,"w") as f:
    f.write("hy my new file")
print(file_path)