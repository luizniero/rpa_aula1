from pywinauto import Desktop
import time

desktop = Desktop(backend="uia")

explorer_window = None

# 1️⃣ Encontrar a pasta aberta que contém "talk" no título
for window in desktop.windows(class_name="CabinetWClass"):
    title = window.window_text().lower()
    if "talk" in title:
        explorer_window = window
        explorer_window.restore()
        explorer_window.set_focus()
        print(f"Pasta encontrada: {window.window_text()}")
        break

if not explorer_window:
    raise Exception("Nenhuma pasta contendo 'talk' foi encontrada.")

time.sleep(1)