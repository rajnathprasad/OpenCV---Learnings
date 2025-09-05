import os
import cv2 as cv
import numpy as np

haar_cascade = cv.CascadeClassifier("haar_face.xml")
people=[]
DIR = r'E:\OpenCV\media\faces'
for i in os.listdir(DIR):
    people.append(i)
print(people)
features=[]
labels=[]


valid_exts = (".jpg", ".jpeg", ".png", ".bmp", ".tiff", ".tif", ".webp")

def create_train():
    for person in people:
        path = os.path.join(DIR, person)
        label = people.index(person)

        for img in os.listdir(path):
            img_path = os.path.join(path, img)

            # filter unsupported formats
            if not img.lower().endswith(valid_exts):
                print(f"Skipping unsupported file: {img_path}")
                continue

            img_array = cv.imread(img_path)
            if img_array is None:
                print(f"⚠️ Failed to load: {img_path}")
                continue

            gray = cv.cvtColor(img_array, cv.COLOR_BGR2GRAY)
            faces_rect = haar_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=4)

            for (x, y, w, h) in faces_rect:
                faces_roi = gray[y:y+h, x:x+w]
                labels.append(label)
                features.append(faces_roi)

            
create_train()
print("Training done!!!")

features = np.array(features,dtype = "object")
labels=np.array(labels)

face_recognizer = cv.face.LBPHFaceRecognizer_create()

#Train the Recognizer on the features list and the labels list
face_recognizer.train(features,labels)


face_recognizer.save("face_trained.yaml")

np.save("Features.npy",features)
np.save("labels.npy",labels)

