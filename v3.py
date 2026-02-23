import pyautogui
import time
import os
import sys
import traceback  # This will tell us the EXACT line that failed

# --- Configuration ---
T_CODES = ["MM03", "VA03", "SE11"]
SCREENSHOT_DIR = "./SAP_Screenshots"

# This automatically finds the folder where THIS script is saved
BASE_PATH = os.path.dirname(os.path.abspath(__file__))
ANCHOR_IMAGE = os.path.join(BASE_PATH, 'sap_anchor.png')

# Double-check if the file actually exists right now
if not os.path.isfile(ANCHOR_IMAGE):
    print(f"!!! CRITICAL ERROR: Could not find {ANCHOR_IMAGE}")
    print(f"Files currently in this folder: {os.listdir(BASE_PATH)}")
    sys.exit() # Stop the script here so we don't waste time

def run_sap_automation():
    print(">>> Switch to SAP now! Starting in 5 seconds...")
    time.sleep(5)

    for code in T_CODES:
        print(f"\n--- Attempting Transaction: {code} ---")
        try:
            # 1. Search for the anchor
            # If this line fails, it's usually a library or file path issue
            location = pyautogui.locateOnScreen(ANCHOR_IMAGE, confidence=0.8)
            
            if location is None:
                print(f"FAILED: I searched the whole screen but couldn't find {ANCHOR_IMAGE}")
                print("ACTION: Ensure SAP is visible and not covered by any other window.")
                continue

            print(f"FOUND: Anchor detected at {location}")
            
            # 2. Click and Type
            pyautogui.click(pyautogui.center(location))
            pyautogui.hotkey('ctrl', 'a')
            pyautogui.press('backspace')
            pyautogui.write(f"/n{code}")
            pyautogui.press('enter')
            
            # 3. Wait for load and Screenshot
            time.sleep(3)
            screenshot_name = os.path.join(SCREENSHOT_DIR, f"Result_{code}.png")
            pyautogui.screenshot(screenshot_name)
            print(f"SUCCESS: Screenshot saved for {code}")

            # 4. Back button (F3)
            pyautogui.press('f3')
            time.sleep(1)
                
        except Exception:
            # This prints the full error stack trace
            print(f"CRITICAL ERROR for {code}:")
            traceback.print_exc()


if __name__ == "__main__":
    run_sap_automation()
