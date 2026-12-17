# Submission Checklist and Screenshots Needed

Put your screenshots in the `screenshots_here/` folder.

- [ ] 1. Problem statement (PROBLEM_STATEMENT.md) ready
- [ ] 2. Generative AI used: screenshot of your prompt + the AI's code response (ChatGPT / Claude / Gemini)
- [ ] 3. IBM Bob: screenshot of code open in IBM Bob
- [ ] 4. IBM Bob: screenshot of a debugging/fixing step and a successful run (SAFE, SUSPICIOUS, DANGEROUS outputs)
- [ ] 5. IBM Cloud: screenshot of the Object Storage instance and bucket
- [ ] 6. IBM Cloud: screenshot of the uploaded scan JSON file in the bucket
- [ ] 7. GitHub: screenshot of the repository with all files
- [ ] 8. PPT (QR_Safety_Checker_Presentation.pptx): add your screenshots and your name/ID on slides marked
- [ ] 9. Submit GitHub link + PPT

## Suggested AI prompt (for the Generative AI step)
"Write a Python command-line tool that decodes a QR code image using OpenCV, analyzes the URL for phishing indicators (no HTTPS, IP address, URL shorteners, punycode, suspicious keywords, many subdomains, long URL), prints a risk score and SAFE/SUSPICIOUS/DANGEROUS verdict with reasons, and saves each result to IBM Cloud Object Storage."
