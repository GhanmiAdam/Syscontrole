import os
import time
import webbrowser

while True:
    print("========SysControle============")

    print("Options:")
    print("1/Open folder explore")
    print("2/cmd browser")
    print("3/Read file")

    
    choice = input("Enter 1 to 3:").strip()

    if choice == "1":
        os.system("explorer .")
    if choice == "2":
        os.system("python cmdbrowser.py")
    if choice == "3":
        os.system("python readfile.py")





