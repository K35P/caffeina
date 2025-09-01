#!/usr/bin/env python3
import pyautogui
import threading
import time
import keyboard

stop_flag = False

def move_mouse():
    while not stop_flag:
        x, y = pyautogui.position()
        pyautogui.moveTo(x + 150, y)  # move to right
        time.sleep(0.2)
        pyautogui.moveTo(x, y)        # return to initial position
        time.sleep(60)                # await 1 minute

def listen_for_key():
    global stop_flag
    keyboard.read_event()  # await the pression of any button to stop
    stop_flag = True
    print("Script stopped.")

# Separated thread for mouse and keyboard listener
thread_mouse = threading.Thread(target=move_mouse)
thread_keyboard = threading.Thread(target=listen_for_key)

thread_mouse.start()
thread_keyboard.start()

thread_mouse.join()
thread_keyboard.join()
