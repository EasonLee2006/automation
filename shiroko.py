import pyautogui
import time

text_list = []

WAIT       = 5.0 # wait time before program starts
REPEAT     = 500  # how many times a list will be typed

INTERVAL_C = 0.1 # interval between characters
INTERVAL_L = 9 # interval between loops


ENTER_BETWEEN_TEXTS = True

print(f"in {WAIT} seconds, will start typing {REPEAT} times")
time.sleep(WAIT)

for i in range( REPEAT ):
    pyautogui.write("/ec sh", interval=INTERVAL_C);
    pyautogui.press("enter", interval=INTERVAL_C);

    pyautogui.press("tab", interval=INTERVAL_C);
    pyautogui.press("tab", interval=INTERVAL_C);
    pyautogui.press("up", interval=INTERVAL_C);
    pyautogui.press("tab", interval=INTERVAL_C);
    pyautogui.press("enter", interval=INTERVAL_C);
    
    time.sleep( INTERVAL_L );

print(f"Finished typing {REPEAT} times")