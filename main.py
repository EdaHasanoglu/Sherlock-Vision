import cv2
import numpy as np
import pytesseract
import os

# CONFIGURATION: Pointing to the Tesseract engine
# Note: Update this path based on your installation directory if necessary.
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

def main():
    print("--- SHERLOCK VISION V1.0 (OSINT TOOL) ---")
    
    # 1. Get image path from user
    image_path = input("Enter image filename (e.g., suspect.jpg): ").strip()
    
    # Check if file exists to prevent crash
    if not os.path.exists(image_path):
        print(f"ERROR: File '{image_path}' not found. Please check the name and try again.")
        return

    img = cv2.imread(image_path)
    
    # Create a grayscale copy for processing
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # --- MODULE 1: FACE DETECTION (Haar Cascades) ---
    print("\n[SYSTEM] Scanning for faces...")
    
    # Tuned parameters: scaleFactor=1.1, minNeighbors=6 to reduce false positives
    face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
    faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=6, minSize=(30, 30))
    
    print(f"[RESULT] {len(faces)} face(s) detected.")
    
    for (x, y, w, h) in faces:
        # Draw Red Box around face
        cv2.rectangle(img, (x, y), (x+w, y+h), (0, 0, 255), 2)
        cv2.putText(img, "TARGET", (x, y-10), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0,0,255), 2)

    # --- MODULE 2: TEXT EXTRACTION (OCR / Preprocessing) ---
    print("[SYSTEM] Preprocessing image for text extraction...")
    
    # 1. Binarization (Thresholding) to isolate text from background
    val, thresh = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY | cv2.THRESH_OTSU)
    
    # 2. Inversion (Sometimes text is white on black, like terminal screens)
    # Tesseract works best with black text on white background usually, but we try the thresholded version.
    
    print("[SYSTEM] Running OCR engine (Tesseract)...")
    
    # Configuration: --psm 11 (Sparse text) is better for random text in images
    custom_config = r'--oem 3 --psm 11'
    
    try:
        data = pytesseract.image_to_data(thresh, config=custom_config, output_type=pytesseract.Output.DICT)
        
        found_text_count = 0
        print("\n--- CRITICAL DATA EXTRACTED ---")
        
        n_boxes = len(data['text'])
        for i in range(n_boxes):
            # Filter: Confidence > 40% and Length > 2 chars to remove noise
            if int(data['conf'][i]) > 40:
                text = data['text'][i].strip()
                if len(text) > 2:
                    (x, y, w, h) = (data['left'][i], data['top'][i], data['width'][i], data['height'][i])
                    # Draw Green Box around text
                    cv2.rectangle(img, (x, y), (x + w, y + h), (0, 255, 0), 2)
                    print(f" -> {text} (Conf: {data['conf'][i]}%)")
                    found_text_count += 1
        
        if found_text_count == 0:
            print("[INFO] No readable text found. Image might be too blurry.")

    except Exception as e:
        print(f"OCR ERROR: {e}")
        print("Tip: Ensure Tesseract-OCR is installed and the path is correct.")

    # Show Output
    cv2.imshow('Sherlock Vision - Analysis Result', img)
    # cv2.imshow('Debug View (Threshold)', thresh) # Uncomment to see what computer sees
    
    print("\n[INSTRUCTION] Press any key in the image window to exit.")
    cv2.waitKey(0)
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()