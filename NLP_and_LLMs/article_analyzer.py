import json
import requests
import re
from typing import Dict, Any, Optional

class ArticleAnalyzer:
    def __init__(self, api_endpoint: str, api_key: str):
        """
        Initialize the analyzer with company-hosted API credentials.
        """
        self.api_endpoint = api_endpoint
        self.headers = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {api_key}"
        }

    def _construct_prompt(self, article_text: str) -> str:
        """
        Constructs a highly constrained prompt to ensure strict JSON adherence.
        """
        prompt = f"""You are an expert content analyst. Analyze the following article and extract specific information.
        
Your response MUST be strictly in valid JSON format. Do not include any markdown formatting (like ```json), conversational text, or explanations before or after the JSON object.

Extract the following data:
1. "summary": A concise summary of the article (maximum 150 words).
2. "important_points": An array of strings containing 5 to 10 clearly written important points that capture the core ideas.
3. "key_themes": An array of strings containing 3 to 5 key themes expressed as short phrases.
4. "target_audience": A brief identification of the most relevant target audience.

JSON Schema to follow exactly:
{{
  "summary": "...",
  "important_points": ["...", "..."],
  "key_themes": ["...", "..."],
  "target_audience": "..."
}}

Article to analyze:
{article_text}
"""
        return prompt

    def _clean_response(self, response_text: str) -> str:
        """
        Strips potential markdown formatting (e.g., ```json ... ```) if the LLM disobeys the negative constraint.
        """
        cleaned = response_text.strip()
        if cleaned.startswith("```json"):
            cleaned = cleaned[7:]
        if cleaned.startswith("```"):
            cleaned = cleaned[3:]
        if cleaned.endswith("```"):
            cleaned = cleaned[:-3]
        return cleaned.strip()

    def _validate_response(self, data: Dict[str, Any]) -> bool:
        """
        Validates the JSON structure and enforces all length constraints.
        Raises ValueError with specific messages if constraints fail.
        """
        required_keys = {"summary", "important_points", "key_themes", "target_audience"}
        
        # 1. Check for missing keys
        if not required_keys.issubset(data.keys()):
            missing = required_keys - data.keys()
            raise ValueError(f"Malformed response. Missing required keys: {missing}")

        # 2. Enforce Important Points constraints (5 to 10)
        num_points = len(data["important_points"])
        if not (5 <= num_points <= 10):
            raise ValueError(f"Constraint failed: Expected 5-10 important points, got {num_points}.")

        # 3. Enforce Key Themes constraints (3 to 5)
        num_themes = len(data["key_themes"])
        if not (3 <= num_themes <= 5):
            raise ValueError(f"Constraint failed: Expected 3-5 key themes, got {num_themes}.")

        # 4. Enforce Summary word count (<= 150 words)
        summary_words = len(data["summary"].split())
        if summary_words > 150:
            raise ValueError(f"Constraint failed: Summary exceeds 150 words (Count: {summary_words}).")

        return True

    def analyze(self, article_text: str) -> Optional[Dict[str, Any]]:
        """
        Main pipeline: Prompts the LLM, cleans, parses, and validates the output.
        """
        prompt = self._construct_prompt(article_text)
        
        # Adjust the payload structure based on your specific company API requirements
        payload = {
            "messages": [{"role": "user", "content": prompt}],
            "temperature": 0.2 # Low temperature for more deterministic, structured output
        }

        try:
            # 1. API Call
            response = requests.post(self.api_endpoint, headers=self.headers, json=payload, verify=False)
            response.raise_for_status() # Raises HTTPError for bad responses (4xx, 5xx)
            
            # Assuming the API returns a standard completion object; adjust indexing as needed
            raw_llm_output = response.json()["choices"][0]["message"]["content"]
            
        except requests.exceptions.RequestException as e:
            print(f"❌ Network or API Error: {e}")
            return None
        except KeyError as e:
            print(f"❌ Unexpected API Response Format: Missing key {e}")
            return None

        # 2. JSON Parsing & Cleaning
        cleaned_output = self._clean_response(raw_llm_output)
        try:
            parsed_data = json.loads(cleaned_output)
        except json.JSONDecodeError as e:
            print(f"❌ JSON Parsing Error: LLM did not return valid JSON. Details: {e}")
            print(f"Raw Output: {raw_llm_output}")
            return None

        # 3. Constraint Validation
        try:
            self._validate_response(parsed_data)
            print("✅ Analysis successful and validated!")
            return parsed_data
        except ValueError as e:
            print(f"❌ Validation Error: {e}")
            return None

# ==========================================
# Example Usage
# ==========================================
if __name__ == "__main__":
    # Replace with your company's actual API details
    COMPANY_API_URL = "https://llm.yourcompany.com/v1/chat/completions"
    COMPANY_API_KEY = "your_auth_token_here"

    analyzer = ArticleAnalyzer(api_endpoint=COMPANY_API_URL, api_key=COMPANY_API_KEY)

    sample_article = """
    Artificial Intelligence is rapidly transforming the healthcare industry. From predictive 
    analytics that anticipate patient deterioration to computer vision algorithms capable of 
    identifying tumors in radiology scans with higher accuracy than human doctors, the applications 
    are vast. However, this technological leap is not without significant hurdles. Data privacy 
    remains a primary concern, as training these models requires access to millions of sensitive 
    health records. Furthermore, the "black box" nature of deep learning creates liability issues; 
    if an AI misdiagnoses a patient, determining fault is legally complex. Hospitals must also 
    grapple with the high costs of infrastructure and the need to retrain staff. Despite these 
    challenges, investors are pouring billions into health-tech startups, signaling a strong 
    belief that AI integration will ultimately reduce healthcare costs and improve patient outcomes 
    over the next decade.
    """

  
   # In a real environment, uncomment the line below to run the API call
    result = analyzer.analyze(sample_article)
    
    if result:
        print(json.dumps(result, indent=2))
# Replace with the actual URL your company uses for their LLM API
    COMPANY_API_URL = "https://real-api.docusign.internal/v1/completions" 
    
    # Replace with your actual assigned token
    COMPANY_API_KEY = "sk-123456789abcdef..."