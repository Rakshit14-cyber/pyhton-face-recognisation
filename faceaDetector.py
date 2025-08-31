import cv2


#load some pre-trained data on face frontals from opencv(haar cascade algorithm)
trained_face=cv2.CascadeClassifier('haarcascade_frontalface_default.xml')

# img=cv2.imread('rdj.jpg')
#you  must convert img in black and white
webcam=cv2.VideoCapture(0) 

while True:
    # read the current frames
    success_frame,frame=webcam.read()
    # this return tuple 1st is boolean and 2nd is the actual image/farme that will be read from webcam


    greyscale_img=cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    face_cord=trained_face.detectMultiScale(greyscale_img)


     # Draw rectangles around all detected faces
    for (x, y, w, h) in face_cord:
        cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)

    cv2.imshow('trying face detection',frame)
    #this pause your execution of code
    key= cv2.waitKey(1)
# stop if Q key is pressed --- looked up for ASCII character
    if key==81 or key==113:
        break

webcam.release()
#detect faces

# face_cord = trained_face.detectMultiScale(greyscale_img)
# print(face_cord)

#  # Draw rectangles around all detected faces
# for (x, y, w, h) in face_cord:
#     cv2.rectangle(img, (x, y), (x + w, y + h), (0, 255, 0), 2)


# cv2.imshow('trying face detection',greyscale_img)
# #this pause your execution of code
# cv2.waitKey(1)

print("code run")



