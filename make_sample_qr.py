"""Generate sample QR code images for testing (uses OpenCV only)."""
import os
import cv2
import numpy as np

SAMPLES = {
    "safe_google.png": "https://www.google.com",
    "suspicious_shortlink.png": "https://bit.ly/3xQrDemo",
    "dangerous_phishing.png": "http://192.168.10.5/secure-login/verify-account?user=bank",
}


def make_qr(text, path, scale=8, border=4):
    encoder = cv2.QRCodeEncoder.create()
    qr = encoder.encode(text)
    qr = cv2.copyMakeBorder(qr, border, border, border, border,
                            cv2.BORDER_CONSTANT, value=255)
    qr = cv2.resize(qr, None, fx=scale, fy=scale, interpolation=cv2.INTER_NEAREST)
    cv2.imwrite(path, qr)


if __name__ == "__main__":
    os.makedirs("sample_qr_codes", exist_ok=True)
    for name, text in SAMPLES.items():
        make_qr(text, os.path.join("sample_qr_codes", name))
        print("Created sample_qr_codes/" + name)
