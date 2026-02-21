from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import os
import shutil
import uuid
import re
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Import local modules
try:
    from .ocr import extract_text
    from .stt import transcribe
    from .interviewer import generate_question
    from .evaluator import evaluate_explanation
except ImportError:
    from ocr import extract_text
    from stt import transcribe
    from interviewer import generate_question
    from evaluator import evaluate_explanation

app = FastAPI(title="AI-Driven Automated Interviewer API")

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # For MVP demo, allow all
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

TEMP_DIR = "temp_uploads"
os.makedirs(TEMP_DIR, exist_ok=True)

def detect_gaps(ocr_text: str, transcript: str) -> list:
    """
    Extracts keywords from OCR text (words > 6 chars) and checks if they are in transcript.
    """
    # Clean and split OCR text
    words = re.findall(r'\b\w{7,}\b', ocr_text.lower())
    keywords = list(set(words))
    
    transcript_lower = transcript.lower()
    gaps = [word for word in keywords if word not in transcript_lower]
    
    return gaps

@app.post("/interview/")
async def conduct_interview(image: UploadFile = File(...), audio: UploadFile = File(...)):
    # Create unique IDs for temp files
    session_id = str(uuid.uuid4())
    img_path = os.path.join(TEMP_DIR, f"{session_id}_{image.filename}")
    audio_path = os.path.join(TEMP_DIR, f"{session_id}_{audio.filename}")
    
    try:
        # Save temp files
        with open(img_path, "wb") as buffer:
            shutil.copyfileobj(image.file, buffer)
        with open(audio_path, "wb") as buffer:
            shutil.copyfileobj(audio.file, buffer)
            
        # 1. OCR
        context = extract_text(img_path)
        
        # 2. Transcribe
        transcript = transcribe(audio_path)
        
        if not context and not transcript:
            raise HTTPException(status_code=400, detail="Could not extract context or transcript.")
            
        # 3. Generate Follow-up Question
        question = generate_question(context, transcript)
        
        # 4. Evaluate
        evaluation = evaluate_explanation(context, transcript)
        
        # 5. Gap Detection
        gaps = detect_gaps(context, transcript)
        
        # Clean up temp files
        os.remove(img_path)
        os.remove(audio_path)
        
        return {
            "project_type": "Technical Project", # Default for now
            "extracted_context": context,
            "transcript": transcript,
            "follow_up_question": question,
            "scores": {
                "technical_depth": evaluation.get("technical_depth", 0),
                "clarity": evaluation.get("clarity", 0),
                "implementation_understanding": evaluation.get("implementation_understanding", 0),
                "originality": evaluation.get("originality", 0)
            },
            "gaps_detected": gaps,
            "strengths": evaluation.get("strengths", []),
            "weaknesses": evaluation.get("weaknesses", []),
            "feedback": evaluation.get("feedback", "")
        }
        
    except Exception as e:
        # Ensure cleanup on error
        if os.path.exists(img_path): os.remove(img_path)
        if os.path.exists(audio_path): os.remove(audio_path)
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
