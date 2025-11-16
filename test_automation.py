from action_engine import open_app, type_text, scroll, move_mouse, click

print("Testing PC Automation...")

print("1. Opening Notepad...")
open_app("notepad")

print("2. Typing text...")
type_text("Hello Naresh!")

print("3. Scrolling down...")
scroll(-500)

print("4. Moving mouse...")
move_mouse(300, 300)

print("5. Clicking...")
click()

print("Automation test complete.")
