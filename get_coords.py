import pyautogui
import time

def main():
    print("Point your mouse at the TOP-LEFT corner of the active game screen...")
    time.sleep(5) # You have 5 seconds to move your mouse
    top_left = pyautogui.position()
    print(f"Locked Top-Left: {top_left}\n")

    print("Now point your mouse at the BOTTOM-RIGHT corner of the game screen...")
    time.sleep(5)
    bottom_right = pyautogui.position()
    print(f"Locked Bottom-Right: {bottom_right}\n")

    width = bottom_right.x - top_left.x
    height = bottom_right.y - top_left.y

    print("Copy and paste this into your clash_env.py:")
    print("-" * 50)
    print(f'self.monitor = {{"top": {top_left.y}, "left": {top_left.x}, "width": {width}, "height": {height}}}')
    print("-" * 50)

if __name__ == "__main__":
    main()