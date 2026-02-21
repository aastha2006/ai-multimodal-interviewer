# AI-Driven Automated Interviewer (MVP)

An intelligent, multimodal technical interview system designed to evaluate implementation depth by cross-analyzing project artifacts and verbal explanations.

## Executive Summary

Technical evaluation often relies on either reviewing static project artifacts (code, slides, UI) or listening to a verbal explanation. Both approaches independently can hide knowledge gaps.

The AI-Driven Automated Interviewer bridges this gap by combining:
*   Visual project context (via OCR)
*   Spoken explanation (via Speech-to-Text)
*   LLM-based reasoning (via Gemini)

By triangulating these inputs, the system identifies discrepancies between implementation and explanation, generates targeted follow-up questions, and produces structured evaluation feedback.

This MVP demonstrates a modular and scalable multimodal evaluation pipeline.

## Problem Statement

In educational and early-stage hiring contexts, technical screening faces two challenges:
1. Limited mentor bandwidth.
2. Difficulty verifying true implementation understanding.

Students may present sophisticated visuals but lack clarity around architectural decisions, trade-offs, or deployment strategy.

This system automates the first layer of technical validation by:
*   Extracting visible implementation details.
*   Comparing them against the candidate’s explanation.
*   Probing deeper using context-aware follow-up questions.

## Technical Architecture

The system follows a modular, service-oriented architecture to isolate responsibilities and allow future extensibility.

```text
[Frontend (Web UI)]
      |
      |  (Screenshot + Audio)
      v
[FastAPI Orchestrator]
      |
      +--> [OCR Engine (pytesseract / PaddleOCR)]
      |
      +--> [STT Engine (Whisper)]
      |
      v
[AI Intelligence Layer (Gemini 2.0 Flash)]
      |
      +--> Interview Agent (Follow-up Question)
      +--> Evaluation Agent (Structured Scoring)
      +--> Gap Detection Logic (Deterministic)
      |
      v
[Response Aggregator]
      |
      v
[Structured JSON Output]
```

## System Components

### OCR Engine (Visual Context Extraction)
Extracts textual content from project screenshots to establish a ground-truth implementation context.
Examples:
*   Libraries used
*   API endpoints
*   Hyperparameters
*   Deployment details

This ensures reasoning is anchored in visible implementation evidence.

### STT Engine (Speech Understanding)
Uses Whisper to convert spoken explanation into text. This captures the candidate’s articulation of:
*   Design decisions
*   Training strategy
*   Evaluation methods
*   Architectural reasoning

### AI Intelligence Layer (Gemini)
Powered by **Gemini 2.0 Flash**, this layer performs:

#### 1. Interview Agent
Generates one targeted, implementation-focused follow-up question.
Focus areas:
*   Trade-offs
*   Model choice
*   Optimization strategy
*   Deployment reasoning

#### 2. Evaluation Agent
Scores across:
*   Technical Depth
*   Clarity
*   Implementation Understanding

Also produces:
*   Strengths
*   Weaknesses
*   Missing topics
*   Concise feedback

#### 3. Gap Detection Logic
A deterministic comparison of:
**Visible keywords (OCR) vs Mentioned concepts (Transcript)**
This adds explainable, rule-based validation alongside LLM reasoning.

## Design Decisions & Tradeoffs

### Turn-Based Processing (MVP Scope)
The system operates in turn-based mode rather than continuous streaming.
*   **Reason**: Faster development cycle, reduced complexity, stable demo delivery.
*   The architecture is intentionally designed to support future streaming upgrades.

### Modular Backend Design
OCR, STT, and LLM reasoning are separated into independent modules.
*   **Benefits**: Easy model replacement, lower coupling, scalable inference architecture.

### Local Processing for OCR & STT
Heavy computation (OCR & STT) runs locally.
*   **Advantages**: Lower API cost, better privacy control, reduced dependency on external services.

### Stateless Architecture
The MVP does not store session data.
*   This simplifies privacy compliance, reduces operational overhead, and keeps the system lightweight.
*   Persistent session tracking is a future enhancement.

## Sample Output
```json
{
  "project_type": "Technical Project",
  "extracted_context": "LinearRegression, MSE, gradient_descent, Flask",
  "transcript": "I built a model to predict house prices using square footage...",
  "follow_up_question": "How did you determine the optimal learning rate for your gradient descent implementation?",
  "scores": {
    "technical_depth": 7,
    "clarity": 8,
    "implementation_understanding": 6
  },
  "gaps_detected": ["MSE", "Flask"],
  "strengths": ["Clear explanation of core objective"],
  "weaknesses": ["Limited discussion of evaluation metrics"],
  "feedback": "The explanation demonstrates conceptual understanding but lacks depth in evaluation and deployment strategy."
}
```

## Current Limitations
*   Single-turn evaluation
*   Deterministic keyword-based gap detection
*   No session persistence
*   Dependent on screenshot clarity
*   Audio quality affects transcription accuracy

## Scalability Vision

### 1. Real-Time Streaming
Upgrade to WebSockets for incremental transcription and adaptive questioning mid-presentation.

### 2. Multi-Turn Interview Sessions
Maintain conversation memory and dynamically adjust difficulty based on detected weaknesses.

### 3. Candidate Skill Profiling
Generate structured skill heatmaps across Architecture, Optimization, Deployment, and Evaluation.

### 4. Multimodal Native Processing
Leverage Gemini’s direct image reasoning capabilities to reduce reliance on OCR preprocessing.

## Strategic Impact
This system demonstrates:
*   Multimodal AI pipeline design
*   LLM-driven evaluation frameworks
*   Modular backend architecture
*   Practical MVP tradeoff thinking
*   Scalable educational tooling potential

It provides a foundation for building AI-powered mock interviews, automated skill validation systems, and scalable mentor augmentation tools.

---
*Submitted as part of the NavGurukul Startup Assignment.*
