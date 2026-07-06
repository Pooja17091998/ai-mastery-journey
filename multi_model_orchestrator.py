import json
import logging
import requests
from typing import Dict, Any, Optional

# ==========================================
# 1. SYSTEM CONFIGURATION & LOGGING
# ==========================================
# Route all logs to a file to prevent corrupting the strict JSON stdout requirement
logging.basicConfig(
    filename='interaction_system.log',
    filemode='a',
    format='%(asctime)s - [%(levelname)s] - %(message)s',
    level=logging.INFO
)

# ==========================================
# 2. MODULAR API CLIENT
# ==========================================
class LLMClient:
    """Handles communication with a specific LLM API endpoint."""
    
    def __init__(self, model_name: str, api_url: str, api_key: str):
        self.model_name = model_name
        self.api_url = api_url
        self.headers = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {api_key}"
        }

    def generate_response(self, prompt: str) -> Optional[str]:
        """Sends the prompt to the LLM and extracts the text response."""
        logging.info(f"[{self.model_name}] Outgoing Prompt:\n{prompt}")
        
        payload = {
            "messages": [{"role": "user", "content": prompt}],
            "temperature": 0.7 # Allow some creativity for debate
        }
        
        try:
            # Added verify=False temporarily for corporate network flexibility 
            response = requests.post(self.api_url, headers=self.headers, json=payload, verify=False, timeout=30)
            response.raise_for_status()
            
            raw_text = response.json()["choices"][0]["message"]["content"].strip()
            logging.info(f"[{self.model_name}] Raw Output:\n{raw_text}")
            return raw_text
            
        except requests.exceptions.RequestException as e:
            logging.error(f"[{self.model_name}] Network/API Failure: {e}")
            return None
        except KeyError as e:
            logging.error(f"[{self.model_name}] Unexpected Response Format, missing key: {e}")
            return None

# ==========================================
# 3. PROMPT ENGINEERING ENGINE
# ==========================================
class PromptEngine:
    """Constructs structured prompts for each phase of the debate."""
    
    @staticmethod
    def build_initial_prompt(topic: str) -> str:
        return f"Topic: {topic}\nPlease provide a clear, well-reasoned initial position or argument on this topic in under 150 words."

    @staticmethod
    def build_critique_prompt(topic: str, model_a_text: str) -> str:
        return (f"Topic: {topic}\nAnother AI model provided the following position:\n"
                f"\"{model_a_text}\"\n\n"
                f"Please provide a thoughtful critique, counter-argument, or expansion on their points in under 150 words.")

    @staticmethod
    def build_rebuttal_prompt(topic: str, model_b_text: str) -> str:
        return (f"Topic: {topic}\nA peer AI critiqued your earlier position with the following argument:\n"
                f"\"{model_b_text}\"\n\n"
                f"Provide a final, concise rebuttal or refined position addressing their critique in under 150 words.")

    @staticmethod
    def build_conclusion_prompt(topic: str, context: str) -> str:
        return (f"You are a neutral arbitrator. Review the following debate on the topic '{topic}':\n\n"
                f"{context}\n\n"
                f"Write a brief, unbiased 3-sentence conclusion synthesizing the core disagreements and shared truths.")

# ==========================================
# 4. VALIDATION MODULE
# ==========================================
class Validator:
    """Validates intermediate text and final JSON schemas."""
    
    @staticmethod
    def validate_text(text: Optional[str], topic: str) -> bool:
        """Ensures the text is not None and is vaguely relevant to the topic."""
        if not text or len(text.strip()) < 10:
            logging.error("Validation Failed: Response was empty or too short.")
            return False
        # Basic relevance check: Ensure some overlap in vocabulary (case-insensitive)
        topic_words = set(topic.lower().split())
        text_words = set(text.lower().split())
        if not topic_words.intersection(text_words):
            logging.warning("Validation Warning: LLM response may have hallucinated off-topic.")
        return True

