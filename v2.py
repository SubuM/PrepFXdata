import pyautogui
import time
import os

# --- Configuration ---
T_CODES = ["MM03", "VA03", "SU01"]
SCREENSHOT_DIR = "./SAP_Screenshots"
ANCHOR_IMAGE = './sap_anchor.png' 

if not os.path.exists(SCREENSHOT_DIR):
    os.makedirs(SCREENSHOT_DIR)

def run_sap_automation():
    print(">>> Switch to SAP now! Starting in 5 seconds...")
    time.sleep(5)

    for code in T_CODES:
        try:
            # Locate the Command Field area (Anchor)
            # confidence=0.8 is the "sweet spot" for SAP
            location = pyautogui.locateOnScreen(ANCHOR_IMAGE, confidence=0.8)
            
            if location:
                # 1. Click the Command Field
                pyautogui.click(pyautogui.center(location))
                
                # 2. Reset and Enter Code: /n forces a return to the main menu first
                # This is more reliable than hitting 'Back' multiple times
                full_command = f"/n{code}"
                
                pyautogui.hotkey('ctrl', 'a')
                pyautogui.press('backspace')
                pyautogui.write(full_command)
                pyautogui.press('enter')
                
                # 3. Wait for the transaction screen to load
                time.sleep(3) 
                
                # 4. Capture the Result
                screenshot_name = os.path.join(SCREENSHOT_DIR, f"Result_{code}.png")
                pyautogui.screenshot(screenshot_name)
                print(f"Captured: {code}")
                
            else:
                print(f"Skipping {code}: Could not find the SAP Command Field area.")
                
        except Exception as e:
            print(f"Error processing {code}: {e}")

if __name__ == "__main__":
    run_sap_automation()