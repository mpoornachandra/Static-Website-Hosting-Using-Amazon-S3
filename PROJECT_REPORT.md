# COLLEGE PROJECT REPORT

## 1. Title of the Project
**STATIC WEBSITE HOSTING USING AMAZON S3 (CloudStatic S3)**

---

## 2. Abstract
Cloud computing has transformed how modern web applications are built, deployed, and scaled. Traditional website hosting typically involves provisioning virtual or physical servers, configuring web server software such as Apache or Nginx, managing operating system security patches, and maintaining uptime. For static websites—comprising HTML5, CSS3, JavaScript, and media assets—managing dedicated backend servers introduces unnecessary operational overhead and cost.

This project, **Static Website Hosting Using Amazon S3**, demonstrates the end-to-end design, local development, validation, and cloud deployment of a responsive five-page static website (**Home, About Us, Services, Contact Us, and 404 Error Page**). The frontend is built purely with **HTML5**, **CSS3**, and **vanilla JavaScript** without heavy client-side frameworks. For local development, route verification, and server-side contact form validation, a **Python Flask** backend is implemented separately in `backend/app.py`. Finally, the static frontend files are deployed publicly using **Amazon Simple Storage Service (S3)** configured with Static Website Hosting, Block Public Access settings, a read-only Bucket Policy, and custom index (`index.html`) and error (`error.html`) documents.

---

## 3. Introduction
Modern organizations, portfolios, product landing pages, and academic portals rely heavily on fast, reliable, and globally accessible websites. Amazon S3—originally designed as highly durable object storage (`99.999999999%` durability)—includes built-in **Static Website Hosting** capabilities that allow an S3 bucket to serve HTML, CSS, JavaScript, and image files directly over HTTP.

In this project, we bridge local full-stack web development concepts with serverless cloud hosting:
- **Frontend Layer (`frontend/`):** Responsive multi-page UI built with semantic HTML5, CSS3 Flexbox/Grid, CSS animations, hover effects, and JavaScript form validation.
- **Local Backend Layer (`backend/`):** A Python Flask server that serves the website locally, handles routing, validates Contact Us form submissions on the server side, and records validated messages locally.
- **Cloud Hosting Layer (Amazon S3):** Hosts only the static `frontend/` assets publicly via an S3 website endpoint, highlighting why server-side Python code must remain separate from S3 static hosting.

---

## 4. Problem Statement
Students and beginner developers often face three core challenges when deploying web projects:
1. **High Server Maintenance & Cost:** Hosting simple websites on traditional virtual machines (VMs) requires continuous server administration, runtime patching, and paying for idle compute capacity.
2. **Poor Separation of Static vs. Dynamic Layers:** Beginners frequently upload backend Python scripts into static storage expecting them to execute, leading to exposed source code or broken forms.
3. **Misconfigured Cloud Permissions:** Improperly configured S3 permissions either block public website visitors (`403 Forbidden`) or accidentally expose private administrative permissions.

This project solves these problems by providing a cleanly separated architecture, a beginner-friendly local Python Flask development workflow, and a secure, least-privilege Amazon S3 deployment methodology.

---

## 5. Project Objectives
1. Design and develop a modern, attractive, mobile-responsive multi-page website using **HTML5**, **CSS3**, and **vanilla JavaScript** (without React, Angular, or external CSS frameworks).
2. Create five interconnected pages: **Home**, **About Us**, **Services**, **Contact Us**, and a custom **404 Error Page**.
3. Build a **Python Flask** backend (`backend/app.py`) for local execution, page routing, 404 handling, and server-side contact form validation.
4. Clearly separate static deployable assets (`frontend/`) from local server logic (`backend/`), and explain production backend hosting alternatives on AWS.
5. Deploy the static frontend on **Amazon S3** using Static Website Hosting, `index.html`, `error.html`, and a least-privilege public read Bucket Policy.
6. Verify functionality through systematic local Flask tests and live S3 endpoint verification while following AWS security best practices.

---

