import pyautogui
screenWidth, screenHeight = pyautogui.size()
import time
# print(f"Screen width: {screenWidth}, Screen height: {screenHeight}")
# pyautogui.moveTo(screenWidth / 2, screenHeight / 2)
# pyautogui.click()
# pyautogui.mouseDown()

# distance = 200
# time.sleep(3)  # 2 second delay to switch to drawing program
# pyautogui.mouseDown()
# pyautogui.moveRel(distance, 0, duration=0.5)   # Move right
# pyautogui.moveRel(0, distance, duration=0.5)
# pyautogui.moveRel(-distance, 0, duration=0.5)  # Move left
# pyautogui.moveRel(0, -distance, duration=0.5)
# pyautogui.mouseUp()
# pyautogui.write('Done!', interval=0.1)
# pyautogui.press('enter')
# pyautogui.hotkey('ctrl', 'c')
# pyautogui.screenshot('screenshot.png')




# distance = 200
# pyautogui.mouseDown()
# pyautogui.moveRel(distance, 0, duration=0.5)   # Move right
# pyautogui.moveRel(0, distance, duration=0.5)
# pyautogui.moveRel(-distance, 0, duration=0.5)  # Move left
# pyautogui.moveRel(0, -distance, duration=0.5)
# pyautogui.mouseUp()



# pyautogui.hotkey('win', 'r')
# pyautogui.write('mspaint')
# pyautogui.press('enter')
# distance = 200
# time.sleep(3)
# pyautogui.mouseDown()
# pyautogui.dragRel(distance, 0, duration=0.5)   # Move right
# pyautogui.dragRel(0, distance, duration=0.5)
# pyautogui.dragRel(-distance, 0, duration=0.5)  # Move left
# pyautogui.dragRel(0, -distance, duration=0.5)
# pyautogui.mouseUp()








# a = input("a")
# pyautogui.hotkey('win', 'r')
# pyautogui.write('msedge')
# pyautogui.press('enter')
# time.sleep(4)
# pyautogui.write(f'weather in {a}', interval=0.2)
# pyautogui.press('enter')
# time.sleep(4)
# pyautogui.screenshot('pogoda.png')

while True:
    print("Зробiть вибiр операцiї: 1 - Вiдкрити youtube, 2 - Вiдкрити погоду, 3 - Вiдкрити пошту")
    choice = input("Ваш вибiр: ")
    if choice == '1':
        pyautogui.hotkey('win', 'r')
        pyautogui.write('msedge')
        pyautogui.press('enter')
        time.sleep(1)
        pyautogui.write('youtube.com', interval=0.001)
        pyautogui.press('enter')
    elif choice == '2':
        city = input("Введiть назву мiста: ")
        pyautogui.hotkey('win', 'r')
        pyautogui.write('msedge')
        pyautogui.press('enter')
        time.sleep(4)
        pyautogui.write(f'weather in {city}', interval=0.2)
        pyautogui.press('enter')
        time.sleep(4)
    elif choice == '3':
        pyautogui.hotkey('win', 'r')
        pyautogui.write('msedge')
        pyautogui.press('enter')
        time.sleep(1)
        pyautogui.write("gmail.com", interval=0.001)
        pyautogui.press('enter')
        time.sleep(1)
    else:
        print("Невiрний вибiр. Спробуйте ще раз.")