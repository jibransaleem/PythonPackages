from pathlib  import Path

p1 = Path(".") # curretn directory
p2 = Path("/Files/example.txt") # specific path
p3= Path("/home/Files/fl/example.txt") # abs path
p4 =Path("C:/Users/Jibran/Documents/file.txt") # for cross platform
# Path objects are not strings, but you can convert with str(p).


#JOining paths
base = Path("FILES") #base  folder
file_path  = base / "data.txt" # inside base folder

# Path components
my_file_path = Path("/home/Files/fl/example.txt")
my_file_path.name # file name
my_file_path.absolute()  # prints absolute path of file
my_file_path.stem # only  file name with extension ,example: data , not data.csv
my_file_path.suffix # prints extension of  file

# checking existence of a file
given_path =  Path("data.csv")
given_path.exists()
given_path.is_file() # check if given path is of a file
given_path.is_dir() # check if it is a pth of dir

# creation and deletion

make_dir_on_this_path = Path("./fl/data")
make_dir_on_this_path.mkdir(exist_ok=True)
# make_dir_on_this_path.rmdir() # remove directory

# resolving paths
p = Path("./fl/../file.txt")
p.resolve() # removes .. from path

# preventing a file from tarversal attacks
BaseDir = Path("./fl").resolve()
file_path = (BaseDir/ "user.txt").resolve()

if not str(file_path).startswith(str(BaseDir)):
    print("not valid")
else:
    print("valid")
p = Path("./fl/f1.py")
print(p.stat().st_size) # butes
