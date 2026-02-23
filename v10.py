import pyautogui
import time
import os

# --- 1. COORDINATES (Verify these are correct for your screen) ---
SAP_INPUT_X = 114  
SAP_INPUT_Y = 53  

T_CODES = ["MM03", "VA03", "SE11"]
BASE_PATH = os.path.dirname(os.path.abspath(__file__))
# --- 2. STORAGE ---
# This creates a folder on your Mac Desktop
SCREENSHOT_DIR = os.path.join(BASE_PATH, "SAP_Screenshots")
if not os.path.exists(SCREENSHOT_DIR):
    os.makedirs(SCREENSHOT_DIR)


def flush_keys():
    """Forcefully releases all modifier keys that trigger Mac gestures."""
    for key in ['command', 'ctrl', 'option', 'shift', 'capslock']:
        pyautogui.keyUp(key)


def run_sap_automation():
    print(">>> Switch to SAP now! Starting in 5 seconds...")
    time.sleep(5) 

    for code in T_CODES:
        # SAFETY: Clear any stuck modifier keys from the Mac OS buffer
        pyautogui.keyUp('command')
        pyautogui.keyUp('ctrl')
        pyautogui.keyUp('option')

        # 1. FAST FOCUS (Simultaneous)
        pyautogui.keyDown('ctrl')
        pyautogui.press('/')
        pyautogui.keyUp('ctrl')
        
        # 2. SELECT & OVERWRITE 
        # Instead of Backspace, just typing '/n' usually overwrites 
        # highlighted text in SAP. If not, we use one quick 'backspace'.
        pyautogui.press('backspace') 
        
        # 3. TYPE TRANSACTION (Slightly faster interval)
        pyautogui.write(f"/n{code}", interval=0.05)
        pyautogui.press('enter')
        
        # 4. WAIT FOR SCREEN (Adjust based on your SAP speed)
        time.sleep(4) 
        
        # 5. SCREENSHOT
        path = os.path.join(SCREENSHOT_DIR, f"result_{code}.png")
        pyautogui.screenshot(path)
        
        # 6. RESET (F3)
        pyautogui.press('f3')
        time.sleep(0.5)

if __name__ == "__main__":
    run_sap_automation()