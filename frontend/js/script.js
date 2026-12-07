/**
 * CloudStatic S3 - Frontend JavaScript
 * Handles mobile navigation toggle, active footer year, and contact form
 * client-side + Flask backend integration (with graceful S3 static fallback).
 */

document.addEventListener("DOMContentLoaded", () => {
  initMobileNavigation();
  initFooterYear();
  initContactForm();
});

/**
 * Toggles the responsive mobile navigation menu.
 */
function initMobileNavigation() {
  const toggleBtn = document.getElementById("navToggle");
  const navMenu = document.getElementById("navMenu");

  if (!toggleBtn || !navMenu) return;

  toggleBtn.addEventListener("click", () => {
    const isOpen = navMenu.classList.toggle("open");
    toggleBtn.setAttribute("aria-expanded", String(isOpen));
  });

  // Close menu when a link is clicked on mobile
  navMenu.querySelectorAll("a").forEach((link) => {
    link.addEventListener("click", () => {
      navMenu.classList.remove("open");
      toggleBtn.setAttribute("aria-expanded", "false");
    });
  });
}

/**
 * Populates the copyright year automatically.
 */
function initFooterYear() {
  const yearEl = document.getElementById("currentYear");
  if (yearEl) {
    yearEl.textContent = String(new Date().getFullYear());
  }
}

/**
 * Validates and submits the Contact Us form.
 * - Runs client-side validation first for instant UX feedback.
 * - Sends JSON POST to Flask `/api/contact` when running under Flask.
 * - Falls back cleanly with an educational notice when hosted statically on Amazon S3.
 */
function initContactForm() {
  const form = document.getElementById("contactForm");
  if (!form) return;

  const statusBanner = document.getElementById("formStatusBanner");
  const submitBtn = document.getElementById("submitBtn");

  const fields = {
    name: document.getElementById("name"),
    email: document.getElementById("email"),
    subject: document.getElementById("subject"),
    message: document.getElementById("message"),
  };

  // Clear field errors on input
  Object.keys(fields).forEach((key) => {
    const input = fields[key];
    if (!input) return;
    input.addEventListener("input", () => {
      setFieldError(key, "");
    });
  });

  form.addEventListener("submit", async (event) => {
    event.preventDefault();
    clearAllErrors();
    hideBanner();

    const payload = {
      name: fields.name.value.trim(),
      email: fields.email.value.trim(),
      subject: fields.subject.value.trim(),
      message: fields.message.value.trim(),
    };

    const clientErrors = validateContactPayload(payload);
    if (Object.keys(clientErrors).length > 0) {
      Object.entries(clientErrors).forEach(([field, msg]) => {
        setFieldError(field, msg);
      });
      showBanner("error", "Please fix the highlighted fields before submitting.");
      return;
    }

    submitBtn.disabled = true;
    submitBtn.textContent = "Sending...";

    try {
      const response = await fetch("/api/contact", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
          Accept: "application/json",
        },
        body: JSON.stringify(payload),
      });

      const contentType = response.headers.get("content-type") || "";
      if (contentType.includes("application/json")) {
        const data = await response.json();

        if (response.ok && data.success) {
          showBanner(
            "success",
            `${data.message} (Reference ID: ${data.submission_id})`
          );
          form.reset();
        } else {
          if (data.errors) {
            Object.entries(data.errors).forEach(([field, msg]) => {
              setFieldError(field, msg);
            });
          }
          showBanner(
            "error",
            data.message || "Validation failed on the Flask server."
          );
        }
      } else {
        // Non-JSON 404/405 occurs on static hosts like Amazon S3 (no Python server)
        showStaticHostFallback(payload.name);
        form.reset();
      }
    } catch (_networkErr) {
      // File:// or static environment without backend
      showStaticHostFallback(payload.name);
      form.reset();
    } finally {
      submitBtn.disabled = false;
      submitBtn.textContent = "Send Message";
    }
  });

  function validateContactPayload({ name, email, subject, message }) {
    const errors = {};
    const emailPattern = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/;

    if (name.length < 2) {
      errors.name = "Please enter your full name (at least 2 characters).";
    }
    if (!emailPattern.test(email)) {
      errors.email = "Please enter a valid email address.";
    }
    if (subject.length < 3) {
      errors.subject = "Please enter a subject (at least 3 characters).";
    }
    if (message.length < 10) {
      errors.message = "Message must be at least 10 characters long.";
    }
    return errors;
  }

  function setFieldError(fieldName, errorMessage) {
    const input = fields[fieldName];
    const errorSpan = document.getElementById(`${fieldName}Error`);
    if (!input || !errorSpan) return;

    errorSpan.textContent = errorMessage;
    if (errorMessage) {
      input.classList.add("is-invalid");
      input.setAttribute("aria-invalid", "true");
    } else {
      input.classList.remove("is-invalid");
      input.removeAttribute("aria-invalid");
    }
  }

  function clearAllErrors() {
    Object.keys(fields).forEach((key) => setFieldError(key, ""));
  }

  function showBanner(type, text) {
    if (!statusBanner) return;
    statusBanner.className = `alert alert-${type}`;
    statusBanner.textContent = text;
    statusBanner.classList.remove("hidden");
  }

  function hideBanner() {
    if (!statusBanner) return;
    statusBanner.classList.add("hidden");
    statusBanner.textContent = "";
  }

  function showStaticHostFallback(senderName) {
    showBanner(
      "info",
      `Thank you, ${senderName}! Client-side validation passed. Because Amazon S3 hosts only static files (HTML/CSS/JS) and cannot execute Python/Flask, run the local Flask server (python backend/app.py) to test server-side processing, or connect AWS API Gateway + Lambda in production.`
    );
  }
}
