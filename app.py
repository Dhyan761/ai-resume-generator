import os
import uuid
from flask import Flask, render_template, request, jsonify, send_file
from resume_builder import generate_resume
from ats import score_resume
from utils.docx_generator import create_docx
from utils.pdf_generator import create_pdf
from utils.parser import extract_text
from template_renderer import render_resume

app = Flask(__name__)
STORAGE_DIR = os.path.join(os.path.dirname(__file__), "files")
os.makedirs(STORAGE_DIR, exist_ok=True)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/generate", methods=["POST"])
def generate():
    data = request.json or {}
    profile = data.get("profile", {})
    job_description = data.get("job_description", "")
    out_format = data.get("format", "docx")  # docx or pdf
    template = data.get("template", "default")

    # Generate resume text via OpenAI
    resume_text = generate_resume(profile)

    # Score
    score = score_resume(resume_text, job_description)

        # Render with chosen template
        rendered = render_resume(profile, resume_text, template_name=template)

        # Create file from rendered output
        file_id = str(uuid.uuid4())
        if out_format == "pdf":
            filename = os.path.join(STORAGE_DIR, f"resume_{file_id}.pdf")
            # use HTML output for PDF generation (pdf generator expects simple tags)
            create_pdf(rendered["html"], filename, title=profile.get("name", "Resume"))
        else:
            filename = os.path.join(STORAGE_DIR, f"resume_{file_id}.docx")
            # use plain text (with preserved line breaks) for DOCX
            create_docx(rendered["plain"], filename)

    download_url = f"/download/{file_id}"  # file extension discovered by route

    return jsonify({"resume": resume_text, "score": score, "download": download_url})


@app.route("/download/<file_id>")
def download(file_id):
    # try both extensions
    for ext in (".docx", ".pdf"):
        path = os.path.join(STORAGE_DIR, f"resume_{file_id}{ext}")
        if os.path.exists(path):
            return send_file(path, as_attachment=True)
    return ("Not found", 404)


@app.route("/upload", methods=["POST"])
def upload():
    # Accept file upload and parse text
    f = request.files.get("file")
    if not f:
        return ("No file", 400)
    filename = os.path.join(STORAGE_DIR, f.filename)
    f.save(filename)
    text = extract_text(filename)
    return jsonify({"text": text})


@app.route("/history")
def history():
    files = []
    for fn in os.listdir(STORAGE_DIR):
        if fn.startswith("resume_"):
            fid = fn.split("resume_")[1].rsplit('.', 1)[0]
            files.append({"name": fn, "id": fid})
    return jsonify({"files": files})


if __name__ == "__main__":
    app.run(debug=True)
