# abre o painel do hostgator comparando ícone.

# pip install --upgrade pillow pyscreeze pyautogui opencv-python
import pyautogui

import time
time.sleep(2)

#box_icon = pyautogui.locateOnScreen("icone_hostgator.png", confidence=0.75)
#if box_icon:
#    x, y = pyautogui.center(box_icon)
#    print(f'posicao: X:{x} Y:{y}')
#    pyautogui.click(x,y)
#else:
#    print("Ícone não encontrado")

pyautogui.click(1102, 1057)