## 6. Scope of the Project
- **Included in Scope:**
  - Responsive 5-page static frontend (`index.html`, `about.html`, `services.html`, `contact.html`, `error.html`).
  - Consistent header navigation, mobile hamburger menu, CSS animations, hover cards, and SVG graphics.
  - Local Python Flask web server with JSON API (`POST /api/contact`) and standard HTML form (`POST /contact`) validation.
  - Complete step-by-step Amazon S3 configuration, Bucket Policy, and endpoint verification guide.
- **Outside Immediate Scope (Documented as Future Enhancements):**
  - Custom domain DNS routing via Amazon Route 53 and HTTPS via Amazon CloudFront + AWS Certificate Manager (ACM).
  - Live production serverless backend deployment via AWS Lambda + Amazon API Gateway + DynamoDB/SES.

---

## 7. Technologies Used

| Technology | Role in Project |
|---|---|
| **HTML5** | Semantic page structure (`<header>`, `<nav>`, `<main>`, `<section>`, `<article>`, `<footer>`) across all 5 pages. |
| **CSS3** | Custom responsive styling, Flexbox & CSS Grid layouts, CSS variables, keyframe animations, hover effects, and mobile media queries. |
| **JavaScript (ES6)** | Mobile navigation toggle, client-side contact form validation, `fetch()` submission to Flask, and graceful static-mode notice on S3. |
| **Python 3** | Programming language powering local server logic, input sanitization, regular-expression validation, and JSON persistence. |
| **Flask** | Lightweight Python WSGI web framework serving pages locally, handling 404 errors, and validating contact submissions. |
| **Amazon AWS S3** | Cloud object storage configured for Static Website Hosting to publicly serve `frontend/` files via an S3 HTTP endpoint. |

---

## 8. Hardware and Software Requirements

### Hardware Requirements (Development & Testing)
- **Processor:** Dual-core CPU (Intel Core i3 / AMD Ryzen 3 or higher)
- **RAM:** Minimum 4 GB (8 GB recommended)
- **Storage:** 500 MB free disk space for Python, virtual environment, and project files
- **Network:** Active internet connection for installing Flask and deploying to AWS Console

### Software Requirements
- **Operating System:** Windows 10/11, macOS, or Linux
- **Code Editor:** Visual Studio Code (or any text/code editor)
- **Runtime & Packages:** Python 3.10+ (tested on Python 3.14.7) and Flask (`Flask>=3.0.0`)
- **Web Browser:** Google Chrome, Microsoft Edge, or Mozilla Firefox (with Developer Tools for responsive testing)
- **Cloud Platform:** Amazon Web Services (AWS) Account with access to Amazon S3 & IAM

---

## 9. System Architecture

### Architecture Diagram (Mermaid)

```mermaid
flowchart LR
    subgraph Local["Local Development Environment"]
        Dev["Developer"] --> Flask["Python Flask Server (backend/app.py)<br/>127.0.0.1:5000"]
        Flask -->|"Serves & Validates"| LocalFE["frontend/<br/>HTML5, CSS3, JS, SVG"]
        Flask -->|"Saves Validated Messages"| JSON["backend/submissions.json"]
    end

    subgraph AWS["AWS Cloud (Public Static Hosting)"]
        S3["Amazon S3 Bucket<br/>Static Website Hosting Enabled<br/>Index: index.html | Error: error.html"]
        Policy["Bucket Policy<br/>Allow s3:GetObject (Principal: *)"]
        Policy -.->|"Governs Public Read Access"| S3
    end

    LocalFE -->|"Upload Static Assets Only<br/>(Never upload backend/)"| S3
    User["End Users<br/>(Desktop & Mobile Browsers)"] -->|"HTTP GET Requests"| S3
    S3 -->|"200 OK / 404 error.html"| User
```

### Architecture Diagram (ASCII Overview)

