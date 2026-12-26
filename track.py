import cv2
import mediapipe as mp

VIDEO = "data/hello/part_8/hello_11.mp4"

mp_h = mp.solutions.holistic
draw = mp.solutions.drawing_utils

cap = cv2.VideoCapture(VIDEO)
if not cap.isOpened():
    raise SystemExit(f"Could not open {VIDEO}")

fps = cap.get(cv2.CAP_PROP_FPS) or 25
size = (int(cap.get(cv2.CAP_PROP_FRAME_WIDTH)),
        int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT)))
out = cv2.VideoWriter("data/tracked.mp4",
                      cv2.VideoWriter_fourcc(*"mp4v"), fps, size)

total = left = right = 0
with mp_h.Holistic() as model:
    while True:
        ok, frame = cap.read()
        if not ok:
            break
        r = model.process(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))
        draw.draw_landmarks(frame, r.pose_landmarks, mp_h.POSE_CONNECTIONS)
        draw.draw_landmarks(frame, r.left_hand_landmarks, mp_h.HAND_CONNECTIONS)
        draw.draw_landmarks(frame, r.right_hand_landmarks, mp_h.HAND_CONNECTIONS)
        out.write(frame)
        total += 1
        left += r.left_hand_landmarks is not None
        right += r.right_hand_landmarks is not None

cap.release()
out.release()
print(f"Frames: {total}, left hand: {left}, right hand: {right}")