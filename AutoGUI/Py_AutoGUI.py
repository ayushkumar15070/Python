import pyautogui

# while True:
#     t = pyautogui.position()
#     print(t)


# # size = pyautogui.size()
# # # print(size)

# pyautogui.moveTo(999, 1200, duration=0.6)
# pyautogui.moveTo(990, 1050, duration=0)


pyautogui.click(1321, 1049, clicks=1, button="left")
pyautogui.click(959, 22, clicks=1, button="left")
pyautogui.write("Whatsapp", interval=0.1)
pyautogui.press("enter")