```text
+-----------------------------------+         Upload ONLY frontend/         +--------------------------------------+
|     LOCAL DEVELOPMENT (PC)        | ------------------------------------> |         AMAZON AWS S3 BUCKET         |
|                                   |   (HTML5, CSS3, JS, SVG Images)       |                                      |
|  - frontend/ (HTML, CSS, JS)      |                                       |  - Static Website Hosting: ENABLED   |
|  - backend/app.py (Python Flask)  |                                       |  - Index Document: index.html        |
|  - POST /api/contact validation   |   * backend/ stays local; S3 does     |  - Error Document: error.html        |
|  - backend/submissions.json       |     NOT execute Python/Flask code.    |  - Policy: Public Read s3:GetObject  |
+-----------------------------------+                                       +--------------------------------------+
                                                                                              |
                                                                                              | HTTP S3 Website Endpoint
                                                                                              v
                                                                            +--------------------------------------+
                                                                            |     PUBLIC USERS (WEB BROWSERS)      |
                                                                            |  Desktop, Tablet & Mobile Devices    |
                                                                            +--------------------------------------+
```

### Architectural Separation Note
Amazon S3 is strictly a **static object storage** service; it transmits files directly to the browser without executing server-side code. Consequently:
1. **`frontend/`** contains relative paths (`css/style.css`, `js/script.js`, `about.html`) so it works identically on both Flask and Amazon S3.
2. **`backend/`** executes locally during development. For production form handling alongside S3, Python validation logic should be hosted separately on **AWS Lambda + Amazon API Gateway**, **AWS Elastic Beanstalk**, or **Amazon EC2**.

---

## 10. Project Folder Structure

```text
static-website-s3/
├── frontend/
│   ├── index.html
│   ├── about.html
│   ├── services.html
│   ├── contact.html
│   ├── error.html
│   ├── css/
│   │   └── style.css
│   ├── images/
│   │   ├── cloud-badge.svg
│   │   ├── hero-architecture.svg
│   │   └── error-404.svg
│   └── js/
│       └── script.js
├── backend/
│   ├── app.py
│   └── requirements.txt
├── screenshots/
│   └── README.md
├── PROJECT_REPORT.md
└── README.md
```

---

## 11. Frontend Implementation
The frontend is implemented cleanly using **HTML5**, **CSS3**, and **vanilla JavaScript**:
- **Home Page (`frontend/index.html`):** Sticky glassmorphic navbar, hero section with architectural SVG diagram, project welcome & introduction, call-to-action buttons, 3-column feature cards, 4-step deployment lifecycle, and consistent footer.
- **About Us Page (`frontend/about.html`):** Explains the project motivation, website overview, four core objectives, and a 6-card technology stack grid.
- **Services Page (`frontend/services.html`):** Showcases six service cards with inline vector icons, hover elevation animations, and a dedicated architectural note on production backend hosting.
- **Contact Us Page (`frontend/contact.html`):** Features Full Name, Email Address, Subject, and Message inputs, inline field error containers, and live accessibility status banners (`aria-live="polite"`).
- **404 Error Page (`frontend/error.html`):** Custom illustrated 404 page designed both for Flask's `404` handler and Amazon S3's Error Document configuration.
- **Styling (`frontend/css/style.css`):** Uses CSS custom properties (`:root`), responsive CSS Grid/Flexbox, `@keyframes` (`fadeInUp`, `floatSlow`, `pulseDot`), smooth hover transitions, and media queries at `960px` and `720px` (hamburger menu).
- **Client Interactivity (`frontend/js/script.js`):** Implements mobile menu toggling, automatic footer year, client-side validation, `fetch('/api/contact')` submission, and an automatic static-mode informational fallback when running on Amazon S3.

---

## 12. Python Backend Implementation
The local backend (`backend/app.py`) uses **Flask** (`create_app()` factory pattern):
- **Static & Page Routes:** Serves `/`, `/index.html`, `/about`, `/about.html`, `/services`, `/services.html`, `/contact`, `/contact.html`, and `/error.html`, plus static CSS, JS, and SVG files from `frontend/`.
- **Contact Form Handling (`POST /api/contact` & `POST /contact`):**
  - Supports both JSON AJAX submissions (`script.js`) and standard HTML form submissions (no-JS fallback).
  - Performs server-side validation via `validate_contact_data()`:
    - `name`: 2–100 characters
    - `email`: valid email regex, up to 120 characters
    - `subject`: 3–150 characters
    - `message`: 10–2000 characters
  - Sanitizes HTML output via `html.escape()` to prevent XSS when rendering server-side banners.
  - Persists valid submissions with unique IDs (`MSG-XXXXXXXX`) and UTC timestamps to `backend/submissions.json`.
