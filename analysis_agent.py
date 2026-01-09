import os
from google import genai
from google.genai import types
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def analyze_medical_image(image_data):
    """
    Sends the image to the new Gemini 2.0 Flash model.
    """
    # 1. Initialize the new Client
    client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))

    # 2. Medical Prompt
    prompt = """
    You are a highly experienced Radiologist. 
    Analyze the provided medical image.
    
    Your Report format:
    1. **Modality:** (e.g., MRI T2 weighted, X-ray PA view, etc.)
    2. **Key Findings:** List all observed anomalies.
    3. **Impressions:** Potential diagnosis or areas of concern.
    4. **Recommendations:** Suggested next steps.
    
    Disclaimer: Add a note that this is an AI-generated analysis.
    """

    try:
        # 3. Generate content using the new "gemini-2.0-flash" model
        response = client.models.generate_content(
            model="gemini-flash-latest",
            contents=[prompt, image_data],
            config=types.GenerateContentConfig(
                temperature=0.0  # Keeps the analysis factual and consistent
            )
        )
        return response.text
    except Exception as e:
        return f"Error analyzing image: {str(e)}"