import cv2
import mediapipe as mp
import pyautogui 
import time
import math


# Initialize mediapipe hands
mp_hands=mp.solutions.hands
mp_drawing=mp.solutions.drawing_utils
hands = mp_hands.Hands(max_num_hands=1, min_detection_confidence=0.7)

#Start Webcam
cap=cv2.VideoCapture(0)

# Gesture time control
click_times=[]
scroll_mode=False
freeze_cursor=False
screenshot_cooldown=2
last_screenshot_time=0
message_text=""
message_color=(0,255,255)
message_until=0

# Cursor settings
margin=0.15      
smooth=4         
pyautogui.PAUSE=0


screen_w,screen_h=pyautogui.size()
print("\n Smart Hand mouse control system.")
prev_screen_x,prev_screen_y=pyautogui.position()


if not cap.isOpened():
    print("cannot open camera")
    raise SystemExit
while True:
    ret,frame=cap.read()
    if not ret:
        print("can't receive frame")
        break
    frame=cv2.flip(frame,1)
    rgb=cv2.cvtColor(frame,cv2.COLOR_BGR2RGB)
    result=hands.process(rgb)
    if result.multi_hand_landmarks:
        for hand_landmarks in result.multi_hand_landmarks:
            mp_drawing.draw_landmarks(frame,hand_landmarks,mp_hands.HAND_CONNECTIONS)

            #get finger tip
            thumb_tip=hand_landmarks.landmark[4] 
            index_tip=hand_landmarks.landmark[8]

            fingers=[
                1 if hand_landmarks.landmark[tip].y<hand_landmarks.landmark[tip-2].y else 0
                for tip in [8,12,16,20]
            ]

            #distance btwn thumb and index
            dist=math.hypot(thumb_tip.x -index_tip.x, thumb_tip.y -index_tip.y)

        
            if dist< 0.06 and sum(fingers)>=1:
                if not freeze_cursor:
                    freeze_cursor=True
                    click_times.append(time.time())

                    #double click check
                    if len(click_times)>=2 and click_times[-1]-click_times[-2]<0.4:
                       
                        pyautogui.click()
                        message_text="Double Click"
                        message_color=(0,255,255)
                        click_times=[]
                    else:
                        pyautogui.click()
                        message_text="Single Click"
                        message_color=(255,255,0)
                    message_until=time.time()+0.8
            else:
                freeze_cursor=False

            #scroll mode  
            if sum(fingers)==4 and not freeze_cursor:
                scroll_mode=True
            else:
                scroll_mode=False

            #scroll actions
            if scroll_mode:
                if index_tip.y<0.4:
                    pyautogui.scroll(60)
                    message_text="Scroll up"
                    message_color=(0,255,0)
                    message_until=time.time()+0.8
                elif index_tip.y>0.6:
                    pyautogui.scroll(-60)
                    message_text="Scroll down"
                    message_color=(0,0,255)
                    message_until=time.time()+0.8

            #screenshot (fist)
            elif sum(fingers)==0:
                current_time=time.time()
                if current_time-last_screenshot_time>screenshot_cooldown:
                    pyautogui.screenshot(f"screenshot_{int(current_time)}.png")
                    message_text="Screenshot Taken!"
                    message_color=(255,255,0)
                    message_until=time.time()+1.5
                    last_screenshot_time=current_time

            #move cursor by index finger 
            elif not freeze_cursor:
                nx=min(max((index_tip.x-margin)/(1-2*margin),0),1)
                ny=min(max((index_tip.y-margin)/(1-2*margin),0),1)
               
                screen_x=min(max(nx*screen_w,2),screen_w-3)
                screen_y=min(max(ny*screen_h,2),screen_h-3)
                screen_x=prev_screen_x+(screen_x-prev_screen_x)/smooth
                screen_y=prev_screen_y+(screen_y-prev_screen_y)/smooth
                pyautogui.moveTo(int(screen_x),int(screen_y))
                prev_screen_x,prev_screen_y=screen_x,screen_y

    if time.time()<message_until:
        cv2.putText(frame,message_text,(10,50),cv2.FONT_HERSHEY_SIMPLEX,1,message_color,2)

    cv2.imshow("live video",frame)
    if cv2.waitKey(1) & 0xFF==ord("q"):
       break
hands.close()
cap.release()
cv2.destroyAllWindows()