"""
AI-Based Skin Analysis and Personalized Cosmetic Recommendation System
Main Flask application.

Run with:  python app.py
Then open: http://127.0.0.1:5000
"""

import os
import uuid
from datetime import datetime

from flask import (
    Flask, render_template, request, redirect,
    url_for, flash, send_from_directory, session
)
from werkzeug.utils import secure_filename

from utils.validation import validate_image
from utils.face_detection import detect_and_crop_face
from utils.preprocessing import preprocess_face
from utils.skin_analysis import analyze_skin
from utils.scoring import compute_score
from utils.recommendation import get_recommendations
from utils.report import generate_pdf_report

# --------------------------------------------------------------------------
# App configuration
# --------------------------------------------------------------------------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "dev-secret-key-change-in-production")

app.config["UPLOAD_FOLDER"] = os.path.join(BASE_DIR, "static", "uploads")
app.config["RESULTS_FOLDER"] = os.path.join(BASE_DIR, "static", "results")
app.config["REPORTS_FOLDER"] = os.path.join(BASE_DIR, "static", "reports")
app.config["MAX_CONTENT_LENGTH"] = 8 * 1024 * 1024  # 8 MB upload limit

os.makedirs(app.config["UPLOAD_FOLDER"], exist_ok=True)
os.makedirs(app.config["RESULTS_FOLDER"], exist_ok=True)
os.makedirs(app.config["REPORTS_FOLDER"], exist_ok=True)

ALLOWED_EXTENSIONS = {"jpg", "jpeg", "png", "webp"}


def allowed_file(filename: str) -> bool:
    return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS


# In-memory store for the most recent analysis (per session id).
# For a production app this should be a proper database (see Phase 24).
ANALYSIS_STORE = {}


# --------------------------------------------------------------------------
# Static / informational pages
# --------------------------------------------------------------------------
@app.route("/")
def index():
    return render_template("index.html")


@app.route("/about")
def about():
    return render_template("about.html")


@app.route("/how-it-works")
def how_it_works():
    return render_template("how_it_works.html")


@app.route("/contact", methods=["GET", "POST"])
def contact():
    if request.method == "POST":
        # In a full deployment this would send an email or store a ticket.
        flash("Thanks for reaching out! We'll get back to you soon.", "success")
        return redirect(url_for("contact"))
    return render_template("contact.html")


@app.route("/privacy")
def privacy():
    return render_template("privacy.html")


# --------------------------------------------------------------------------
# Core pipeline: Upload -> Validate -> Detect -> Preprocess -> Analyze
# --------------------------------------------------------------------------
@app.route("/analyze", methods=["GET", "POST"])
def analyze():
    if request.method == "GET":
        return render_template("analyze.html")

    # ---- Phase 3: Image upload ----
    if "photo" not in request.files:
        flash("No file part in the request.", "danger")
        return redirect(url_for("analyze"))

    file = request.files["photo"]

    if file.filename == "":
        flash("Please choose an image to upload.", "danger")
        return redirect(url_for("analyze"))

    if not allowed_file(file.filename):
        flash("Unsupported file type. Please upload a JPG, JPEG, PNG or WEBP image.", "danger")
        return redirect(url_for("analyze"))

    filename = secure_filename(file.filename)
    unique_name = f"{uuid.uuid4().hex}_{filename}"
    upload_path = os.path.join(app.config["UPLOAD_FOLDER"], unique_name)
    file.save(upload_path)

    # ---- Phase 5: Image quality & validation ----
    is_valid, message = validate_image(upload_path)
    if not is_valid:
        os.remove(upload_path)
        flash(message, "danger")
        return redirect(url_for("analyze"))

    # ---- Phase 4: Face detection ----
    face_result = detect_and_crop_face(upload_path)

    if face_result["status"] == "no_face":
        os.remove(upload_path)
        flash("No face was detected. Please upload a clear, front-facing photo.", "danger")
        return redirect(url_for("analyze"))

    if face_result["status"] == "multiple_faces":
        os.remove(upload_path)
        flash("Multiple faces were detected. Please upload a photo of a single person.", "danger")
        return redirect(url_for("analyze"))

    cropped_face = face_result["face"]  # numpy BGR image

    cropped_name = f"face_{unique_name}"
    cropped_path = os.path.join(app.config["RESULTS_FOLDER"], cropped_name)
    face_result["save_fn"](cropped_path)

    # ---- Phase 6: Face preprocessing ----
    preprocessed = preprocess_face(cropped_face)  # 224x224x3 RGB, normalized

    # ---- Phases 7-12: Skin analysis (heuristic computer-vision estimators) ----
    analysis = analyze_skin(cropped_face)

    # ---- Phase 13: Overall score ----
    score = compute_score(analysis, image_quality=face_result.get("quality", 1.0))

    # ---- Phase 14-18: Recommendation engine ----
    want_makeup = request.form.get("want_makeup", "yes") == "yes"
    recommendations = get_recommendations(analysis, include_makeup=want_makeup)

    # ---- Save this analysis in-session so /result and /report can reuse it ----
    analysis_id = uuid.uuid4().hex
    ANALYSIS_STORE[analysis_id] = {
        "timestamp": datetime.utcnow().isoformat(),
        "original_image": unique_name,
        "cropped_image": cropped_name,
        "analysis": analysis,
        "score": score,
        "recommendations": recommendations,
    }
    session["analysis_id"] = analysis_id

    return redirect(url_for("result", analysis_id=analysis_id))


@app.route("/result/<analysis_id>")
def result(analysis_id):
    data = ANALYSIS_STORE.get(analysis_id)
    if not data:
        flash("That analysis could not be found. Please try again.", "danger")
        return redirect(url_for("analyze"))

    return render_template(
        "result.html",
        analysis_id=analysis_id,
        original_image=data["original_image"],
        cropped_image=data["cropped_image"],
        analysis=data["analysis"],
        score=data["score"],
        recommendations=data["recommendations"],
    )


# --------------------------------------------------------------------------
# Phase 23: PDF report
# --------------------------------------------------------------------------
@app.route("/report/<analysis_id>")
def report(analysis_id):
    data = ANALYSIS_STORE.get(analysis_id)
    if not data:
        flash("That analysis could not be found. Please try again.", "danger")
        return redirect(url_for("analyze"))

    cropped_path = os.path.join(app.config["RESULTS_FOLDER"], data["cropped_image"])
    report_filename = f"skin_report_{analysis_id}.pdf"
    report_path = os.path.join(app.config["REPORTS_FOLDER"], report_filename)

    generate_pdf_report(
        output_path=report_path,
        face_image_path=cropped_path,
        analysis=data["analysis"],
        score=data["score"],
        recommendations=data["recommendations"],
        generated_at=data["timestamp"],
    )

    return send_from_directory(
        app.config["REPORTS_FOLDER"], report_filename, as_attachment=True
    )


# --------------------------------------------------------------------------
# Error handlers
# --------------------------------------------------------------------------
@app.errorhandler(413)
def file_too_large(_e):
    flash("That file is too large. Please upload an image under 8 MB.", "danger")
    return redirect(url_for("analyze"))


@app.errorhandler(404)
def not_found(_e):
    return render_template("404.html"), 404


if __name__ == "__main__":
    app.run(debug=True)
