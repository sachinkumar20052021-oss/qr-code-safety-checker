# -*- coding: utf-8 -*-
"""QR Code Safety Checker - decode a QR image and rate the embedded URL's risk.

Usage:
    python qr_safety_checker.py path/to/qr.png
    python qr_safety_checker.py path/to/qr.png --cloud     # also save to IBM Cloud
    python qr_safety_checker.py --history                  # show local scan history
"""
import argparse
import json
import os
import re
import sys
from datetime import datetime, timezone
from urllib.parse import urlparse

import cv2

HISTORY_FILE = "scan_history.json"

SHORTENERS = {
    "bit.ly", "tinyurl.com", "t.co", "goo.gl", "ow.ly", "is.gd",
    "buff.ly", "rebrand.ly", "cutt.ly", "shorturl.at", "tiny.cc",
}
SUSPICIOUS_WORDS = [
    "login", "verify", "update", "secure", "account", "bank", "free",
    "gift", "prize", "winner", "password", "wallet", "claim", "urgent",
]
RISKY_TLDS = (".zip", ".xyz", ".top", ".tk", ".click", ".gq", ".work", ".ml")


# ---------- 1. Decode ----------
def decode_qr(image_path):
    """Return the text inside a QR code image, or None if unreadable."""
    if not os.path.isfile(image_path):
        raise FileNotFoundError(f"Cannot open image: {image_path}")
    img = cv2.imread(image_path)
    if img is None:
        raise FileNotFoundError(f"Cannot open image: {image_path}")
    data, _, _ = cv2.QRCodeDetector().detectAndDecode(img)
    return data or None


# ---------- 2. Analyze ----------
def analyze_url(url):
    """Return (score, reasons) for a URL. Higher score = riskier."""
    score, reasons = 0, []
    parsed = urlparse(url if "://" in url else "http://" + url)
    host = (parsed.hostname or "").lower()

    if parsed.scheme != "https":
        score += 2
        reasons.append("Does not use HTTPS (+2)")
    if re.fullmatch(r"\d{1,3}(\.\d{1,3}){3}", host):
        score += 4
        reasons.append("Uses a raw IP address instead of a domain (+4)")
    if host in SHORTENERS:
        score += 3
        reasons.append("Shortened link hides the real destination (+3)")
    if "xn--" in host:
        score += 4
        reasons.append("Punycode domain, possible lookalike characters (+4)")
    if "@" in url:
        score += 3
        reasons.append("Contains '@' which can disguise the real host (+3)")
    if host.endswith(RISKY_TLDS):
        score += 2
        reasons.append("Domain ends with a commonly abused extension (+2)")
    if host.count(".") >= 4:
        score += 2
        reasons.append("Too many subdomains (+2)")
    if len(url) > 75:
        score += 1
        reasons.append("Unusually long URL (+1)")

    found = [w for w in SUSPICIOUS_WORDS if w in url.lower()]
    if found:
        score += min(len(found), 3)
        reasons.append(f"Suspicious keywords: {', '.join(found)} (+{min(len(found), 3)})")

    return score, reasons


def verdict_for(score):
    if score >= 6:
        return "DANGEROUS"
    if score >= 3:
        return "SUSPICIOUS"
    return "SAFE"


# ---------- 3. Save results ----------
def save_local(record):
    history = []
    if os.path.exists(HISTORY_FILE):
        with open(HISTORY_FILE, encoding="utf-8") as f:
            try:
                history = json.load(f)
            except json.JSONDecodeError:
                history = []  # treat corrupted / empty file as empty history
    history.append(record)
    with open(HISTORY_FILE, "w", encoding="utf-8") as f:
        json.dump(history, f, indent=2)


def save_to_ibm_cloud(record):
    """Upload the scan result as a JSON file to IBM Cloud Object Storage.

    Needs these environment variables (from your IBM Cloud COS service):
        COS_API_KEY, COS_INSTANCE_CRN, COS_ENDPOINT, COS_BUCKET
    """
    try:
        import ibm_boto3
        from ibm_botocore.client import Config
    except ImportError:
        print("[cloud] Run: pip install ibm-cos-sdk")
        return False

    needed = ["COS_API_KEY", "COS_INSTANCE_CRN", "COS_ENDPOINT", "COS_BUCKET"]
    missing = [v for v in needed if not os.getenv(v)]
    if missing:
        print(f"[cloud] Missing environment variables: {', '.join(missing)}")
        return False

    try:
        cos = ibm_boto3.client(
            "s3",
            ibm_api_key_id=os.environ["COS_API_KEY"],
            ibm_service_instance_id=os.environ["COS_INSTANCE_CRN"],
            config=Config(signature_version="oauth"),
            endpoint_url=os.environ["COS_ENDPOINT"],
        )
        key = f"scan_{datetime.now(timezone.utc).strftime('%Y%m%d_%H%M%S')}.json"
        cos.put_object(
            Bucket=os.environ["COS_BUCKET"],
            Key=key,
            Body=json.dumps(record, indent=2).encode("utf-8"),
        )
        print(f"[cloud] Saved to IBM Cloud Object Storage as {key}")
        return True
    except Exception as e:  # keep the tool working even if the cloud fails
        print(f"[cloud] Upload failed: {e}")
        return False


# ---------- 4. CLI ----------
def show_history():
    if not os.path.exists(HISTORY_FILE):
        print("No scans yet.")
        return
    with open(HISTORY_FILE, encoding="utf-8") as f:
        try:
            records = json.load(f)
        except json.JSONDecodeError:
            print("History file is corrupted. Delete scan_history.json to reset.")
            return
    for r in records:
        print(f"{r['time']}  {r['verdict']:<10} score={r['score']}  {r['url']}")


def main():
    parser = argparse.ArgumentParser(description="QR Code Safety Checker")
    parser.add_argument("image", nargs="?", help="Path to a QR code image")
    parser.add_argument("--cloud", action="store_true", help="Also save result to IBM Cloud")
    parser.add_argument("--history", action="store_true", help="Show local scan history")
    args = parser.parse_args()

    if args.history:
        show_history()
        return
    if not args.image:
        parser.print_help()
        sys.exit(1)

    try:
        url = decode_qr(args.image)
    except FileNotFoundError as e:
        print(f"Error: {e}")
        sys.exit(1)

    if not url:
        print("Could not find a readable QR code in that image.")
        sys.exit(1)

    score, reasons = analyze_url(url)
    verdict = verdict_for(score)

    print("=" * 50)
    print(f"URL      : {url}")
    print(f"Verdict  : {verdict}")
    print(f"Risk score: {score}")
    print("Reasons  :")
    for r in reasons or ["No risk indicators found"]:
        print(f"  - {r}")
    print("=" * 50)

    record = {
        "time": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "url": url,
        "score": score,
        "verdict": verdict,
        "reasons": reasons,
    }
    save_local(record)
    if args.cloud:
        save_to_ibm_cloud(record)


if __name__ == "__main__":
    main()
