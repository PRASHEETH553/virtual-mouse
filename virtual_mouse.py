import cv2
import mediapipe as mp
import pyautogui
import numpy as np
import math
import time
import threading
import tkinter as tk
from tkinter import messagebox
import webbrowser
import keyboard

# Mediapipe setup
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(max_num_hands=2, min_detection_confidence=0.75)
mp_draw = mp.solutions.drawing_utils

# Screen size
screen_w, screen_h = pyautogui.size()

# Gesture timers and states
clicking = False
dragging = False
two_hand_start_time = None
two_hand_triggered = False
victory_start_time = None
victory_triggered = False
ring_action_triggered = False
ring_action_start_time = None

left_click_active = False
last_left_click_time = 0
last_right_click_time = 0
drag_start_time = None
back_action_triggered = False
bmw_hold_start_time = None




def get_distance(p1, p2):
    return math.hypot(p2[0] - p1[0], p2[1] - p1[1])


def normalized_distance(lm1, lm2, ref1, ref2):
    base = get_distance((ref1.x, ref1.y), (ref2.x, ref2.y))
    dist = get_distance((lm1.x, lm1.y), (lm2.x, lm2.y))
    return dist / base if base != 0 else 0


def get_finger_states(lm):
    fingers = []
    tip_ids = [4, 8, 12, 16, 20]
    # Thumb
    fingers.append(1 if lm[4].x < lm[3].x else 0)
    # Other fingers
    for i in range(1, 5):
        fingers.append(1 if lm[tip_ids[i]].y < lm[tip_ids[i] - 2].y else 0)
    return fingers


