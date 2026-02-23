import pyautogui
import time
import os

# --- Configuration ---
T_CODES = ["MM03", "VA03", "SE11"]
SCREENSHOT_DIR = "./SAP_Screenshots"
ANCHOR_IMAGE = 'sap_anchor.png' # Your snippet of the top-left command area

if not os.path.exists(SCREENSHOT_DIR):
    os.makedirs(SCREENSHOT_DIR)

def run_sap_automation():
    print(">>> Switch to SAP now! Starting in 5 seconds...")
    time.sleep(5)

    for code in T_CODES:
        try:
            # 1. Locate the anchor (Command Field area)
            # confidence=0.8 handles slight Windows theme/color differences
            location = pyautogui.locateOnScreen(ANCHOR_IMAGE, confidence=0.8)
            
            if location:
                # Click the center of the anchor image
                pyautogui.click(pyautogui.center(location))
                
                # 2. Use the '/n' trick to reset and enter the new code
                # This acts as a 'Back' button and 'New Transaction' combined
                full_command = f"/n{code}"
                
                pyautogui.hotkey('ctrl', 'a')
                pyautogui.press('backspace')
                pyautogui.write(full_command)
                pyautogui.press('enter')
                
                print(f"Entering {code}...")
                
                # 3. Wait for the screen to load
                time.sleep(3) 
                
                # 4. Capture the Result
                screenshot_name = os.path.join(SCREENSHOT_DIR, f"Result_{code}.png")
                pyautogui.screenshot(screenshot_name)
                print(f"Captured: {screenshot_name}")
                
                # 5. Hit 'Esc' or 'F3' (Back) just to be clean, if desired
                # pyautogui.press('f3') 
                
            else:
                print(f"Skipping {code}: Could not find the SAP Command Field on screen.")
                
        except Exception as e:
            print(f"Error processing {code}: {e}")

if __name__ == "__main__":
    run_sap_automation()