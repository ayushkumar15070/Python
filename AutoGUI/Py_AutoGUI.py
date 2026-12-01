import pyautogui

# while True:
#     t = pyautogui.position()
#     print(t)


# # size = pyautogui.size()
# # # print(size)

pyautogui.moveTo(999, 1200, duration=0.6)
pyautogui.moveTo(990, 1050, duration=0)


pyautogui.click(1321, 1049, clicks=1, button="left")
pyautogui.click(959, 22, clicks=1, button="left")
pyautogui.write("Whatsapp", interval=0.1)
pyautogui.press("enter")

pyautogui.moveTo(1555, 160, duration=2)
pyautogui.click(1555, 160, clicks=1, button="left")
pyautogui.moveTo(478, 217, duration=5)
pyautogui.click(478, 217, clicks=1, button="left")
pyautogui.write("Unnat Sharma", interval=0.1)

pyautogui.moveTo(350, 402, duration=1)
pyautogui.click(350, 401, clicks=1, button="left")