def start_virtual_mouse():
    global clicking, dragging, two_hand_start_time, two_hand_triggered
    global victory_start_time, victory_triggered
    global ring_action_triggered, ring_action_start_time, custom_action_triggered
    global last_left_click_time, last_right_click_time, drag_start_time

    scroll_mode = False
    y_prev = None

    cap = cv2.VideoCapture(0)

    while True:
        success, img = cap.read()
        img = cv2.flip(img, 1)
        h, w, _ = img.shape
        current_time = time.time()

        results = hands.process(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))

        if results.multi_hand_landmarks:
            hand_count = len(results.multi_hand_landmarks)
            hand_landmarks = results.multi_hand_landmarks
            handedness = results.multi_handedness
            primary_hand = hand_landmarks[0]
            primary_label = handedness[0].classification[0].label
            lm = primary_hand.landmark

            fingers = get_finger_states(lm)
            thumb_up, index_up, middle_up, ring_up, pinky_up = fingers

            thumb_tip = lm[4]
            index_tip = lm[8]
            middle_tip = lm[12]

            # --- Cursor Always Moves with Index Finger ---
            if index_up:
                x = int(index_tip.x * screen_w)
                y = int(index_tip.y * screen_h)
                pyautogui.moveTo(x, y)

            # --- LEFT CLICK ---
            if get_distance((thumb_tip.x, thumb_tip.y), (index_tip.x, index_tip.y)) < 0.03:
                if time.time() - last_left_click_time > 1:
                    pyautogui.click()
                    print("🖱️ Left Click")
                    last_left_click_time = time.time()

            # --- RIGHT CLICK ---
            if get_distance((thumb_tip.x, thumb_tip.y), (middle_tip.x, middle_tip.y)) < 0.03:
                if time.time() - last_right_click_time > 1:
                    pyautogui.rightClick()
                    print("🖱️ Right Click")
                    last_right_click_time = time.time()

            # --- DRAG & DROP ---
            if get_distance((thumb_tip.x, thumb_tip.y), (index_tip.x, index_tip.y)) < 0.03 and not any(fingers[2:]):
                if drag_start_time is None:
                    drag_start_time = time.time()
                elif time.time() - drag_start_time >= 1.5 and not dragging:
                    dragging = True
                    pyautogui.mouseDown()
                    print("🖱️ Dragging Started")
            else:
                if dragging:
                    pyautogui.mouseUp()
                    print("🖱️ Dragging Stopped")
                    dragging = False
                drag_start_time = None

            # --- SCROLL MODE (Thumb UP only) ---
            if thumb_up and not index_up and not middle_up and not ring_up and not pinky_up:
                if not scroll_mode:
                    print("🖱️ Scroll Mode Activated")
                    scroll_mode = True
                    y_prev = lm[0].y
            else:
                if scroll_mode:
                    print("🛑 Scroll Mode Deactivated")
                    scroll_mode = False
                    y_prev = None

            if scroll_mode:
                y_curr = lm[0].y
                if y_prev is not None:
                    dy = y_curr - y_prev
                    if abs(dy) > 0.003:
                        pyautogui.scroll(-int(dy * 3000))
                        y_prev = y_curr



                        # --- BACK ACTION (Thumb + Middle UP only) ---
            if thumb_up and middle_up and not index_up and not ring_up and not pinky_up:
                if not back_action_triggered:
                    keyboard.press_and_release('alt+left')
                    print("⬅️ Back action triggered")
                    back_action_triggered = True
            else:
                back_action_triggered = False


            # --- EXIT (Spider-Man Gesture) ---
            if thumb_up and index_up and pinky_up and not middle_up and not ring_up:
                print("🕷️ Spider-Man gesture detected. Exiting.")
                cap.release()
                cv2.destroyAllWindows()
                break

            # --- VICTORY (Thumb + Index + Middle up) ---
            is_victory = thumb_up and index_up and middle_up and not ring_up and not pinky_up
            if is_victory:
                if victory_start_time is None:
                    victory_start_time = current_time
                elif current_time - victory_start_time > 1.5 and not victory_triggered:
                    webbrowser.open("https://prasheeth553.github.io/e-comerce/")
                    print("✌️ Victory gesture → Open e-commerce")
                    victory_triggered = True
            else:
                victory_start_time = None
                victory_triggered = False

            # --- THUMB + RING: Open BMW page with 1.5s hold ---
            thumb_ring_dist = get_distance((lm[4].x, lm[4].y), (lm[16].x, lm[16].y))

            if thumb_ring_dist < 0.08:
                if bmw_hold_start_time is None:
                    bmw_hold_start_time = time.time()
                elif time.time() - bmw_hold_start_time >= 1.5 and not custom_action_triggered:
                    webbrowser.open("https://prasheeth553.github.io/Bmw-interactive-web-page-/Bmw.html")
                    print("🤙 BMW page opened")
                    custom_action_triggered = True
            else:
                bmw_hold_start_time = None
                custom_action_triggered = False


            # --- THUMB + PINKY UP (others down): Open new tab ---
            if thumb_up and pinky_up and not index_up and not middle_up and not ring_up:
                if ring_action_start_time is None:
                    ring_action_start_time = current_time
                elif current_time - ring_action_start_time > 1 and not ring_action_triggered:
                    keyboard.press_and_release('ctrl+t')
                    print("📂 New tab opened")
                    ring_action_triggered = True
            else:
                ring_action_start_time = None
                ring_action_triggered = False

            # --- TWO-HAND: Index fingers touch → Open YouTube ---
            if hand_count == 2:
                hand1, hand2 = results.multi_hand_landmarks[0], results.multi_hand_landmarks[1]
                x1, y1 = int(hand1.landmark[8].x * w), int(hand1.landmark[8].y * h)
                x2, y2 = int(hand2.landmark[8].x * w), int(hand2.landmark[8].y * h)
                if math.hypot(x2 - x1, y2 - y1) < 40:
                    if two_hand_start_time is None:
                        two_hand_start_time = current_time
                    elif current_time - two_hand_start_time > 1 and not two_hand_triggered:
                        webbrowser.open("https://www.youtube.com")
                        print("👉 Two-hand index touch → YouTube")
                        two_hand_triggered = True
                else:
                    two_hand_start_time = None
                    two_hand_triggered = False
            else:
                two_hand_start_time = None
                two_hand_triggered = False

            # Draw landmarks
            for hand_lm in hand_landmarks:
                mp_draw.draw_landmarks(img, hand_lm, mp_hands.HAND_CONNECTIONS)

        cv2.imshow("Virtual Mouse", img)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break


#def run_gui():
#    root = tk.Tk()
#    root.title("Virtual Mouse")
#    root.geometry("300x150")
#
#    def on_start():
#        threading.Thread(target=start_virtual_mouse).start()
#        messagebox.showinfo("Started", "Virtual Mouse Started!")
#
#    def on_exit():
#        root.destroy()
#
#    tk.Button(root, text="Start", command=on_start, width=15, height=2).pack(pady=20)
#    tk.Button(root, text="Exit", command=on_exit, width=15, height=2).pack()
#    root.mainloop()
#
#
#if __name__ == "__main__":
#    run_gui()
