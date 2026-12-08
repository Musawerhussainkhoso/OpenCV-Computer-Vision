import cv2

imread = cv2.imread("HorseDetection.jpg")
if imread is None:
    print("Error: Image not found or unable to read.")
else:
    cv2.imshow("Horse Detection", imread)
    cv2.waitKey(0)
    cv2.destroyAllWindows()    
