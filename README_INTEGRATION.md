# Agentic Arena + TruthEngine integration

This package preserves the existing Agentic Arena Streamlit frontend and connects its Verify Claims page to the TruthEngine Olostep Answers service.

## Features

- Existing Streamlit pages, navigation, CSS, and UI components are retained.
- Uploaded PDFs remain in the active Streamlit session. Their text is extracted locally with `pypdf` when a claim is verified.
- The extracted PDF text and claim are sent to Olostep Answers, which also performs live web research.
- The result page displays verdict, confidence label, explanation, supporting/contradicting findings, PDF findings, web findings, and source URLs.
- **Claim Decomposition (new):** a submitted AI response is first split into up to 8 atomic factual claims, then each claim is independently checked against the selected PDFs and live web sources. Results are shown claim-by-claim.
- Verification records and evidence are available to the existing History and Evidence Explorer pages during the current session.

## Setup (Windows PowerShell)

1. Extract this ZIP to a folder, for example `Agentic arena`.
2. Open that folder in VS Code.
3. Create/activate a virtual environment if needed:
   ```powershell
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   ```
4. Install dependencies:
   ```powershell
   python -m pip install -r requirements.txt
   ```
5. Copy `.env.example` to `.env` and put your real Olostep key in `.env`:
   ```env
   OLOSTEP_API_KEY=your_real_key_here
   ```
6. Start the app from this folder:
   ```powershell
   python -m streamlit run app.py
   ```

## Use

- Open **Document Library** and add one or more PDFs.
- Open **Verify Claims**, enter a claim, and optionally select PDFs.
- Click **Verify Claim**. TruthEngine first extracts up to 8 atomic factual claims, then makes a separate verification request for each extracted claim. With selected PDFs, each claim is compared with their extracted text and live web research. With no PDF selected, each claim receives a live-web-only check.
- Results appear in the existing result section. Verification History and Evidence Explorer use actual results from the current Streamlit session.

## Important notes

- The uploaded PDF text is transmitted to Olostep as part of the Answers request. Do not upload confidential documents unless you are authorized to share them with the service.
- PDF extraction is local; scanned/image-only PDFs may return little or no text because OCR is not included in this integration.
- Claim decomposition plus claim-by-claim verification uses one Olostep request for decomposition and one additional request per extracted claim (up to 9 requests for the default maximum of 8 claims). Check your Olostep credit usage before testing long responses.
- Results/history are currently session-scoped; permanent SQLite persistence is not implemented.
- The displayed confidence is Olostep's categorical label (High/Medium/Low), not a calibrated numeric score.
- The Action routing note is a conservative review-escalation indicator, not a production Action Guard. Consequential downstream actions must still require human approval; automatic action blocking is a later upgrade.
- Never commit `.env` or expose your API key. The ZIP intentionally does not contain the `.env` from the backend archive.

## Round 2 upgrade — Multi-document intelligence and conflict detection

The verification service now extracts readable PDF pages locally and ranks pages against each individual claim before sending relevant passages to Olostep. Retrieved passages retain their document name and page number. When multiple PDFs are selected, the verification prompt explicitly asks the model to compare policy wording across documents, identify conflicts, distinguish exceptions and eligible groups, and avoid assuming that a newer document overrides an older one unless the source establishes that.

Claim-level results now include `document_conflicts`, and the Verify Claims page displays returned cross-document conflicts/policy differences. PDF extraction remains local; only the retrieved text passages are included in the Olostep analysis request. Scanned/image-only PDFs still require OCR and may return no readable text.

This is evidence triage and reviewer support, not a legally authoritative policy decision. Conflicts and applicability should remain subject to human review.
