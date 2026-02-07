from pywinauto import Desktop

title_contains = "Portal do cliente"  # parte do título

for w in Desktop(backend="uia").windows():
    if title_contains.lower() in w.window_text().lower():
        w.restore()
        w.set_focus()
        break
