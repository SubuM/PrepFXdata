import pyautogui
import time
import os


T_CODES = ["MM03", "VA03", "SE11"]
BASE_PATH = os.path.dirname(os.path.abspath(__file__))
SCREENSHOT_DIR = os.path.join(BASE_PATH, "SAP_Screenshots")


def clean_mac_buffer():
    """Forcefully releases all keys to prevent Mac Gestures/App Store bugs."""
    for key in ['command', 'option', 'ctrl', 'shift']:
        pyautogui.keyUp(key)
    pyautogui.press('esc') # Closes any accidental Spotlight/Widget pops
    time.sleep(0.5)


def run_sap_automation():
    if not os.path.exists(SCREENSHOT_DIR):
        os.makedirs(SCREENSHOT_DIR)

    print(">>> Switch to SAP now. Starting in 5 seconds...")
    time.sleep(5) 

    for code in T_CODES:
        print(f"--- Executing: {code} ---")
        
        # 1. THE "GHOST KEY" KILLER
        # Explicitly release everything to stop the 'Command + A' behavior
        for key in ['command', 'ctrl', 'option', 'shift']:
            pyautogui.keyUp(key)
        pyautogui.press('esc') 
        time.sleep(1)
        
        # 2. FAST FOCUS (Simultaneous)
        pyautogui.keyDown('ctrl')
        pyautogui.press('/')
        pyautogui.keyUp('ctrl')
        time.sleep(0.5)

        # 3. RESET MAC STATE
        clean_mac_buffer()
        
        # 4. TYPE THE CODE CHARACTER BY CHARACTER
        print(f"Typing: {code}")
        for char in code:
            pyautogui.write(char)
            time.sleep(0.5) # Very slow to let Mac "forget" any modifier keys
        
        pyautogui.press('enter')
        
        # 5. WAIT & SCREENSHOT
        print(f"Waiting for {code} to load...")
        time.sleep(6) 
        
        path = os.path.join(SCREENSHOT_DIR, f"result_{code}.png")
        pyautogui.screenshot(path)
        print(f"Saved: {path}")

    pyautogui.press('esc') 

if __name__ == "__main__":
    run_sap_automation()