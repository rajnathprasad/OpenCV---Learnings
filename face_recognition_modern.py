import numpy as np
import cv2 as cv
import os

haar_cascade = cv.CascadeClassifier("haar_face.xml")

people = []
DIR = r'E:\OpenCV\media\faces'
for i in os.listdir(DIR):
    people.append(i)

face_recognizer = cv.face.LBPHFaceRecognizer_create()
face_recognizer.read("face_trained.yaml")

# Load image
img = cv.imread(r"E:\OpenCV\media\validateFaces\test1.webp")
gray = cv.cvtColor(img, cv.COLOR_BGR2GRAY)

# Detect faces
faces_rect = haar_cascade.detectMultiScale(gray, 1.1, 4)


def draw_label(img, text, x, y, w, h, color=(255, 120, 0)):
    overlay = img.copy()
    for thickness in [3, 1]:
        cv.rectangle(overlay, (x, y), (x + w, y + h), color, thickness)
    img = cv.addWeighted(overlay, 0.35, img, 0.65, 0)

    (text_w, text_h), _ = cv.getTextSize(text, cv.FONT_HERSHEY_COMPLEX_SMALL, 0.9, 1)
    cv.rectangle(img, (x, y - text_h - 12), (x + text_w + 18, y), (20, 20, 20), -1)
    cv.putText(img, text, (x + 8, y - 5),
               cv.FONT_HERSHEY_COMPLEX_SMALL, 0.9, (0, 255, 255), 2, cv.LINE_AA)
    cv.putText(img, text, (x + 8, y - 5),
               cv.FONT_HERSHEY_COMPLEX_SMALL, 0.9, (255, 255, 255), 1, cv.LINE_AA)
    return img


for (x, y, w, h) in faces_rect:
    faces_roi = gray[y:y+h, x:x+w]
    label, confidence = face_recognizer.predict(faces_roi)
    print(f'Label = {people[label]} with a confidence of {confidence:.2f}')
    img = draw_label(img, people[label], x, y, w, h)

# ---------- MODERN WINDOW LOOK ----------
def modern_window(content, title="Face Recognition", width=800, height=600):
    # Create dark background
    window = np.zeros((height, width, 3), dtype=np.uint8)

    # Resize content proportionally to fit
    h, w = content.shape[:2]
    scale = min((width-40)/w, (height-80)/h)
    new_w, new_h = int(w*scale), int(h*scale)
    resized = cv.resize(content, (new_w, new_h))

    # Center content
    x_offset = (width - new_w) // 2
    y_offset = (height - new_h) // 2 + 30
    window[y_offset:y_offset+new_h, x_offset:x_offset+new_w] = resized

    # Draw custom title bar
    cv.rectangle(window, (0,0), (width,40), (30,30,30), -1)
    cv.putText(window, title, (20,25), cv.FONT_HERSHEY_COMPLEX_SMALL,
               1, (255,255,255), 1, cv.LINE_AA)

    return window

styled = modern_window(img, "Elegant Face Recognition")
cv.imshow("Elegant Face Recognition", styled)
cv.waitKey(0)
cv.destroyAllWindows()
