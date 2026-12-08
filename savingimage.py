import cv2
image_read = cv2.imread("HorseDetection.jpg")
if image_read is not None:
    success = cv2.imwrite("HorseDetection_copy.jpg", image_read)
    if success:
        print("Image saved successfully.")
    else:
        print("Error: Unable to save the image.")
else:
    print("Error: Image not found or unable to read.")        