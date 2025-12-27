AI Resume Builder

Minimal Flask app that generates resumes with OpenAI and provides a simple ATS score.

Quick start

1. Create a Python venv and activate it.

```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS / Linux
source .venv/bin/activate
```

2. Install dependencies

```bash
pip install -r requirements.txt
```

3. Set your OpenAI API key (example for PowerShell)

```powershell
$env:OPENAI_API_KEY = "sk-..."
```

4. Run

```bash
python app.py
```

Open http://127.0.0.1:5000

New features added:
- PDF export: choose `format: "pdf"` when requesting `/generate`.
- Upload & parse: POST a file to `/upload` to extract text from `.docx` or `.txt`.
- History: GET `/history` to list generated resumes.

API examples (curl):

Generate PDF:

```bash
curl -X POST http://127.0.0.1:5000/generate -H "Content-Type: application/json" -d '{"profile": {"name": "Jane"}, "job_description":"engineer","format":"pdf"}'
```

Upload a file:

```bash
curl -F "file=@myresume.docx" http://127.0.0.1:5000/upload
```

