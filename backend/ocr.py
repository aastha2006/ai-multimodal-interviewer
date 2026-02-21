from paddleocr import PaddleOCR
import os

# Initialize PaddleOCR engine
# use_angle_cls=True enables orientation detection, lang='en' for English
ocr_engine = PaddleOCR(use_angle_cls=True, lang='en')

def extract_text(image_path: str) -> str:
    """
    Extracts text from an image using PaddleOCR.
    """
    if not os.path.exists(image_path):
        return ""

    try:
        result = ocr_engine.ocr(image_path)
        
        extracted_lines = []
        if result and result[0]:
            for line in result[0]:
                # line[1][0] is the text, line[1][1] is confidence
                extracted_lines.append(line[1][0])
        
        return " ".join(extracted_lines)
    except Exception as e:
        print(f"PaddleOCR error: {e}")
        # Fallback to pytesseract could be implemented here if needed, 
        # but the request asks for PaddleOCR as primary.
        return ""
