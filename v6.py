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

def get_scaled_anchor():
    """Resizes the anchor image to match Mac Retina scaling if needed."""
    img = Image.open(ANCHOR_IMAGE_PATH)
    # Most Macs are 2x scaling. We resize to 50% of the pixel width
    # to match the coordinate system pyautogui uses.
    new_size = (int(img.width / 2), int(img.height / 2))
    return img.resize(new_size, Image.Resampling.LANCZOS)

def run_sap_automation():
    print(">>> Preparing scaled anchor for Mac...")
    try:
        # We process the image in memory so you don't have to manually resize it
        scaled_anchor = get_scaled_anchor()
    except Exception as e:
        print(f"Error loading image: {e}")
        return

    print(">>> Switch to SAP now! Starting in 5 seconds...")
    time.sleep(5)

    for code in T_CODES:
        print(f"\n--- Processing: {code} ---")
        try:
            # We pass the Resized Image object directly to locateOnScreen
            location = pyautogui.locateOnScreen(scaled_anchor, confidence=0.7, grayscale=True)
            
            if location is None:
                print("FAILED: Image still not found. Try taking a 'smaller' snippet of just the icon.")
                continue

            print(f"FOUND: Anchor at {location}")
            
            # Click and Focus
            target = pyautogui.center(location)
            pyautogui.click(target)
            time.sleep(0.5)
            
            # Mac-specific: Command instead of Control
            pyautogui.hotkey('command', 'a')
            pyautogui.press('backspace')
            pyautogui.write(f"/n{code}")
            pyautogui.press('enter')
            
            print(f"Waiting for {code} to load...")
            time.sleep(4) 
            
            # Capture
            save_path = os.path.join(SCREENSHOT_DIR, f"Result_{code}.png")
            pyautogui.screenshot(save_path)
            print(f"SUCCESS: Captured {code}")

            # Hit Back (F3)
            pyautogui.press('f3')
            time.sleep(1)
                
        except Exception:
            traceback.print_exc()

if __name__ == "__main__":
    run_sap_automation()