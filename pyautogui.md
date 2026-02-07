# PyAutoGUI – Principais Métodos

## Visão Geral

**PyAutoGUI** é uma biblioteca Python para automação de interface gráfica (GUI), simulando ações humanas como:
- movimentos do mouse
- cliques
- digitação
- atalhos de teclado
- reconhecimento visual por imagem

É muito utilizada em **RPA assistido**, especialmente em sistemas legados sem API.

**Vantagens**: Fácil de usar, leve e reconhece pixels.

**Desvantagens**:  Não é capaz de lidar com processos, títulos de janelas e também não iterage com o SO

---
## Instalação e uso ##
```python
pip install pyautogui
import pyautogui
``` 


## Controle do Mouse
```python
# Movimento do mouse
pyautogui.moveTo(x, y, duration=0.5)
pyautogui.moveRel(dx, dy, duration=0.5)

# Cliques
pyautogui.click(x, y)
pyautogui.doubleClick()
pyautogui.rightClick()
pyautogui.middleClick()

# Drag
pyautogui.dragTo(x, y, duration=1)
pyautogui.dragRel(dx, dy, duration=1)

# down/up
pyautogui.mouseDown()
pyautogui.mouseUp()

```

## Controles do Teclado
```python
# Digitação de texto
pyautogui.write("texto", interval=0.05)

# Teclas individuais
pyautogui.press("enter")
pyautogui.press("tab")
pyautogui.press("esc")

# Combinações de teclas (atalhos)
pyautogui.hotkey("ctrl", "c")
pyautogui.hotkey("ctrl", "v")
pyautogui.hotkey("alt", "tab")
pyautogui.hotkey("win", "r")

# controle manual das teclas
pyautogui.keyDown("shift")
pyautogui.keyUp("shift")
```

## Obtém Informações da tela
```python
# Posição atual do mouse
pyautogui.position()

#Resolução da tela
pyautogui.size()
```

## Localiza uma imagem na tela
```python
pyautogui.locateOnScreen("imagem.png")
pyautogui.locateCenterOnScreen("imagem.png")
```


## Captura a tela
```python
pyautogui.screenshot()
pyautogui.screenshot("tela.png")
```