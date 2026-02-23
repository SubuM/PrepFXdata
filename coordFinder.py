import pyautogui
import time

print("Move your mouse to the SAP Input Box... capturing in 5 seconds.")
time.sleep(5)
print(f"Your coordinates are: {pyautogui.position()}")