"""
CloudStatic S3 - Local Python Flask Backend

Serves the static HTML5/CSS3/JS frontend locally for development and
demonstration, provides clean page routes, handles HTTP 404 errors,
and performs server-side validation for Contact Us form submissions.

IMPORTANT: Amazon S3 hosts only static files (the `frontend/` directory)
and cannot execute Python or Flask. Do not upload this `backend/` folder
expecting Amazon S3 to run it.
"""

from __future__ import annotations

import html
import json
import logging
import os
import re
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from flask import Flask, Response, jsonify, make_response, request, send_from_directory

BASE_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = BASE_DIR.parent
FRONTEND_DIR = PROJECT_ROOT / "frontend"
SUBMISSIONS_FILE = BASE_DIR / "submissions.json"

EMAIL_REGEX = re.compile(r"^[^\s@]+@[^\s@]+\.[^\s@]{2,}$")

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
)
logger = logging.getLogger("cloudstatic.backend")


def create_app() -> Flask:
    """Create and configure the Flask application instance."""
    app = Flask(
        __name__,
        static_folder=str(FRONTEND_DIR),
        static_url_path="",
    )

    @app.route("/", methods=["GET"])
    @app.route("/index.html", methods=["GET"])
    def home() -> Response:
        return send_from_directory(FRONTEND_DIR, "index.html")

    @app.route("/about", methods=["GET"])
    @app.route("/about.html", methods=["GET"])
    def about() -> Response:
        return send_from_directory(FRONTEND_DIR, "about.html")

    @app.route("/services", methods=["GET"])
    @app.route("/services.html", methods=["GET"])
    def services() -> Response:
        return send_from_directory(FRONTEND_DIR, "services.html")

    @app.route("/contact", methods=["GET", "POST"])
    @app.route("/contact.html", methods=["GET", "POST"])
    def contact() -> Response:
        if request.method == "GET":
            return send_from_directory(FRONTEND_DIR, "contact.html")

        # Handle standard HTML form POST (when JavaScript is disabled or tested via curl)
        form_data = {
            "name": request.form.get("name", ""),
            "email": request.form.get("email", ""),
            "subject": request.form.get("subject", ""),
            "message": request.form.get("message", ""),
        }
        cleaned, errors = validate_contact_data(form_data)

        if errors:
            error_items = "".join(
                f"<li><strong>{html.escape(field.title())}:</strong> {html.escape(msg)}</li>"
                for field, msg in errors.items()
            )
            banner_html = (
                '<div class="alert alert-error" role="alert">'
                "<strong>Validation failed:</strong>"
                f'<ul style="margin-top:0.5rem;padding-left:1.2rem;list-style:disc;">{error_items}</ul>'
                "</div>"
            )
            return render_contact_with_banner(banner_html, status_code=400)

        record = save_submission(cleaned)
        banner_html = (
            '<div class="alert alert-success" role="status">'
            f"Thank you, {html.escape(record['name'])}! Your message has been validated and recorded "
            f"(Reference ID: {html.escape(record['id'])})."
            "</div>"
        )
        return render_contact_with_banner(banner_html, status_code=200)

    @app.route("/api/contact", methods=["POST"])
    def api_contact() -> tuple[Response, int]:
        """JSON endpoint consumed by frontend/js/script.js."""
        payload = request.get_json(silent=True)
        if not isinstance(payload, dict):
            return (
                jsonify(
                    {
                        "success": False,
                        "message": "Invalid JSON request body.",
                        "errors": {},
                    }
                ),
                400,
            )

        cleaned, errors = validate_contact_data(payload)
        if errors:
            return (
                jsonify(
                    {
                        "success": False,
                        "message": "Please correct the highlighted validation errors.",
                        "errors": errors,
                    }
                ),
                400,
            )

        record = save_submission(cleaned)
        return (
            jsonify(
                {
                    "success": True,
                    "message": f"Thank you, {record['name']}! Your message has been validated by Flask and saved locally.",
                    "submission_id": record["id"],
                }
            ),
            200,
        )

    @app.route("/api/health", methods=["GET"])
    def health_check() -> tuple[Response, int]:
        """Simple health check endpoint for local testing."""
        return (
            jsonify(
                {
                    "status": "ok",
                    "service": "CloudStatic S3 Local Flask Backend",
                    "frontend_exists": FRONTEND_DIR.exists(),
                }
            ),
            200,
        )

    @app.route("/error.html", methods=["GET"])
    def error_preview() -> Response:
        """Direct preview route for the custom 404 page."""
        return make_response(send_from_directory(FRONTEND_DIR, "error.html"), 404)

    @app.errorhandler(404)
    def page_not_found(_error: Exception) -> Response:
        """Serve the custom 404 error page for unknown routes."""
        return make_response(send_from_directory(FRONTEND_DIR, "error.html"), 404)

    return app


