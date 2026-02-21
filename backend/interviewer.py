import os
import google.generativeai as genai
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Configure Google Gemini
api_key = os.environ.get("GOOGLE_API_KEY")
genai.configure(api_key=api_key)

def generate_question(extracted_context: str, transcript: str) -> str:
    """
    Generates ONE deep technical follow-up question based on OCR context and transcript using Gemini.
    """
    if not api_key:
        return "Can you elaborate more on the technical challenges you faced during implementation? (API Key missing in .env)"

    prompt = f"""
    You are a senior technical interviewer.
    
    Project Content (from Screenshot OCR):
    {extracted_context}
    
    Student Explanation (from Audio Transcription):
    {transcript}
    
    Given the project content and student explanation,
    generate ONE deep technical follow-up question
    focused on implementation details and architecture decisions.
    
    Return only the question text.
    """
    
    try:
        model = genai.GenerativeModel('gemini-2.0-flash')
        response = model.generate_content(prompt)
        return response.text.strip()
    except Exception as e:
        print(f"Gemini error in interviewer: {e}")
        return "Can you elaborate more on the technical challenges you faced during implementation?"
