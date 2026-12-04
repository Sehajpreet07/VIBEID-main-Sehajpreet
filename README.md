# VIBE ID

Attendance app for classrooms that uses face and voice recognition.

Live app: https://vibeid-main.streamlit.app

## What it does

**Students**
- Log in with the camera (face login), or create a profile the first time
- Optionally save a voice sample for voice attendance
- Join subjects with a code or by scanning the teacher's QR
- See attendance per subject and overall percentage

**Teachers**
- Register / log in with username and password
- Create subjects and share a join QR / link
- Take attendance from one or more class photos
- Take attendance from a voice recording
- View records per class and per student

## Tech used

- Streamlit for the UI
- dlib + face_recognition_models for face embeddings
- Resemblyzer + librosa for voice embeddings
- Supabase (Postgres) for data
- bcrypt for passwords, segno for QR codes

## Run locally

```bash
python -m venv venv
venv\Scripts\activate        # Windows
pip install -r requirements.txt
```

Create `.streamlit/secrets.toml`:

```toml
SUPABASE_URL = "your-project-url"
SUPABASE_KEY = "your-anon-key"
```

Then run:

```bash
streamlit run app.py
```

Made by Ghotra Firm.