# ==========================================
# 5. ORCHESTRATOR
# ==========================================
class InteractionOrchestrator:
    """Manages the A -> B -> A workflow and compiles the final structured JSON."""
    
    def __init__(self, client_a: LLMClient, client_b: LLMClient):
        self.client_a = client_a
        self.client_b = client_b

    def run_debate(self, topic: str) -> None:
        logging.info(f"=== STARTING NEW INTERACTION. TOPIC: {topic} ===")
        
        # Turn 1: Model A Initial Position
        prompt_1 = PromptEngine.build_initial_prompt(topic)
        response_a_initial = self.client_a.generate_response(prompt_1)
        if not Validator.validate_text(response_a_initial, topic):
            self._abort(topic, "Failed at Turn 1 (Model A)")
            return

        # Turn 2: Model B Critique
        prompt_2 = PromptEngine.build_critique_prompt(topic, response_a_initial)
        response_b_critique = self.client_b.generate_response(prompt_2)
        if not Validator.validate_text(response_b_critique, topic):
            self._abort(topic, "Failed at Turn 2 (Model B)")
            return

        # Turn 3: Model A Rebuttal
        prompt_3 = PromptEngine.build_rebuttal_prompt(topic, response_b_critique)
        response_a_final = self.client_a.generate_response(prompt_3)
        if not Validator.validate_text(response_a_final, topic):
            self._abort(topic, "Failed at Turn 3 (Model A)")
            return

        # Turn 4: Arbitrator Conclusion (Using Model B for synthesis)
        debate_history = (f"Model A: {response_a_initial}\n"
                          f"Model B: {response_b_critique}\n"
                          f"Model A: {response_a_final}")
        prompt_4 = PromptEngine.build_conclusion_prompt(topic, debate_history)
        conclusion = self.client_b.generate_response(prompt_4)
        if not Validator.validate_text(conclusion, topic):
            self._abort(topic, "Failed at Conclusion Generation")
            return

        # Construct Final Strictly Typed JSON Object
        final_output = {
            "topic": topic,
            "model_a_initial": response_a_initial,
            "model_b_critique": response_b_critique,
            "model_a_final": response_a_final,
            "conclusion": conclusion
        }
        
        # Output ONLY JSON to standard out
        print(json.dumps(final_output, indent=2))
        logging.info("=== INTERACTION COMPLETED SUCCESSFULLY ===")

    def _abort(self, topic: str, reason: str) -> None:
        """Handles graceful failure while maintaining JSON output requirement."""
        error_output = {
            "topic": topic,
            "error": "Interaction aborted due to API or validation failure.",
            "details": reason
        }
        print(json.dumps(error_output, indent=2))


# ==========================================
# 🚀 SYSTEM EXECUTION
# ==========================================
if __name__ == "__main__":
    import warnings
    from urllib3.exceptions import InsecureRequestWarning
    warnings.simplefilter('ignore', InsecureRequestWarning) # Suppress SSL warnings in stdout
    
    # Configure with your actual internal APIs
    MODEL_A_URL = "https://model-a.docusign.internal/v1/chat/completions"
    MODEL_B_URL = "https://model-b.docusign.internal/v1/chat/completions"
    API_KEY = "your_internal_api_token"

    client_a = LLMClient("Model-A", MODEL_A_URL, API_KEY)
    client_b = LLMClient("Model-B", MODEL_B_URL, API_KEY)

    orchestrator = InteractionOrchestrator(client_a, client_b)
    
    test_topic = "The necessity of human oversight in AI-driven contract analysis."
    
    # Run pipeline - Note: Only JSON will be printed to the terminal.
    orchestrator.run_debate(test_topic)

MODEL_A_URL = "https://real-api.docusign.internal/v1/chat/completions" # Update this
MODEL_B_URL = "https://real-api.docusign.internal/v1/chat/completions" # Update this
API_KEY = "your_real_internal_api_token" # Update this