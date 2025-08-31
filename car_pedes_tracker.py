import cv2

img_file='carsss.jpg'

#pretrained car classifer  works on haar features
car_classifier='cars.xml'

# import the photo into opencv image
img=cv2.imread(img_file)
# covrt the img to black and white
BnW=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)

car_tracker=cv2.CascadeClassifier(car_classifier)

# detect cars classifier
cars=car_tracker.detectMultiScale(BnW)
# draw the rectangle upon the cars to make it look like it is get detected

for x,y,w,h in cars:    
    cv2.rectangle(img,(x,y),(x+w,y+h),(0,0,255),2)

# display the image with car spotted
cv2.imshow('car detector',img)

# if waitkey is not written the image will pop for only few miliseconds
cv2.waitKey()

print("code run")