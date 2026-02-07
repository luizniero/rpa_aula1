# Abre um programa qualquer

# pip install pyautogui

import pyautogui
import time


time.sleep(2) # para dar tempo de tirar a mão do mouse rsrs


# Abre o menu iniciar
pyautogui.press("win")
time.sleep(0.5)

# Digita cmd
pyautogui.write("terminal", interval=0.1)
time.sleep(0.5)

# Pressiona enter
pyautogui.press("enter")
time.sleep(3)

# Envia um comando
pyautogui.write("ipconfig", interval=0.1)
pyautogui.press("enter")