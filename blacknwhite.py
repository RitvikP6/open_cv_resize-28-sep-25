import cv2
image = cv2.imread('Coding.jpg')
gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
resized_image = cv2.resize(gray_image,(224,224))
cv2.imshow("Processed image", resized_image)


key = cv2.waitKey(0)

if key == ord('s'):
    cv2.inwrite('gri.jpg', resized_image)
    print("Image saved as gri.jpg")
else:
    print("Image ain't saved")
cv2.destoryAllWindows()
print(f"Processed Image Dimentions: {resized_image.shape}")
