import cv2
import matplotlib.pyplot as plt
image=cv2.imread("logo.jpg")

image_rgb=cv2.cvtColor(image,cv2.COLOR_BGR2RGB)
plt.imshow(image_rgb)
plt.title("RGB IMAGE")
plt.show()

gray_image=cv2.cvtColor(image,cv2.COLOR_BGR2GRAY)
plt.imshow(gray_image)
plt.title("GRAYSCALE IMAGE")
plt.show()

h,w=image.shape[:2]
center=(w//2,h//2)

matrix=cv2.getRotationMatrix2D(center,45,1)
rotation=cv2.warpAffine(image,matrix,(w,h))
bright=cv2.convertScaleAbs(image,alpha=1,beta=50)

cv2.imshow("Rotated",rotation)

cv2.imshow("Brightness",bright)

cv2.waitKey(0)

cv2.destroyAllWindows()
