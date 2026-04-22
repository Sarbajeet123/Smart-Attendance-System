from sklearn.neighbors import KNeighborsClassifier
import cv2
import pickle
import numpy as np
import os
import csv
import time
from datetime import datetime

# it will say that attendance taken or not
from win32com.client import Dispatch

def speak(str1):
    speak=Dispatch(("SAPI.SpVoice"))
    speak.Speak(str1)

video=cv2.VideoCapture(0)
facedetect = cv2.CascadeClassifier("haarcascade_frontalface_default.xml")
with open('names.pkl', 'rb') as f:  ## This line is used to OPEN name.pkl file
    Labels=pickle.load(f)
with open('faces_data.pkl','rb') as f:   ##for reading it from  face data
    Faces=pickle.load(f)
knn=KNeighborsClassifier(n_neighbors=5)   ## for 5 nearest distance
knn.fit(Faces,Labels)
imgBackground=cv2.imread("background.png")
Col_Names=['Name','Time']
while True:
    ret,frame=video.read()
    gray=cv2.cvtColor(frame,cv2.COLOR_BGR2GRAY)
    faces=facedetect.detectMultiScale(gray,1.3,5)
    for(x,y,w,h) in faces:
        crop_img=frame[y:y+h, x:x+w, :]
        resized_img=cv2.resize(crop_img,(50,50)).flatten().reshape(1,-1)#because we have to pass it inside machine learning algorithm so flatten needed
        output=knn.predict(resized_img)
        ts=time.time()#for storing time
        date=datetime.fromtimestamp(ts).strftime("%d-%m-%Y")#for storing date,month and year
        timestamp=datetime.fromtimestamp(ts).strftime("%H-%M-%S")  # for storing hour,minute and second
        exist=os.path.isfile("Attendance/Attendance_"+date+".csv")
        cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 0, 255), 1)
        cv2.rectangle(frame, (x, y), (x + w, y + h), (50, 50, 255), 2)
        cv2.rectangle(frame, (x, y - 40), (x + w, y), (50, 50, 255), -1)
        cv2.putText(frame,str(output[0]),(x,y-15),cv2.FONT_HERSHEY_COMPLEX,1,(225,225,225),1)
        cv2.rectangle(frame,(x,y),(x+w, y+h),(50,50,255),1)
        attendance=[str(output[0]),str(timestamp)] #attendance = ["Sarbajeet", "2026-02-09 10:45:22"]
    imgBackground[162:162 + 480, 55:55 + 640] = frame   #for background frame
    cv2.imshow("Frame", imgBackground)   #to show face inside background frame
    cv2.imshow("frame:",frame)
    k=cv2.waitKey((1))
    if k==ord('o'):
        speak("Attendance Taken..")  ## for speaking wheather attendance taken or not
        time.sleep(5)# sleep after 5 sec
        if exist:
            with open("Attendance/Attendance_"+date+".csv","+a") as csvfile:
                writer=csv.writer(csvfile)
                writer.writerow(attendance)
        else:
            with open("Attendance/Attendance_"+date+".csv","+a") as csvfile:
                writer=csv.writer(csvfile)
                writer.writerow(Col_Names)
                writer.writerow(attendance)
            csvfile.close()
    if k==ord('q'):
        break
video.release()
cv2.destroyAllWindows()

