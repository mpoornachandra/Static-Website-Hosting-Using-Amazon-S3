# Static Website Hosting Using Amazon S3 (CloudStatic S3)

A complete college project demonstrating how to build a responsive multi-page website using **HTML5**, **CSS3**, **JavaScript**, and a local **Python Flask** backend, and how to deploy the static frontend publicly on **Amazon Web Services (AWS) S3**.

---

## 1. Important Architecture Note (Static S3 vs. Python Flask)

**Amazon S3 Static Website Hosting cannot execute Python, Flask, or server-side code.**

Therefore, this project is intentionally separated into two parts:
1. **`frontend/`** — Pure static files (`HTML5`, `CSS3`, `JavaScript`, `SVG` images). **Only these files** are uploaded to your Amazon S3 bucket.
2. **`backend/`** — Python Flask application (`app.py`). Runs **locally** on your computer (`http://127.0.0.1:5000`) for development, route testing, and demonstrating server-side Contact Form validation.

### How to Host Backend Logic in Production (If Needed)
If you want the Contact Us form to store messages or send emails in a live production environment alongside your S3 website:
- **Serverless Option (Recommended):** Deploy the Python validation/email logic as an **AWS Lambda** function exposed via **Amazon API Gateway** (with CORS enabled), and store submissions in **Amazon DynamoDB** or send notifications with **Amazon SES**.
- **PaaS / VM Option:** Host the Flask app separately on **AWS Elastic Beanstalk**, **AWS App Runner**, or an **Amazon EC2** instance, and update `fetch('/api/contact')` in `frontend/js/script.js` to call that API URL.

---

## 2. Project Folder Structure

```text
static-website-s3/
├── frontend/
│   ├── index.html          # Home page (Navbar, Hero, Features, Workflow, Footer)
│   ├── about.html          # About Us (Intro, Objectives, Tech Stack)
│   ├── services.html       # Services (Feature cards with SVG icons & hover effects)
│   ├── contact.html        # Contact Us (Validated form for local Flask & S3 static notice)
│   ├── error.html          # Custom 404 Error Document
│   ├── css/
│   │   └── style.css       # Responsive CSS3, Flexbox/Grid, animations, no frameworks
│   ├── images/
│   │   ├── cloud-badge.svg
│   │   ├── hero-architecture.svg
│   │   └── error-404.svg
│   └── js/
│       └── script.js       # Mobile menu, client-side validation & Flask API call
├── backend/
│   ├── app.py              # Local Python Flask server, routes, validation, 404 handler
│   └── requirements.txt    # Flask dependency
├── screenshots/
│   └── README.md           # Guide for demonstration screenshots
├── PROJECT_REPORT.md       # Complete College Project Report (all sections + diagrams)
└── README.md               # Setup, AWS S3 deployment, testing & security guide
```

---

## 3. Running Locally with Python & Flask (Step-by-Step for Beginners)

### Step 1: Verify Python Installation
Open PowerShell / Terminal and check Python 3:
```powershell
python --version
```

### Step 2: Create and Activate a Virtual Environment
Navigate into the `static-website-s3` folder:
```powershell
cd static-website-s3
python -m venv .venv
```
Activate it on Windows PowerShell:
```powershell
.\.venv\Scripts\Activate.ps1
```
*(On macOS/Linux, run `source .venv/bin/activate`.)*

### Step 3: Install Flask
```powershell
pip install -r backend/requirements.txt
```

### Step 4: Start the Local Flask Server
```powershell
python backend/app.py
```
Open your browser and visit:
- Home: `http://127.0.0.1:5000/`
- About Us: `http://127.0.0.1:5000/about.html`
- Services: `http://127.0.0.1:5000/services.html`
- Contact Us: `http://127.0.0.1:5000/contact.html`
- Custom 404 Test: `http://127.0.0.1:5000/non-existent-page`

Valid Contact Us submissions are validated on both client and server and saved locally to `backend/submissions.json`.

---

## 4. Step-by-Step Amazon S3 Deployment Guide

Follow these steps to host the `frontend/` website publicly on AWS S3:

