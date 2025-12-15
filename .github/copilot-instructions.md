**Project Overview**
- **What:** A single-page Streamlit app that accepts an academic manuscript and optional reference files, uses a generative AI model to correct/style the text following ABNT rules, formats references, and produces a final `.docx` in `temp/`.
- **Entry point:** [app.py](app.py) — orchestrates upload → extract → AI-correct → format → generate DOCX.

**Run / dev workflow**
- **Install deps:** `pip install -r requirements.txt` (see `requirements.txt`).
- **Run locally:** `streamlit run app.py` (PowerShell/CMD).
- **Where outputs land:** `temp/` (created at runtime by `app.py`).

**High-level architecture & data flow**
- **Uploader & UI:** `app.py` (Streamlit) — handles file upload, progress UI, and download button.
- **Text extraction:** `utils/extrair_texto.py` — uses `pymupdf` for PDFs and `docx2txt` for DOCX; returns raw text.
- **AI correction:** `utils/correcao_ia.py` — configures `google.generativeai` and exposes `corrigir_texto_com_ia()` which sends a large prompt and returns `response.text`.
- **References processing:** `utils/referencias.py` — extracts text then reuses the same model to format references to ABNT.
- **Preview formatting:** `utils/formatacao_abnt.py` — composes a Markdown preview used by the UI (not the final DOCX formatting).
- **DOCX generation:** `utils/docx_generator.py` — uses `python-docx` to create the output file saved into `temp/`.

**Project-specific conventions & important patterns**
- **Single orchestrator:** All end-to-end logic is coordinated from `app.py`. Small utilities live under `utils/` and are expected to be callable directly from `app.py`.
- **AI prompts live in code:** Prompts are explicit strings inside `utils/correcao_ia.py` and `utils/referencias.py`. When editing prompts, preserve the intent lines (ABNT versions, what to change/keep).
- **Synchronous, blocking calls:** The app performs long-running work synchronously (1–3 minutes). Keep Streamlit spinner usage and guard UI from returning before files are written to `temp/`.
- **Temp folder usage:** `app.py` creates and uses `temp/` for intermediate and final files. Do not assume persistent storage across runs.

**Integration points & external deps**
- **Google Gemini (`google-generativeai`)** — configured in `utils/correcao_ia.py` via `genai.configure(api_key="SUA_API_KEY_AQUI")`. Replace the placeholder before running.
- **File I/O libs:** `pymupdf`, `docx2txt`, `python-docx` — used by `utils/*` for extraction and generation.

**Known code smells / quick checks before editing**
- `utils/docx_generator.py` refers to `section` (for margins) but never defines it — fix by grabbing the current section (`section = doc.sections[0]`) before setting margins.
- `utils/correcao_ia.py` sets the API key inline. Prefer to centralize key management (environment variable) but if you change this, update README or make the change project-wide.
- `utils/extrair_texto.py` returns a simple error string for unsupported formats — calling code (`app.py`) expects a non-empty string; validate before proceeding.

**What AI agents should do (concrete rules)**
- **Edit prompts conservatively:** When changing prompts in `utils/correcao_ia.py` or `utils/referencias.py`, keep original constraints (ABNT norms lines) and test locally with a small sample file.
- **Prefer focused PRs:** One change per PR (e.g., improve PDF extraction OR adjust prompt), include a brief test plan in the PR description explaining how to run and validate.
- **Avoid committing secrets:** Do not commit real API keys. If you must run locally, overwrite the placeholder in `utils/correcao_ia.py` or update code to read `os.environ['GENAI_API_KEY']` and document it.
- **Fix only related bugs:** Example — if touching `docx_generator.py` to adjust styles, also run `streamlit run app.py` and verify `.docx` output and Streamlit preview.

**Files to inspect first (examples)**
- `app.py` — flow and UI.
- `utils/correcao_ia.py` — AI setup and main prompt.
- `utils/referencias.py` — references prompt and model reuse.
- `utils/extrair_texto.py` — supported formats and extraction behavior.
- `utils/docx_generator.py` — final output generation and known `section` issue.

**Quick run checklist for reviewers / CI**
- `pip install -r requirements.txt`
- Ensure the API key is provided (replace placeholder or set env and adapt code).
- `streamlit run app.py` → upload a small DOCX and a reference PDF, click "Corrigir e Formatar em ABNT" and verify download.

If any section is unclear or you'd like me to expand examples (e.g., exact prompt tests, suggested env-var change), tell me which part to iterate on.