def validate_contact_data(raw: dict[str, Any]) -> tuple[dict[str, str], dict[str, str]]:
    """
    Validate and sanitize contact form fields.

    Returns a tuple of (cleaned_data, validation_errors).
    """
    cleaned = {
        "name": str(raw.get("name", "")).strip(),
        "email": str(raw.get("email", "")).strip(),
        "subject": str(raw.get("subject", "")).strip(),
        "message": str(raw.get("message", "")).strip(),
    }
    errors: dict[str, str] = {}

    if len(cleaned["name"]) < 2:
        errors["name"] = "Full name must be at least 2 characters."
    elif len(cleaned["name"]) > 100:
        errors["name"] = "Full name must not exceed 100 characters."

    if not cleaned["email"]:
        errors["email"] = "Email address is required."
    elif len(cleaned["email"]) > 120 or not EMAIL_REGEX.match(cleaned["email"]):
        errors["email"] = "Please provide a valid email address."

    if len(cleaned["subject"]) < 3:
        errors["subject"] = "Subject must be at least 3 characters."
    elif len(cleaned["subject"]) > 150:
        errors["subject"] = "Subject must not exceed 150 characters."

    if len(cleaned["message"]) < 10:
        errors["message"] = "Message must be at least 10 characters."
    elif len(cleaned["message"]) > 2000:
        errors["message"] = "Message must not exceed 2000 characters."

    return cleaned, errors


def save_submission(cleaned: dict[str, str]) -> dict[str, str]:
    """Persist a validated contact submission to a local JSON file."""
    record = {
        "id": f"MSG-{uuid.uuid4().hex[:8].upper()}",
        "submitted_at": datetime.now(timezone.utc).isoformat(),
        "name": cleaned["name"],
        "email": cleaned["email"],
        "subject": cleaned["subject"],
        "message": cleaned["message"],
    }

    existing: list[dict[str, str]] = []
    if SUBMISSIONS_FILE.exists():
        try:
            loaded = json.loads(SUBMISSIONS_FILE.read_text(encoding="utf-8"))
            if isinstance(loaded, list):
                existing = loaded
        except (json.JSONDecodeError, OSError):
            existing = []

    existing.append(record)
    SUBMISSIONS_FILE.write_text(json.dumps(existing, indent=2), encoding="utf-8")
    logger.info("Recorded contact submission %s from %s", record["id"], record["email"])
    return record


def render_contact_with_banner(banner_html: str, status_code: int) -> Response:
    """Inject a server-rendered status banner into contact.html for non-JS POSTs."""
    contact_html = (FRONTEND_DIR / "contact.html").read_text(encoding="utf-8")
    rendered = contact_html.replace("<!-- FLASK_STATUS_BANNER -->", banner_html, 1)
    return make_response(rendered, status_code)


app = create_app()


if __name__ == "__main__":
    host = os.environ.get("FLASK_HOST", "127.0.0.1")
    port = int(os.environ.get("FLASK_PORT", "5000"))
    debug_mode = os.environ.get("FLASK_DEBUG", "false").lower() == "true"

    logger.info("Starting CloudStatic S3 local Flask server at http://%s:%s", host, port)
    app.run(host=host, port=port, debug=debug_mode)
