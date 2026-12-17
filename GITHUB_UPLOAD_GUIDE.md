# Upload to GitHub (Step 5)

**Method 1: Website (easiest)**
1. Log in at github.com > click **+** > **New repository**.
2. Name: `qr-code-safety-checker`. Set Public. Click **Create repository**.
3. Click **uploading an existing file**, drag in everything from the project folder (not the zip itself).
4. Click **Commit changes**. Screenshot the repo page.

**Method 2: Git commands**
```
git init
git add .
git commit -m "QR Code Safety Checker"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/qr-code-safety-checker.git
git push -u origin main
```
Do NOT upload your IBM API key. `.gitignore` already excludes `scan_history.json` and `.env` files.
