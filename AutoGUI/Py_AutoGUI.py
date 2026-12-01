import pyautogui
import time
# while True:
#     t = pyautogui.position()
#     print(t)

# # size = pyautogui.size()s typed by the
# # # print(size)
print("""
1. Anurag Yadav
2. Ayush Kumar Pandey
3. Unnat Sharma
""")
whomdoyouwanttosendmessage = int(input("Whom do you want to send message choose any option: "))
match whomdoyouwanttosendmessage:
    case 1: 
        # This is for anurag
        pyautogui.moveTo(999, 1200, duration=0.6)
        pyautogui.moveTo(990, 1050, duration=0)


        pyautogui.click(1321, 1049, clicks=1, button="left")
        pyautogui.click(959, 22, clicks=1, button="left")
        pyautogui.write("Whatsapp", interval=0.1)
        pyautogui.press("enter")
        time.sleep(5)
        pyautogui.moveTo(1555, 160, duration=2)
        pyautogui.click(1555, 160, clicks=1, button="left")

        time.sleep(5)
        pyautogui.moveTo(478, 217, duration=5)
        pyautogui.click(478, 217, clicks=1, button="left")
        pyautogui.write("Anurag Yadav", interval=0.1)

        pyautogui.moveTo(350, 402, duration=1)
        pyautogui.click(350, 401, clicks=1, button="left")

        pyautogui.moveTo(1173, 1032, duration=4)
        pyautogui.click(1173, 1032, clicks=1, button="left")
        pyautogui.write("Hello Anurag, this is the computer generated message, so please don't mind", interval=0.1)
        pyautogui.hotkey('shift', 'enter')
        pyautogui.write("Hello, this is the just for fun Thank You", interval=0.1)
        pyautogui.moveTo(1874, 1022, duration=2)
        pyautogui.click(1874, 1022, clicks=1, button="left")

    case 2:
        # This is for pandey

        pyautogui.moveTo(999, 1200, duration=0.6)
        pyautogui.moveTo(990, 1050, duration=0)


        pyautogui.click(1321, 1049, clicks=1, button="left")
        pyautogui.click(959, 22, clicks=1, button="left")
        pyautogui.write("Whatsapp", interval=0.1)
        pyautogui.press("enter")
        time.sleep(5)
        pyautogui.moveTo(1555, 160, duration=2)
        pyautogui.click(1555, 160, clicks=1, button="left")
        time.sleep(5)
        pyautogui.moveTo(478, 217, duration=5)
        pyautogui.click(478, 217, clicks=1, button="left")
        pyautogui.write("Ayush Kumar Pandey", interval=0.1)

        pyautogui.moveTo(350, 402, duration=1)
        pyautogui.click(350, 401, clicks=1, button="left")

        pyautogui.moveTo(1173, 1032, duration=4)
        pyautogui.click(1173, 1032, clicks=1, button="left")
        pyautogui.write("Hello Ayush, this is the computer generated message, so please don't mind", interval=0.1)
        pyautogui.hotkey('shift', 'enter')
        pyautogui.write("Hello, this is the just for fun Thank You", interval=0.1)
        pyautogui.moveTo(1874, 1022, duration=2)
        pyautogui.click(1874, 1022, clicks=1, button="left")

    case 3:     
        # This is for Unnat

        pyautogui.moveTo(999, 1200, duration=0.6)
        pyautogui.moveTo(990, 1050, duration=0)


        pyautogui.click(1321, 1049, clicks=1, button="left")
        pyautogui.click(959, 22, clicks=1, button="left")
        pyautogui.write("Whatsapp", interval=0.1)
        pyautogui.press("enter")
        time.sleep(5)
        pyautogui.moveTo(1555, 160, duration=2)
        pyautogui.click(1555, 160, clicks=1, button="left")
        time.sleep(5)
        pyautogui.moveTo(478, 217, duration=5)
        pyautogui.click(478, 217, clicks=1, button="left")
        pyautogui.write("Unnat Sharma", interval=0.1)

        pyautogui.moveTo(350, 402, duration=1)
        pyautogui.click(350, 401, clicks=1, button="left")

        pyautogui.moveTo(1173, 1032, duration=4)
        pyautogui.click(1173, 1032, clicks=1, button="left")
        pyautogui.write("Hello Unnat, this is the computer generated message, so please don't mind", interval=0.1)
        pyautogui.hotkey('shift', 'enter')
        pyautogui.write("Hello, this is the just for fun Thank You", interval=0.1)
        pyautogui.moveTo(1874, 1022, duration=2)
        pyautogui.click(1874, 1022, clicks=1, button="left")
    case _:
        print("Something is wrong!!!")





