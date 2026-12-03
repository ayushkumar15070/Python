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

pyautogui.moveTo(1554, 153, duration=2)
pyautogui.click(1554, 153, clicks=1, button="left")

time.sleep(7)
i = 0


while i < 4:
    pyautogui.press('tab')    
    i = i + 1                

pyautogui.write("Ayush Kumar Pandey")
pyautogui.press('enter')

# i = 0

# while i < 11:
#     pyautogui.write("Bhai apne class ki attendance wali jo list aati hai usko bhejo")
#     pyautogui.press('enter')
#     i = i + 1

pyautogui.write("Chup hoja bsdk")
pyautogui.press('enter')

