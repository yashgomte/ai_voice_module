
**What is already implemented**
1. Audio → Text (STT)
User uploads an audio file (Hindi / Hinglish)
We use Whisper to convert speech into text

2. Text → Understanding (LLM)
   
Using Gemini:
Normalize spoken text into clean English
Detect intent (order / cancel / query / unknown)
Generate a reply (stored in English)

3. Text → Speech (TTS)
The reply is translated to Hindi
Hindi text is converted to human-like voice using ElevenLabs
Audio is returned as a downloadable MP3
No audio files are permanently saved

4. Database
PostgreSQL is used

We store:
raw STT text
normalized English
intent
reply (English)

**High-level Flow (simple)**
Audio file (Hindi/Hinglish)
        ↓
Whisper (Speech → Text)
        ↓
Gemini (Understand + Reply in English)
        ↓
Gemini (Translate English → Hindi)
        ↓
ElevenLabs (Hindi Text → Voice)
        ↓
MP3 downloaded via API

**Project Folder Structure**
app/
│
├── main.py                  # FastAPI entry (API endpoints)
│
├── core/
│   ├── config.py            # Loads env variables
│   └── database.py          # DB connection
│
├── models/
│   └── conversation.py      # DB table
│
├── services/
│   ├── stt.py               # Speech-to-Text (Whisper)
│   ├── llm.py               # Gemini logic
│   ├── tts.py               # ElevenLabs Text-to-Speech
│   └── pipeline.py          # Orchestrates STT → LLM
│
└── audio/
    └── temp/                # Temporary uploaded audio

**How to run the project (step-by-step)**
1. Create virtual environment
python -m venv venv
venv\Scripts\activate   # Windows

2. Install dependencies
pip install -r requirements.txt

3. Setup .env

Create a .env file(same as .env.exmple):

DATABASE_URL=postgresql://postgres:password@localhost:5432/ai_voice
GEMINI_API_KEY=your_gemini_key
ELEVENLABS_API_KEY=your_elevenlabs_key

4. Start PostgreSQL

Make sure DB exists with name ai_voice

Tables are already created via SQLAlchemy

5. Run server
uvicorn app.main:app --reload

6. Test via Swagger

Open:

http://127.0.0.1:8000/docs


Use POST /process-audio

Upload an audio file

Execute

MP3 will be downloaded
