import pyautogui
import time
import os
import traceback

# --- Configuration ---
T_CODES = ["MM03", "VA03", "SE11"]
BASE_PATH = os.path.dirname(os.path.abspath(__file__))
ANCHOR_IMAGE = os.path.join(BASE_PATH, 'sap_anchor.png')
SCREENSHOT_DIR = os.path.join(BASE_PATH, "SAP_Screenshots")

if not os.path.exists(SCREENSHOT_DIR):
    os.makedirs(SCREENSHOT_DIR)

def run_sap_automation():
    print(f">>> Looking for image: {ANCHOR_IMAGE}")
    print(">>> Switch to SAP now! Starting in 5 seconds...")
    time.sleep(5)

    for code in T_CODES:
        print(f"\n--- Attempting Transaction: {code} ---")
        try:
            # 1. Search for the anchor
            # Lowered confidence to 0.6 and added grayscale=True for Mac Retina compatibility
            location = pyautogui.locateOnScreen(ANCHOR_IMAGE, confidence=0.6, grayscale=True)
            
            if location is None:
                print("FAILED: Image not found on screen.")
                continue

            print(f"FOUND: Detected at {location}")
            
            # 2. Click and Type
            # On Mac, we sometimes need to click twice to "focus" the window
            target = pyautogui.center(location)
            pyautogui.click(target)
            time.sleep(0.5)
            pyautogui.click(target) 
            
            # Clear and enter /n + code
            pyautogui.hotkey('command', 'a') # Mac uses 'command' instead of 'control'
            pyautogui.press('backspace')
            pyautogui.write(f"/n{code}")
            pyautogui.press('enter')
            
            # 3. Wait for load and Screenshot
            time.sleep(3)
            screenshot_name = os.path.join(SCREENSHOT_DIR, f"Result_{code}.png")
            pyautogui.screenshot(screenshot_name)
            print(f"SUCCESS: Captured {code}")

            # 4. Back button (SAP standard F3)
            pyautogui.press('f3')
            time.sleep(1)
                
        except Exception:
            traceback.print_exc()

if __name__ == "__main__":
    run_sap_automation()