import os

os.system("cls")
file_path = input("Type file path:")

try:
    with open(file_path, "r") as file:
        content = file.read()
        print(content)
except FileNotFoundError:
    print("That file was not found")