import cv2
import matplotlib.pyplot as plt

image = cv2.imread("/Users/atharva.gautam.29/Desktop/AI Python/OpenCV/Lesson 3/London_Skyline_(125508655).jpeg")
image_rgb = cv2.cvtColor(image,cv2.COLOR_BGR2RGB)
height,width,_ = image_rgb.shape
rect1_width,rect1_height = 500,200
pt1 = 300,650
pt2 = (pt1[0]+rect1_width,pt1[1]+rect1_height)
cv2.rectangle(image_rgb,pt1,pt2,(0,255,255),3,)
pt3 = 590,130
pt4 = 450,430
c1x = (pt3[0]+0)
c1y = (pt3[1]+0)
cv2.circle(image_rgb,(c1x,c1y),20,(0,255,0),-1)
c2x = (pt4[0]+0)
c2y = (pt4[1]+0)
cv2.circle(image_rgb,(c2x,c2y),20,(150,0,100),-1)
cv2.line(image_rgb,(c1x,c1y),(c2x,c2y),(0,0,0),3)
pt5 = 400,400
cv2.putText(image_rgb,"LONDONNNN",(pt5[0],pt5[1]),cv2.FONT_HERSHEY_SIMPLEX,7,(0,165,255),5,cv2.LINE_AA)
arrow_start = (width-50,20)
arrow_end = (width-50,height-20)
cv2.arrowedLine(image_rgb,arrow_start,arrow_end,(255,255,0),3,tipLength=0.05)

#cv2.imshow("London",image_rgb)
#cv2.waitKey(0)
plt.figure(figsize=(12,8))
plt.imshow(image_rgb)
plt.axis("off")
plt.title("London")
plt.show()

