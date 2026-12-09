# file handling 
# keyboard <stdin> ----- input()------python----print()--> monitor 
                                         # read /write 
                                          # storage file 
 # 1.read data from the file to python 
# 2.read data from <STDIN> from python code we can create a new file and write data to a file 
# 3.read data from <file1>  ->python ->create/write data to file2  


# 1.read data from the file to python 
# open(inputfile,mode)
# file_object.raed() -> str <or> file_object.readline() -> list 
 # file_object.close() to close the file after operations 
# Read employee CSV file

import os

path = r"C:\ Users\Admin\Downloads\ New folder\ python_genai\DAY3\emp(1).csv"

print(os.path.exists(path))

with open(path, "r") as fobj:
    data = fobj.read()
    print(data)