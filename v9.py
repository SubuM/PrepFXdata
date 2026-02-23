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


def run_sap_automation():
    print(f"Starting... saving to Desktop/SAP_Screenshots")
    time.sleep(5) 

    for code in T_CODES:
        print(f"--- Executing {code} ---")
        
        # 1. TRIPLE-CLICK to select all text (REPLACES COMMAND+A)
        # This removes the risk of 'Command' getting stuck
        pyautogui.click(SAP_INPUT_X, SAP_INPUT_Y, clicks=3, interval=0.2)
        time.sleep(0.5)
        pyautogui.press('backspace')
        time.sleep(0.5)
        
        # 2. EMERGENCY ESCAPE
        # If Spotlight opened, this closes it; if not, it does nothing in SAP
        pyautogui.press('esc')
        time.sleep(0.5)

        # 3. CLICK AGAIN TO FOCUS
        pyautogui.click(SAP_INPUT_X, SAP_INPUT_Y)
        time.sleep(0.5)
        
        # 4. TYPE TRANSACTION (Even slower)
        full_command = f"/n{code}"
        for char in full_command:
            pyautogui.write(char)
            time.sleep(0.2) # Hard delay between every single character
            
        pyautogui.press('enter')
        
        # 5. WAIT FOR LOADING
        print(f"Waiting for {code} to render...")
        time.sleep(6) 
        
        # 6. SCREENSHOT
        path = os.path.join(SCREENSHOT_DIR, f"result_{code}.png")
        pyautogui.screenshot(path)
        print(f"Screenshot saved: {path}")

        # 7. BACK BUTTON
        pyautogui.press('f3')
        time.sleep(2) 

if __name__ == "__main__":
    run_sap_automation()