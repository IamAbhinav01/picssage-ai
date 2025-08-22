import cv2
import numpy as np

def preprocess_image(image_bytes: bytes):
    # Convert raw bytes to NumPy array
    nparr = np.frombuffer(image_bytes, np.uint8)
    img = cv2.imdecode(nparr, cv2.IMREAD_COLOR)

    if img is None:
        return None, None

    # Convert to grayscale
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # Improve clarity: histogram equalization + bilateral filter
    gray = cv2.equalizeHist(gray)
    gray = cv2.bilateralFilter(gray, d=9, sigmaColor=75, sigmaSpace=75)

    # Face detection
    face = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
    faces = face.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5)

    if len(faces) == 0:
        _, buffer = cv2.imencode(".jpg", img)
        return buffer.tobytes(), None

    # Get largest detected face
    largest_face = max(faces, key=lambda r: r[2] * r[3])
    (x, y, w, h) = largest_face

    # Draw rectangle
    cv2.rectangle(img, (x, y), (x + w, y + h), (255, 0, 0), 3)

    # Optional: enhance face region with CLAHE
    face_region = gray[y:y+h, x:x+w]
    clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))
    enhanced_face = clahe.apply(face_region)
    img[y:y+h, x:x+w] = cv2.cvtColor(enhanced_face, cv2.COLOR_GRAY2BGR)

    _, buffer = cv2.imencode(".jpg", img)
    return buffer.tobytes(), largest_face
