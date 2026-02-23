import pyautogui
import time
import os

# --- PATH CONFIGURATION ---
BASE_PATH = os.path.dirname(os.path.abspath(__file__))
SCREENSHOT_DIR = os.path.join(BASE_PATH, "SAP_Screenshots")
TCODE_FILE = os.path.join(BASE_PATH, "tcodes.txt")

def load_tcodes():
    """Reads transaction codes from tcodes.txt."""
    if not os.path.exists(TCODE_FILE):
        print(f"!!! Error: {TCODE_FILE} not found. Creating a sample file.")
        with open(TCODE_FILE, 'w') as f:
            f.write("MM03\nVA03\nSE11")
        return ["MM03", "VA03", "SE11"]
    
    with open(TCODE_FILE, 'r') as f:
        # Read lines, strip whitespace, and ignore empty lines
        codes = [line.strip() for line in f if line.strip()]
    return codes

def clean_mac_buffer():
    """Forcefully releases all keys to prevent Mac Gestures/App Store bugs."""
    for key in ['command', 'option', 'ctrl', 'shift']:
        pyautogui.keyUp(key)
    pyautogui.press('esc') # Closes any accidental Spotlight/Widget pops
    time.sleep(0.5)

def run_sap_automation():
    # Load codes from the external file
    t_codes = load_tcodes()
    print(f"Loaded {len(t_codes)} transactions to process.")

    if not os.path.exists(SCREENSHOT_DIR):
        os.makedirs(SCREENSHOT_DIR)

    print(">>> Switch to SAP now. Starting in 5 seconds...")
    time.sleep(5) 

    for code in t_codes:
        print(f"--- Executing: {code} ---")
        
        # 1. INITIAL GHOST KEY KILLER
        clean_mac_buffer()
        time.sleep(0.5)
        
        # 2. FAST FOCUS (Simultaneous)
        pyautogui.keyDown('ctrl')
        pyautogui.press('/')
        pyautogui.keyUp('ctrl')
        time.sleep(0.5)

        # 3. SECONDARY MAC BUFFER RESET
        clean_mac_buffer()
        
        # 4. TYPE THE CODE CHARACTER BY CHARACTER
        print(f"Typing: {code}")
        for char in code:
            pyautogui.write(char)
            time.sleep(0.5) # The "Gold Standard" delay for your Mac
        
        pyautogui.press('enter')
        
        # 5. WAIT & SCREENSHOT
        print(f"Waiting for {code} to load...")
        time.sleep(6) 
        
        path = os.path.join(SCREENSHOT_DIR, f"result_{code}.png")
        pyautogui.screenshot(path)
        print(f"Saved: {path}")
        
        # 6. RETURN TO HOME
        # This ensures you are back at the menu for the next code
        pyautogui.press('f3')
        time.sleep(2)

    # Final cleanup
    clean_mac_buffer()
    print("\n--- ALL TRANSACTIONS PROCESSED ---")

if __name__ == "__main__":
    run_sap_automation()