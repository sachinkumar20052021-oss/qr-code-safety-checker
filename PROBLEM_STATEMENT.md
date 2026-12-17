# Problem Statement

**Title:** QR Code Safety Checker: A Command-Line Quishing Detector

**Problem:** QR codes are now used everywhere (payments, menus, parking, posters), and attackers replace or overlay them with codes that lead to phishing pages or malware. Because a QR code hides its link, users cannot judge it before scanning. This is called "quishing".

**Proposed solution:** A Python command-line tool that decodes a QR code image, extracts the URL, and analyzes it for known risk indicators (no HTTPS, IP-based URLs, shorteners, punycode lookalikes, suspicious keywords, excessive subdomains or length). It returns a risk score with a SAFE / SUSPICIOUS / DANGEROUS verdict and the reasons. Results are stored in IBM Cloud Object Storage for record keeping.

**Objectives**
1. Decode QR images reliably from the command line.
2. Detect common phishing traits in the embedded URL.
3. Explain the verdict in plain language.
4. Store scan history in the cloud.

**Expected outcome:** Users can check a QR code in seconds before opening it, reducing the risk of phishing attacks.

**Scope:** Static URL analysis only. It does not visit the link or check live threat databases.