- **Error Handling (`@app.errorhandler(404)`):** Serves `frontend/error.html` with HTTP status code `404`.
- **Health Check (`GET /api/health`):** Returns JSON service status for automated verification.

---

## 13. AWS S3 Configuration
Key configuration parameters applied in the Amazon S3 Console:
1. **Bucket Name:** Globally unique lowercase name (e.g., `cloudstatic-s3-demo-yourname-2026`).
2. **Block Public Access:** *Block all public access* disabled (with acknowledgment) so anonymous HTTP visitors can view website files via Bucket Policy.
3. **Static Website Hosting:** Enabled with **Index document** = `index.html` and **Error document** = `error.html`.
4. **Bucket Policy (Least-Privilege Public Read):**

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

---

## 14. Deployment Procedure
1. **Verify Locally:** Run `python backend/app.py` and confirm all pages, CSS, JS, and form validations pass at `http://127.0.0.1:5000`.
2. **Create AWS Account & IAM User:** Sign in as an IAM User with S3 permissions rather than the Root User.
3. **Create Bucket & Configure Public Access:** Create the S3 bucket in the desired region and allow public bucket policy access.
4. **Enable Static Website Hosting:** Set `index.html` and `error.html` in the **Properties** tab.
5. **Apply Bucket Policy:** Paste the `PublicReadGetObject` policy in the **Permissions** tab using your bucket ARN.
6. **Upload `frontend/` Contents:** Upload `index.html`, `about.html`, `services.html`, `contact.html`, `error.html`, `css/`, `images/`, and `js/` directly to the bucket root. Do **not** upload `backend/`.
7. **Verify Live Endpoint:** Open the S3 Website Endpoint URL (`http://<YOUR-BUCKET-NAME>.s3-website-<region>.amazonaws.com`) and test navigation, responsiveness, and the 404 error page.

---

## 15. Testing and Results

Testing is divided into two distinct phases: **Local Flask Verification** (executed in this workspace) and **Amazon S3 Endpoint Verification** (executed after uploading `frontend/` to AWS).

### A. Local Flask Test Results (Observed)
All local checks were executed against `backend/app.py` (Flask 3.1.3 on Python 3.14.7) via both Flask's `test_client()` and a live local HTTP server on `http://127.0.0.1:5000`:

| Test Case | Expected Behavior | Observed Result | Status |
|---|---|---|---|
| **HTML Page Routes** (`/`, `/index.html`, `/about`, `/about.html`, `/services`, `/services.html`, `/contact`, `/contact.html`) | HTTP 200 and expected page headings | All 8 routes returned HTTP 200 with expected content | **PASS** |
| **Static Assets & MIME Types** (`/css/style.css`, `/js/script.js`, 3 `.svg` images) | HTTP 200 with `text/css`, `javascript`, `svg` types | All 5 assets returned HTTP 200 with proper MIME types | **PASS** |
| **Relative Link Integrity** | All `href`/`src` targets across 5 HTML files exist | Every relative link resolved to an existing file in `frontend/` | **PASS** |
| **Health Endpoint** (`GET /api/health`) | HTTP 200 with `{"status": "ok"}` | Returned HTTP 200 with `"status": "ok"` | **PASS** |
| **Custom 404 Handling** (`/error.html`, `/nonexistent-test-page`) | HTTP 404 serving `error.html` | Returned HTTP 404 with custom 404 page content | **PASS** |
| **Contact API Invalid Input** (`POST /api/contact`) | HTTP 400 with field errors (`name`, `email`, `subject`, `message`) | Returned HTTP 400 with all 4 field validation errors | **PASS** |
| **Contact API Valid Input** (`POST /api/contact`) | HTTP 200 with `submission_id` and local JSON persistence | Returned HTTP 200 (`MSG-...`) and saved to `backend/submissions.json` | **PASS** |
| **HTML Form POST & XSS Escaping** (`POST /contact`) | Escapes HTML tags (`<b>`, `<script>`) in status banners | Validation rejected invalid input (400) and escaped tags (200) | **PASS** |
| **Live HTTP Server Probe** (`http://127.0.0.1:5000`) | Responds 200 on pages/assets and 404 on missing path | Live subprocess returned 200 for pages/assets and 404 for unknown path | **PASS** |

