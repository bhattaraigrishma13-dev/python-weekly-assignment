'''
Program: file_copy.py
Course: FODS
Assignment: 3(Question no 4)
Description: Copies content from one file to another using exception handling.
'''
try:
    input_file = input("Enter input file name:")
    output_file = input("Enter output file name:")
    f = open(output_file, "r")
    f.close()
    print("Error: Output file already exixts!")
except FileNotFoundError:
    try:
        fin = open(input_file, "r")
        fout = open(output_file, "w")
        data = fin.read()
        fout.write(data)
        print("File copied successfully!")
        fin.close()
        fout.close()
    except FileNotFoundError:
        print("Error: Input file does not exist!")