### Step 1: Create an AWS Account
1. Go to [https://aws.amazon.com](https://aws.amazon.com) and click **Create an AWS Account**.
2. Complete email verification, password setup, contact details, and billing verification (Amazon S3 includes a Free Tier for new accounts, e.g., 5 GB Standard storage and 20,000 GET requests/month for the first 12 months).
3. **Security Tip:** Create an **IAM User** with Administrator or S3 permissions for daily work instead of using the AWS Root User.

### Step 2: Open AWS Management Console & Navigate to Amazon S3
1. Sign in to the AWS Management Console.
2. In the top search bar, type **S3** and select **S3 (Scalable Storage in the Cloud)**.

### Step 3: Create an S3 Bucket
1. Click **Create bucket**.
2. Enter a **globally unique Bucket name** (lowercase letters, numbers, and hyphens only), for example:
   `cloudstatic-s3-demo-yourname-2026`
3. Select your nearest **AWS Region** (e.g., `ap-south-1` Mumbai or `us-east-1` N. Virginia).
4. Leave **Object Ownership** at the default (**ACLs disabled (recommended)**).

### Step 4: Configure Block Public Access Settings
Because this bucket hosts a public website:
1. Under **Block Public Access settings for this bucket**, **uncheck** *Block all public access*.
2. Keep **Block public access to buckets and objects granted through new access control lists (ACLs)** checked if desired, or uncheck **Block all public access** and acknowledge the warning checkbox: *"I acknowledge that the current settings might result in this bucket and the objects within becoming public."*
3. Click **Create bucket**.

### Step 5: Enable Static Website Hosting
1. Click on your newly created bucket name.
2. Open the **Properties** tab.
3. Scroll down to the **Static website hosting** card and click **Edit**.
4. Select **Enable**.
5. Hosting type: **Host a static website**.
6. **Index document**: `index.html`
7. **Error document**: `error.html`
8. Click **Save changes**.
9. Note the **Bucket website endpoint** URL shown at the bottom of the **Properties** tab (for example: `http://<YOUR-BUCKET-NAME>.s3-website-<region>.amazonaws.com`).

### Step 6: Configure the Bucket Policy (Public Read-Only Access)
1. Go to the **Permissions** tab of your bucket.
2. Scroll to **Bucket policy** and click **Edit**.
3. Paste the exact policy below, replacing `<YOUR-BUCKET-NAME>` with your actual bucket name:

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "PublicReadGetObject",
      "Effect": "Allow",
      "Principal": "*",
      "Action": "s3:GetObject",
      "Resource": "arn:aws:s3:::<YOUR-BUCKET-NAME>/*"
    }
  ]
}
```
4. Click **Save changes**.

### Step 7: Upload the Frontend Files
1. Go to the **Objects** tab and click **Upload**.
2. Upload the **contents inside** `frontend/` (NOT the `frontend/` folder itself, and **NOT** the `backend/` folder):
   - `index.html`
   - `about.html`
   - `services.html`
   - `contact.html`
   - `error.html`
   - `css/` folder (`style.css`)
   - `images/` folder (`cloud-badge.svg`, `hero-architecture.svg`, `error-404.svg`)
   - `js/` folder (`script.js`)
3. Click **Upload** and wait for **Upload succeeded**.

### Step 8: Access and Verify the Live Website
1. Open the **Bucket website endpoint** from **Properties -> Static website hosting** in your browser (note: S3 website endpoints use `http://`, not `https://`, unless fronted by CloudFront).
2. Verify all pages (`index.html`, `about.html`, `services.html`, `contact.html`).
3. Test the 404 page by appending `/missing-page.html` to the endpoint URL.

---

## 5. Testing: Local Flask vs. Deployed Amazon S3

| Test Case | Local Flask Testing (`http://127.0.0.1:5000`) | Deployed S3 Testing (`http://<bucket>.s3-website-...`) |
|---|---|---|
| **HTML Pages Load** | Served by Flask routes (`/`, `/about.html`, etc.) | Served directly as S3 objects (`index.html` default) |
| **CSS & Images** | Served via Flask `static_folder` | Served from `css/` and `images/` prefixes in S3 |
| **Mobile Responsiveness** | Tested via Browser DevTools (`375px`, `768px`, `1280px`) | Same static HTML/CSS behavior across devices |
| **Contact Form** | JS validation + **Flask server-side validation** (`POST /api/contact`) + saved to `backend/submissions.json` | JS client-side validation runs; displays clear notice that S3 is static and needs API Gateway + Lambda for server processing |
| **404 Error Page** | Handled by `@app.errorhandler(404)` returning `error.html` with HTTP 404 | Handled by S3 **Error document** (`error.html`) on missing keys |

### Common S3 Deployment Errors & Troubleshooting
1. **403 Forbidden (`AccessDenied`):**
   - *Cause:* Block Public Access is still enabled, or the Bucket Policy is missing / has the wrong `<YOUR-BUCKET-NAME>`.
   - *Fix:* Uncheck *Block all public access* in Permissions and verify `arn:aws:s3:::<YOUR-BUCKET-NAME>/*` in the policy.
2. **404 Not Found on Home URL (`NoSuchKey`):**
   - *Cause:* Files were uploaded inside a nested `frontend/` folder instead of the bucket root.
   - *Fix:* Ensure `index.html` is at the top level of the bucket (`s3://bucket/index.html`).
3. **Unstyled Page (CSS Not Applying):**
   - *Cause:* `css/style.css` is missing or uploaded with wrong `Content-Type` metadata.
   - *Fix:* Confirm `css/style.css` exists in S3 and its object metadata **Content-Type** is `text/css`.
4. **Contact Form Shows Info Notice on S3:**
   - *Cause:* Expected behavior—S3 cannot run Python/Flask. Use local Flask for backend demos or deploy an AWS Lambda + API Gateway endpoint.

---

## 6. Security Best Practices

1. **Least-Privilege Bucket Policy:** Only allow `s3:GetObject` publicly so visitors can read website files without listing, overwriting, or deleting objects (`s3:PutObject`, `s3:DeleteObject`).
2. **Block Public Access Configuration:** Keep ACL-based public access blocked and manage public access strictly through a single auditable Bucket Policy.
3. **IAM Users & Roles:** Never use the AWS Root Account for routine uploads. Create a dedicated IAM user (with MFA enabled) or IAM Role scoped only to your project bucket.
4. **Never Expose AWS Credentials in Frontend Code:** Anything inside `frontend/` (HTML, CSS, JS) is downloaded by every visitor's browser. Never place `AWS_ACCESS_KEY_ID` or `AWS_SECRET_ACCESS_KEY` in JavaScript or HTML files.
5. **HTTPS & Security Headers (Production):** Native S3 website endpoints support HTTP only. For HTTPS encryption and security headers, place **Amazon CloudFront** with an SSL/TLS certificate (ACM) in front of S3 using Origin Access Control (OAC).
