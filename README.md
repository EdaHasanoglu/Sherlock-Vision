# 🕵️‍♀️ Sherlock-Vision: AI-Powered OSINT & Privacy Analysis Tool

> *"Digital footprints are often hidden in plain sight. Sherlock-Vision reveals them."*

## 🚀 Overview
**Sherlock-Vision** is a cybersecurity and OSINT (Open Source Intelligence) tool designed to analyze images for privacy leaks. By combining **Computer Vision** (Face Detection) and **OCR** (Optical Character Recognition), it automatically scans photos to identify potential security risks such as:
* **Identity Leakage:** Exposed faces in public or private settings.
* **Data Leakage:** Sensitive text on screens, documents, sticky notes, or background objects.

This project explores the intersection of **Psychology** (Inattentional Blindness) and **Digital Security**, aiming to automate the "Attacker's Perspective" to help users secure their physical environment.

## 🛠️ Tech Stack
* **Language:** Python 3.x
* **Computer Vision:** OpenCV (Haar Cascade Classifiers)
* **OCR Engine:** Tesseract (via `pytesseract`)
* **Image Processing:** NumPy, Pillow

## ✨ Key Features
* **Face Detection:** Locates human faces even in complex backgrounds using optimized Cascade Classifiers.
* **Text Extraction:** Reads hidden or background text using Tesseract OCR with image preprocessing (Thresholding/Binarization) to improve accuracy on low-quality images.
* **Risk Visualization:** Highlights threats with bounding boxes (Red for Faces, Green for Text).

## ⚙️ Installation & Usage

1.  **Clone the Repository:**
    ```bash
    git clone [https://github.com/YOUR_USERNAME/Sherlock-Vision.git](https://github.com/YOUR_USERNAME/Sherlock-Vision.git)
    cd Sherlock-Vision
    ```

2.  **Install Dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

3.  **Important: Install Tesseract Engine:**
    * You must install the Tesseract executable for the OCR to work.
    * [Download for Windows here](https://github.com/UB-Mannheim/tesseract/wiki)
    * *Note: The script assumes Tesseract is installed at `C:\Program Files\Tesseract-OCR\tesseract.exe`.*

4.  **Run the Tool:**
    ```bash
    python main.py
    ```

## 📸 Screenshots
*(Screenshots of the tool in action analyzing privacy risks)*

## ⚖️ Disclaimer
This tool is intended for **educational purposes and self-privacy audits only**. Do not use this tool to analyze images of individuals without their consent. The developer is not responsible for any misuse of this software.

---
*Developed by [Eda] - Cybersecurity & AI Enthusiast*