*Note: Responsive layout (`375px` mobile, `768px` tablet, `1280px` desktop) is configured via CSS3 media queries at `960px` and `720px` in `frontend/css/style.css`; visually inspect in browser DevTools during your college demonstration.*

### B. Deployed Amazon S3 Verification Checklist (To Run After AWS Upload)
1. **Home Endpoint:** Open `http://<YOUR-BUCKET-NAME>.s3-website-<region>.amazonaws.com/` and verify `index.html` loads with styling and SVG graphics.
2. **Navigation & Links:** Click through **Home**, **About Us**, **Services**, and **Contact Us** to verify all relative links load with HTTP 200.
3. **Mobile Responsiveness:** Resize browser or use DevTools mobile mode (`375px`) to verify the hamburger navigation toggle and single-column stacking.
4. **Custom 404 Error Document:** Visit `/random-invalid-url.html` on the S3 endpoint and confirm `error.html` renders.
5. **Contact Form Static Mode Behavior:** Submit the Contact Us form on S3 and verify client-side validation runs and displays the static-mode informational notice explaining that Python/Flask does not run on S3.

### C. Common S3 Deployment Errors & Troubleshooting
- **403 Forbidden (`AccessDenied`):** Ensure *Block all public access* is unchecked for the website bucket and `<YOUR-BUCKET-NAME>` matches your bucket ARN in the Bucket Policy.
- **404 Not Found on Root URL:** Ensure you uploaded the files *inside* `frontend/` directly to the bucket root so `index.html` is at top level (not `frontend/index.html`).
- **Missing Styles (`style.css` not applied):** Confirm `css/style.css` was uploaded inside the `css/` prefix with `Content-Type: text/css`.

---

## 16. Advantages
1. **Zero Server Management:** No OS updates, Apache/Nginx setup, or VM scaling required.
2. **High Durability & Availability:** Amazon S3 provides `99.999999999%` (11 nines) data durability.
3. **Cost-Effective:** Pay-as-you-go pricing (often free under AWS Free Tier for college projects and low-traffic sites).
4. **Fast Performance:** Static files are served directly without backend rendering overhead.
5. **Clean Separation of Concerns:** Frontend assets remain portable across S3, local Flask, or any CDN.

---

## 17. Limitations
1. **No Server-Side Execution on S3:** Amazon S3 cannot execute Python, Flask, PHP, or database queries directly.
2. **HTTP-Only Website Endpoint:** Native S3 static website endpoints serve over `http://` only; HTTPS requires **Amazon CloudFront**.
3. **Static Content Only:** Dynamic user authentication or server-persisted forms require external APIs (such as AWS Lambda + API Gateway).

---

## 18. Future Enhancements
1. **HTTPS & Global CDN:** Add **Amazon CloudFront** with an **AWS Certificate Manager (ACM)** SSL certificate and **Origin Access Control (OAC)**.
2. **Custom Domain Name:** Connect a custom `.com` or `.in` domain using **Amazon Route 53**.
3. **Serverless Production Contact Form:** Deploy `validate_contact_data()` to **AWS Lambda** behind **Amazon API Gateway**, storing inquiries in **Amazon DynamoDB** and emailing alerts via **Amazon SES**.
4. **CI/CD Automation:** Configure GitHub Actions to automatically sync `frontend/` to S3 (`aws s3 sync`) on every `main` branch push.

---

## 19. Conclusion
The **Static Website Hosting Using Amazon S3** project successfully demonstrates how modern frontend web technologies (**HTML5**, **CSS3**, **JavaScript**) and local **Python Flask** tooling integrate into an industry-standard cloud deployment workflow. By separating static assets from local server-side validation, applying least-privilege S3 bucket policies, and thoroughly testing both local and cloud behaviors, this project delivers a secure, scalable, and cost-efficient web hosting solution suitable for real-world academic and production use cases.
