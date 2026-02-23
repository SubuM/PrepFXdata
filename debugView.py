import pyautogui
import time
import os
from PIL import Image

# --- Configuration ---
T_CODES = ["MM03", "VA03", "SE11"]
BASE_PATH = os.path.dirname(os.path.abspath(__file__))
ANCHOR_IMAGE_PATH = os.path.join(BASE_PATH, 'sap_anchor.png')

def run_diagnostic():
    print(">>> Diagnostic Mode")
    print(">>> Switch to SAP now! Taking a diagnostic shot in 5 seconds...")
    time.sleep(5)
    
    # Take a screenshot of what the script sees
    debug_shot = pyautogui.screenshot()
    debug_shot.save("debug_view.png")
    print(f"DIAGNOSTIC: Created 'debug_view.png'. Open this file!")
    print(f"Screen size reported by Python: {pyautogui.size()}")

    # Try to find the image with very low confidence to see the 'best' match
    try:
        # We manually load and resize for Retina here
        img = Image.open(ANCHOR_IMAGE_PATH)
        scaled_anchor = img.resize((int(img.width/2), int(img.height/2)))
        
        # We use a super low confidence just to see what the 'best' match is
        location = pyautogui.locateOnScreen(scaled_anchor, confidence=0.1)
        if location:
            print(f"Best match found at {location}")
        else:
            print("No match found even at 10% confidence.")
    except Exception as e:
        print(f"Error during diagnostic: {e}")

if __name__ == "__main__":
    run_diagnostic()