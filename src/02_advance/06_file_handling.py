# 🟡 <-------------------> FILE HANDLING <-------------------> 🟡

# 👉 To open a file for "reading" and "writing" we use "open(path, mode)" function
# 👉 Mode includes following things:
#       1. "r"  --> default, open in read mode, raise "FileNotFoundError" if file does not exists
#       2. "w"  --> open in write mode, creates a file if not there, override the existing data
#       3. "a"  --> open in append mode, add data at the end of the file, creates a file if not
#       4. "x"  --> Just creates a new file, if already there than simply give an error
#       4. "r+" --> Read and Write, File must exist, old data won't be deleted
#       4. "w+" --> Read and Write, Old data is delete first
#       4. "a+" --> Read and append, New data added at the end of the file


# 🟡 <-------------------> WORKING WITH FILES AND FOLDERS <-------------------> 🟡
import os
from pathlib import Path

# 🟡 1. Gives the current working directory from where you run the script
print("Current working dir is: ", os.getcwd())

# 🟡 2. Change directory, use to change the current working directory
# 🟡    ONE IMPORTANT THING YOU NEED TO KNOW IF THAT CHANGING DIRECTLY IN A PROGRAM WILL REFLECT
#       ON OUR WHOLE APPLICATION, INSTEAD USE ABSOLUTE PATH USING """PATH"""
os.chdir("../")
print("Current working dir is: ", os.getcwd())

# 🟡 3. List down all the files and folders in the current directory
print("All files and folders are: ", os.listdir(os.getcwd()))

# 🟡 4. Creates a new folder, and throw an error if already exists
try:
    os.mkdir("./python/src/02_advance/hello")
except FileExistsError as err:
    print("❌ Error is: ", err.strerror)

# 🟡 5. Remove a an empty directory, let's use absolute path here instead of changing the directory
os.chdir("./python")
base = Path("src/02_advance")
path = base / "hello"
os.rmdir(path)

# 🟡 6. Let's delete a file using "remove(path)" function
file_path = base / "hello.txt"
try:
    os.remove(file_path)
except FileNotFoundError as err:
    print("❌ Error is: ", err.strerror)

# 🟡 7. Let's create a file with "x" mode
file = open(file_path, "x")
file.close()


# 🟡 <-------------------> OS PATH MODULES <-------------------> 🟡

# 🟡 1. Checking where a file/folder exists or not
print(
    "Current where a particular file/folder exists or not: ", os.path.exists(file_path)
)

# 🟡 2. Checks whether it's file or not
print("Is it file?? ", os.path.isfile(file_path))

# 🟡 3. Checks where it's folder or not
print("Is it folder??", os.path.isdir(file_path))
# print("Is it folder??", os.path.isdir(file_path / "../"))

# 🟡 4. Extract the basename, the file dir name, size of the folder/files and the abspath
print(
    "Getting basename, dirname, splittext, getsize, abspath",
    [
        os.path.basename(file_path),
        os.path.dirname(file_path),
        os.path.getsize(file_path),
        os.path.abspath(file_path),
    ],
)


# 🟡 <-------------------> PATH-LIB MODULE <-------------------> 🟡

# 🟡 Using Path we can easily handle "file/folder" paths and common utility functions as well
p = Path("./src")

# 🟡 1. Utils function for checking where it's "file/folder exists", "is file", "is dir"
print(
    "Is file exists, is it's file, is it's directory: ",
    [p.exists(), p.is_file(), p.is_dir()],
)

# 🟡 2. Getting the file information like "file name", "file extension (.txt, .pdf)", "parent path"
print(
    "File name, file extension and parent path is: ",
    [file_path.name, file_path.stem, file_path.suffix, file_path.parent],
)

# 🟡 Directly changing the directly path
hello_path = p / "02_advance" / "hello.txt"

# Inserting into the file
with open(hello_path, "w") as f:
    f.write(
        "lorem ipsum dolor sit amet consectetur adipiscing elit magna proident est quo quas nobis dolores in quo dolor minim incididunt qui facere aliqua provident ducimus temporibus in facere dolor repellendus nostrud et dolorum minim consequat ipsum facere voluptatum harum qui et pariatur minus id aliqua omnis minus officia do sunt adipiscing dolore laborum tempor officia facere illum non ut et"
    )

if hello_path.exists():
    print("Size of hello file is: ", os.path.getsize(hello_path))
    print("File extension is: ", hello_path.suffix)
