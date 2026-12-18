import pyautogui
import time

text_list = []
# text_list.append("dun fight b")
text_list.append("dun mine -shard")
# text_list.append("dun mine b")
# text_list.append("dun hug")
# text_list.append("dun pray b")

# text_list.append("dun activate c")
# text_list.append("dun buy m1")
# text_list.append("dun buy cons spell")

# text_list.append("dun sal spell -fav")
# text_list.append("dun shrine get 2 -fav")
# # text_list.append("dun sell -fav")
# text_list.append("y")


# text_list.append("dun sm ad all")

# text_list.append("dun plo load 7")
# text_list.append("dun ph")
# text_list.append(".2")
# text_list.append("dun plo load 2")




WAIT       = 5.0 # wait time before program starts
REPEAT     = 300  # how many times a list will be typed

INTERVAL_C = 0.01 # interval between characters
INTERVAL_T = 1.7 # interval between texts
INTERVAL_L = 5 # interval between loops


ENTER_BETWEEN_TEXTS = True

print(f"in {WAIT} seconds, will start typing {REPEAT} times")
time.sleep(WAIT)

for i in range( REPEAT ):
    for text in text_list:
        pyautogui.write( text, interval= INTERVAL_C )
        if ENTER_BETWEEN_TEXTS:
            pyautogui.press("enter") 
        time.sleep( INTERVAL_T );
    time.sleep( INTERVAL_L );

print(f"Finished typing {REPEAT} times")