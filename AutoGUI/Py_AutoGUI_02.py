import pyautogui
import time

pyautogui.press('win')
pyautogui.write("Google Chrome")
pyautogui.press('enter')
time.sleep(2)
pyautogui.write("Whatsapp.com")
pyautogui.press('enter')    

# while True:
#     t = pyautogui.position()
#     print(t)

# 1554, 153

pyautogui.moveTo(1554, 153, duration=2)
pyautogui.click(1554, 153, clicks=1, button="left")

time.sleep(7)
i = 0


while i < 4:
    pyautogui.press('tab')    
    i = i + 1                

pyautogui.write("Pandit Ji")
pyautogui.press('enter')

i = 0

while i < 100:
    pyautogui.write("You are here!!!")
    pyautogui.press('enter')
    i = i + 1

# pyautogui.write("Hello Anurag this is the modified version of the Python Automation, Thank You")
# pyautogui.press('enter')