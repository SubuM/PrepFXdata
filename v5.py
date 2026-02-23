import pyautogui
import time
import os
import traceback
from PIL import Image

# --- Configuration ---
T_CODES = ["MM03", "VA03", "SE11"]
BASE_PATH = os.path.dirname(os.path.abspath(__file__))
ANCHOR_IMAGE_PATH = os.path.join(BASE_PATH, 'sap_anchor.png')
SCREENSHOT_DIR = os.path.join(BASE_PATH, "SAP_Screenshots")

if not os.path.exists(SCREENSHOT_DIR):
    os.makedirs(SCREENSHOT_DIR)

def run_sap_automation():
    print(f">>> Target Image: {ANCHOR_IMAGE_PATH}")
    print(">>> Switch to SAP now! Starting in 5 seconds...")
    time.sleep(5)

    for code in T_CODES:
        print(f"\n--- Processing: {code} ---")
        try:
            # RETINA FIX: We try to locate the image. 
            # If it fails, Mac users often need to account for the 2x scale.
            location = pyautogui.locateOnScreen(ANCHOR_IMAGE_PATH, confidence=0.7, grayscale=True)
            
            if location is None:
                print(f"FAILED: Confidence was too low. Check if SAP is obscured.")
                # Optional: Uncomment the next line to save what Python 'sees' for debugging
                # pyautogui.screenshot('what_python_sees.png')
                continue

            print(f"FOUND: Anchor at {location}")
            
            # Click the command field
            target = pyautogui.center(location)
            pyautogui.click(target)
            time.sleep(0.2)
            
            # Use 'command' for Mac instead of 'ctrl'
            pyautogui.hotkey('command', 'a')
            pyautogui.press('backspace')
            
            # Typing the /n command + enter
            pyautogui.write(f"/n{code}")
            pyautogui.press('enter')
            
            # Wait for SAP to load the transaction
            print(f"Waiting for {code} to load...")
            time.sleep(4) 
            
            # Capture the screen
            save_path = os.path.join(SCREENSHOT_DIR, f"Result_{code}.png")
            pyautogui.screenshot(save_path)
            print(f"SUCCESS: Saved {save_path}")

            # Hit Back (F3) to keep it clean
            pyautogui.press('f3')
            time.sleep(1)
                
        except Exception:
            traceback.print_exc()

if __name__ == "__main__":
    run_sap_automation()