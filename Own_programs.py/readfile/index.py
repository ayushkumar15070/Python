import os

with open("Own_programs.py/readfile/index.html", "r") as f:
    print(f.read())


whatdoyouwanttocreate = int(input("""What do you want to create:
        1. Basic HTMl website
        2. Personal portfolio website"""))


value = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Reading with the help of python</title>
</head>
<body>
    <h1>Hello how are you</h1>
</body>
</html>
"""

anothervalue = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Reading with the help of python</title>
</head>
<body>
    <h1>Personal Portfolio website</h1>
    <p>Ayush Kumar Vishwakarma</p>
    <p>Hello everyone i am going to be the number one coder in the world and you will know what i can do with those coding skills</p>
</body>
</html>
"""
if whatdoyouwanttocreate == 1: 
    with open("First.html", "a") as f:
        f.write(value)
elif whatdoyouwanttocreate == 2:
    with open("second.html", "a") as f:
        f.write(anothervalue)
