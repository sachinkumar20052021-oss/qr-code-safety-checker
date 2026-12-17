# QR Code Safety Checker

A Python tool that decodes a QR code image and analyses the hidden URL for phishing ("quishing") risk, giving a **SAFE / SUSPICIOUS / DANGEROUS** verdict with reasons.  
Includes both a **command-line interface** and a **Flask web demo**. Scan results can optionally be saved to **IBM Cloud Object Storage**.

---

## Problem Statement
QR code scams (quishing) trick users into visiting malicious links they cannot inspect before scanning. This tool decodes a QR image and checks the embedded URL for risk indicators so users can judge a link before opening it.

---

## Features
- Decodes QR images using OpenCV
- Detects: missing HTTPS, raw IP addresses, URL shorteners, punycode lookalike domains, `@` tricks, risky TLDs, too many subdomains, very long URLs, suspicious keywords
- Risk score + clear verdict + per-reason breakdown
- Local scan history (`scan_history.json`)
- Flask web UI — paste a URL **or** upload a QR image, see instant results
- Optional upload of every scan to IBM Cloud Object Storage (`--cloud`)

---

## Tech Stack
Python 3 · OpenCV · Flask · IBM Cloud Object Storage (`ibm-cos-sdk`) · IBM Bob (IDE)

---

## Installation

```bash
pip install -r requirements.txt
```

---

## Usage

### Web demo (recommended)
```bash
python app.py
```
Open **http://127.0.0.1:5000** in your browser.

### Command-line
```bash
# generate 3 sample QR codes
python make_sample_qr.py

# scan a QR image
python qr_safety_checker.py sample_qr_codes/dangerous_phishing.png

# scan and also save to IBM Cloud
python qr_safety_checker.py sample_qr_codes/dangerous_phishing.png --cloud

# view local scan history
python qr_safety_checker.py --history
```

---

## Scoring

| Score | Verdict    |
|-------|------------|
| 0 – 2 | ✅ SAFE     |
| 3 – 5 | ⚠️ SUSPICIOUS |
| 6 +   | 🚨 DANGEROUS |

---

## IBM Cloud Setup
See [`IBM_CLOUD_SETUP.md`](IBM_CLOUD_SETUP.md). Set these environment variables:  
`COS_API_KEY` · `COS_INSTANCE_CRN` · `COS_ENDPOINT` · `COS_BUCKET`

---

## Project Structure

```
qr_safety_checker.py      CLI tool — decode & analyse a QR image
app.py                    Flask web server
templates/index.html      Web UI
make_sample_qr.py         Generate test QR images
sample_qr_codes/          Example QR images (safe / suspicious / dangerous)
requirements.txt          Python dependencies
IBM_CLOUD_SETUP.md        IBM Cloud Object Storage setup guide
GITHUB_UPLOAD_GUIDE.md    How to push this repo to GitHub
```

---

## Disclaimer
This is an educational tool. A SAFE verdict does not guarantee a link is harmless.
