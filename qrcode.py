import cv2
from PIL import Image

# Path to your QR code image
image_path = "35899976-e839-42c6-b079-69956f19fba3.png"

# Read the image
img = cv2.imread(image_path)

# Initialize QRCode detector
detector = cv2.QRCodeDetector()

# Detect and decode
data, points, _ = detector.detectAndDecode(img)

if data:
    print("Decoded QR Code Data:", data)
else:
    print("No QR Code detected.")
