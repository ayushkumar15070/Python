import os
import subprocess

print("""
What operation you want to perform:
1. Create and Write file (Python file)
2. Delete file
3. Create and Write file (HTML file)
""")

options = int(input("Enter your option: "))

name = input("Enter your file name: ")


if options == 1:
    if os.path.exists(f"{name}.py"):
        print("The file already exist")
    else:
        with open(f"{name}.py", "x") as f:
            pass

        wanttowritesomethingonthatfile = input("Do you want to write some program in that file (Yes or No): ")

        if wanttowritesomethingonthatfile.lower() == "yes":
            while True:
                value = input("").strip()
                if value == "exit":
                    break
                else:
                    with open(f"{name}.py", "a") as f:
                        f.write(f"{value}\n")
        else:
            print("Than you for working with us")

    wanttoseethecontentofthatfile = input("Want to see the content of that file (Yes or No): ")

    if wanttoseethecontentofthatfile.lower() == "yes":
        with open(f"{name}.py") as f:
            print(f.read())
    else:
        print("Thank you for working with us")

    wanttorunthatfile = input("Do you want to run that file as well (Yes or No): ")

    if wanttorunthatfile.lower() == "yes":
        print("This is the output of the file which you have created")
        subprocess.run(f"python {name}.py", shell = True)
    else:
        print("Thanks for working with us")
elif options == 2:
    print("""
        1. Python
        2. HTML
        3. CSS
    """)
                                                                            
    whatfiletoremove = int(input("What file type you want to remove: "))
    match whatfiletoremove: 
        case 1:
            typeoffile = "py"
        case 2: 
            typeoffile = "html"
        case 3: 
            typeoffile = "css"
        case _:
            print("Something is wrong")

    if os.path.exists(f"{name}.{typeoffile}"):
        os.remove(f"{name}.{typeoffile}")
    else:
        print("The file is already deleted or not yet created")

elif options == 3:
    if os.path.exists(f"{name}.html"):
        print("The file already exist: ")
    else:
        content = f"""
<!DOCTYPE html>
<html>
<head>
<title>{name}</title>
</head> 
<body>
<h1>hello world</h1>
</body>
</html>
"""
        with open(f"{name}.html", "x") as f:
            f.write(content)
        
        wanttowritesomethingonthatfile = input("Do you want to write some program in that file (Yes or No): ")

        if wanttowritesomethingonthatfile.lower() == "yes":
            while True:
                value = input("").strip()
                if value == "exit":
                    break
                else:
                    with open(f"{name}.html", "a") as f:
                        f.write(f"{value}\n")
        else:
            print("Than you for working with us")

    wanttoseethecontentofthatfile = input("Want to see the content of that file (Yes or No): ")

    if wanttoseethecontentofthatfile.lower() == "yes":
        with open(f"{name}.html") as f:
            print(f.read())
    else:
        print("Thank you for working with us")

    wanttorunthatfile = input("Do you want to run that file as well (Yes or No): ")

    if wanttorunthatfile.lower() == "yes":
        print("This is the output of the file which you have created")
        subprocess.run(f".\{name}.html", shell = True)
    else:
        print("Thanks for working with us")

    wanttocreateacssfile = input("Do you want to create a css file for this one as well (Yes or No): ")

    if wanttocreateacssfile.lower() == "yes":
        if os.path.exists(f"{name}.css"):
            print("File already exists")
        else:
            with open(f"{name}.css", "x") as f:
                pass

            wanttowritesomethinginthatcssfile = input("Do you want to write something in that css file as well (Yes or No): ")

            if wanttowritesomethinginthatcssfile.lower() == "yes":
                while True:
                    value = input("").strip()
                    if value == "exit":
                        break
                    else:
                        with open(f"{name}.css", "a") as f:
                            f.write(f"{value}\n")
            else:
                print("Thanks for working with us")

            wanttoseethecontentofthatcssfile = input("Do you want to see the content of that file as well (Yes or No): ")
            
            if wanttoseethecontentofthatcssfile.lower() == "yes":
                with open(f"{name}.html") as f:
                    print(f.read())
            else:
                print("Thanks for working with us")
        
else:
    print("Something is wrong")


