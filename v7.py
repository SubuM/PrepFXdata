import pyautogui
import time
import os

# --- SET THESE COORDINATES FROM THE HELPER ABOVE ---
SAP_INPUT_X = 114  # Change this
SAP_INPUT_Y = 53  # Change this

T_CODES = ["MM03", "VA03", "SE11"]
BASE_PATH = os.path.dirname(os.path.abspath(__file__))
SCREENSHOT_DIR = os.path.join(BASE_PATH, "SAP_Screenshots")

if not os.path.exists(SCREENSHOT_DIR):
    os.makedirs(SCREENSHOT_DIR)

def run_sap_automation():
    print(">>> Switch to SAP and MAXIMIZE the window!")
    print(">>> Starting in 5 seconds...")
    time.sleep(5)

    for code in T_CODES:
        print(f"\n--- Processing: {code} ---")
        
        # 1. Click the specific coordinate
        pyautogui.click(SAP_INPUT_X, SAP_INPUT_Y)
        time.sleep(0.5)
        
        # 2. Clear and Enter Transaction
        # On Mac, Command+A selects all
        pyautogui.hotkey('command', 'a')
        pyautogui.press('backspace')
        
        # The /n ensures we reset the screen every time
        pyautogui.write(f"/n{code}")
        pyautogui.press('enter')
        
        print(f"Waiting for {code} to load...")
        time.sleep(4) 
        
        # 3. Capture Screen
        save_path = os.path.join(SCREENSHOT_DIR, f"Result_{code}.png")
        pyautogui.screenshot(save_path)
        print(f"SUCCESS: Saved {code} screenshot.")

        # 4. Hit Back (F3) to simulate your requirement
        pyautogui.press('f3')
        time.sleep(1)

if __name__ == "__main__":
    run_sap_automation()
    print("\n--- ALL TRANSACTIONS COMPLETE ---")