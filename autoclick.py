import pyautogui
import time

WAIT       = 10.0 # wait time before program starts
REPEAT     = 5000  # how many times a list will be typed

INTERVAL_L = 3 # interval between loops

for i in range( REPEAT ):
    pyautogui.leftClick()
    time.sleep( INTERVAL_L );