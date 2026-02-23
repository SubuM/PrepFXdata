import pyautogui
import time
import os

# --- 1. SET YOUR COORDINATES ---
# Use the helper script from before to get these
SAP_INPUT_X = 114  
SAP_INPUT_Y = 53  
# A spot on the SAP Title Bar to "Wake up" the window
SAP_TITLE_BAR_Y = 40 

# --- 2. SET THE FOLDER PATH ---
T_CODES = ["MM03", "VA03", "SE11"]
BASE_PATH = os.path.dirname(os.path.abspath(__file__))
# Using an absolute path ensures the files don't "disappear"
SCREENSHOT_DIR = os.path.join(BASE_PATH, "SAP_Screenshots")


if not os.path.exists(SCREENSHOT_DIR):
    os.makedirs(SCREENSHOT_DIR)
    print(f"Created folder: {SCREENSHOT_DIR}")

def run_sap_automation():
    print(f">>> Screenshots will be saved to: {SCREENSHOT_DIR}")
    print(">>> Switch to SAP and MAXIMIZE now. Starting in 5s...")
    time.sleep(5)

    for code in T_CODES:
        print(f"\n--- Processing: {code} ---")
        
        try:
            # STEP A: FORCE FOCUS
            # Click the top of the window first to make sure SAP is 'active'
            pyautogui.click(SAP_INPUT_X, SAP_TITLE_BAR_Y)
            time.sleep(0.5)
            
            # STEP B: CLICK INPUT FIELD
            pyautogui.click(SAP_INPUT_X, SAP_INPUT_Y)
            time.sleep(0.5)
            
            # STEP C: CLEAR AND TYPE
            pyautogui.hotkey('command', 'a')
            pyautogui.press('backspace')
            time.sleep(0.2)
            pyautogui.write(f"/n{code}")
            pyautogui.press('enter')
            
            # STEP D: WAIT FOR LOAD
            print(f"Waiting for {code} to load...")
            time.sleep(5) # Increased wait time for SAP response
            
            # STEP E: SAVE SCREENSHOT
            file_name = f"Result_{code}.png"
            full_save_path = os.path.join(SCREENSHOT_DIR, file_name)
            
            # Use the 'region' parameter if you only want the SAP window
            # Or just pyautogui.screenshot(full_save_path) for the whole screen
            pic = pyautogui.screenshot()
            pic.save(full_save_path)
            
            if os.path.exists(full_save_path):
                print(f"VERIFIED: File exists at {full_save_path}")
            else:
                print("ERROR: File failed to save.")

            # STEP F: RESET
            pyautogui.press('f3')
            time.sleep(1)

        except Exception as e:
            print(f"Error during {code}: {e}")

if __name__ == "__main__":
    run_sap_automation()