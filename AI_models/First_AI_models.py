import os 
import pyautogui
import subprocess 
import time

prompt = input().strip()
prompt.replace(" ", "")

if prompt.lower()  == "create a file of html and write the html code into it":
    with open("first.html", 'a') as f:
        f.write("""
<!DOCTYPE html> 
<html>
<head>
<title>Ayush website</title>
</head>
<body>
<h1>Hello everyone</h1>
</body>
</html>
""")
    subprocess.run(['code', r'C:\Users\ftayu\Downloads\Coding\Master\Python\first.html'])
    time.sleep(5)
    pyautogui.hotkey('shift', 'alt', 'f')
    
else:
    print("Thank you for visiting")


