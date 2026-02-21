import os
import json
import google.generativeai as genai
from pydantic import BaseModel
from typing import List
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Configure Google Gemini
api_key = os.environ.get("GOOGLE_API_KEY")
genai.configure(api_key=api_key)

class EvaluationResponse(BaseModel):
    technical_depth: int
    clarity: int
    implementation_understanding: int
    originality: int
    strengths: List[str]
    weaknesses: List[str]
    missing_topics: List[str]
    feedback: str

def evaluate_explanation(extracted_context: str, transcript: str) -> dict:
    """
    Evaluates the student explanation and returns structured scores and feedback using Gemini.
    """
    if not api_key:
        return {
            "technical_depth": 0, "clarity": 0, "implementation_understanding": 0, "originality": 0,
            "strengths": ["API Key missing"], "weaknesses": ["API Key missing"],
            "missing_topics": ["API Key missing"], "feedback": "Please set GOOGLE_API_KEY in .env file."
        }

    prompt = f"""
    Evaluate the student explanation based on the project context provided.
    
    Project Context (from OCR):
    {extracted_context}
    
    Student Explanation (from Audio):
    {transcript}
    
    Evaluate the student on the following metrics (1-10):
    - Technical Depth: How deeply they understand the underlying technology.
    - Clarity: How well they communicate complex ideas.
    - Implementation Understanding: How well they explain the 'how' and 'why' of the implementation.
    - Originality: How much the work feels unique or follows standard boilerplate.

    Also provide:
    - Strengths (list)
    - Weaknesses (list)
    - Missing topics (list of technical terms from OCR context that were not mentioned)
    - Short feedback paragraph with improvement suggestions.

    Return structured JSON only with the following keys:
    "technical_depth", "clarity", "implementation_understanding", "originality", "strengths", "weaknesses", "missing_topics", "feedback"
    """
    
    try:
        model = genai.GenerativeModel('gemini-2.0-flash', 
                                    generation_config={"response_mime_type": "application/json"})
        response = model.generate_content(prompt)
        
        eval_data = json.loads(response.text)
        return eval_data
    except Exception as e:
        print(f"Gemini error in evaluator: {e}")
        return {
            "technical_depth": 0,
            "clarity": 0,
            "implementation_understanding": 0,
            "originality": 0,
            "strengths": ["Analysis failed"],
            "weaknesses": ["Analysis failed"],
            "missing_topics": ["Analysis failed"],
            "feedback": "There was an error while evaluating your explanation with Gemini."
        }
