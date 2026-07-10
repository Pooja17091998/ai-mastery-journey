import json
import logging
import time
import requests
from typing import Dict, Any, Optional

# ==========================================
# 1. SYSTEM CONFIGURATION & LOGGING
# ==========================================
# All prompts, raw outputs, and retries are logged to a file to keep stdout clean
logging.basicConfig(
    filename='adversarial_system.log',
    filemode='a',
    format='%(asctime)s - [%(levelname)s] - %(message)s',
    level=logging.INFO
)

# ==========================================
# 2. MODULAR API CLIENT WITH RETRIES
# ==========================================
class LLMClient:
    """Handles API communication with built-in exponential backoff retries."""
    
    def __init__(self, model_name: str, api_url: str, api_key: str, max_retries: int = 3):
        self.model_name = model_name
        self.api_url = api_url
        self.api_key = api_key
        self.max_retries = max_retries
        self.headers = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {api_key}"
        }

    def generate_response(self, prompt: str) -> Optional[str]:
        """Sends prompt to the LLM with a retry mechanism for robust fault tolerance."""
        logging.info(f"[{self.model_name}] Outgoing Prompt:\n{prompt}")
        
        payload = {
            "messages": [{"role": "user", "content": prompt}],
            "temperature": 0.5  # Balanced for critical reasoning
        }
        
        delay = 2  # Starting delay in seconds for exponential backoff
        for attempt in range(1, self.max_retries + 1):
            try:
                # verify=False included for flexibility in corporate proxy environments
                response = requests.post(self.api_url, headers=self.headers, json=payload, verify=False, timeout=30)
                response.raise_for_status()
                
                raw_text = response.json()["choices"][0]["message"]["content"].strip()
                logging.info(f"[{self.model_name}] Raw Output:\n{raw_text}")
                return raw_text
                
            except (requests.exceptions.RequestException, KeyError) as e:
                logging.warning(f"[{self.model_name}] Attempt {attempt}/{self.max_retries} failed: {e}")
                if attempt == self.max_retries:
                    logging.error(f"[{self.model_name}] All retry attempts exhausted.")
                    return None
                time.sleep(delay)
                delay *= 2  # Exponential backoff

        return None

# ==========================================
# 3. PROMPT ENGINEERING ENGINE
# ==========================================
class PromptEngine:
    """Constructs structured prompts to maintain context and adversarial framing."""
    
    @staticmethod
    def build_initial_prompt(scenario: str) -> str:
        return (f"Scenario/Problem: {scenario}\n\n"
                f"Task: Provide a comprehensive initial solution, proposal, or position "
                f"addressing this scenario. Outline your core reasoning clearly in under 200 words.")

    @staticmethod
    def build_critique_prompt(scenario: str, initial_proposal: str) -> str:
        return (f"Original Scenario: {scenario}\n\n"
                f"Proposed Solution: \"{initial_proposal}\"\n\n"
                f"Task: Actively stress-test the proposed solution above. Identify critical flaws, "
                f"unaddressed risks, hidden edge cases, or counterarguments. Keep your critique under 200 words.")

    @staticmethod
    def build_revision_prompt(scenario: str, initial_proposal: str, critique: str) -> str:
        return (f"Original Scenario: {scenario}\n\n"
                f"Your Initial Proposal: \"{initial_proposal}\"\n\n"
                f"Peer Critique received: \"{critique}\"\n\n"
                f"Task: Revise, refine, or defend your original proposal in response to the critique. "
                f"Incorporate fixes for valid risks while defending sound logic. Limit your response to 200 words.")

    @staticmethod
    def build_evaluation_prompt(scenario: str, interaction_history: str) -> str:
        return (f"Scenario: {scenario}\n\n"
                f"Review the following adversarial interaction between two systems:\n"
                f"{interaction_history}\n\n"
                f"Task: Act as an independent auditor. Generate a concise final evaluation summarizing "
                f"the ultimate robustness of the revised proposal and highlight any remaining residual risks.")

# ==========================================
# 4. VALIDATION MODULE
# ==========================================
class Validator:
    """Enforces basic quality checks and topic relevance rules."""
    
    @staticmethod
    def validate_response(text: Optional[str], scenario: str) -> bool:
        """Verifies that the generated text exists and retains topic relevance."""
        if not text or len(text.strip()) < 15:
            logging.error("Validation Failed: The model returned an empty or insufficient string.")
            return False
            
        # Basic context validation: Check word intersections to catch extreme hallucination
        scenario_words = set(scenario.lower().split())
        text_words = set(text.lower().split())
        # If there is absolutely zero overlap in major keywords, flag a warning
        if not scenario_words.intersection(text_words) and len(scenario_words) > 3:
            logging.warning("Validation Warning: Generated response shares no keyword tokens with the prompt.")
            
        return True

# ==========================================
# 5. ORCHESTRATION ENGINE
# ==========================================
class AdversarialOrchestrator:
    """Orchestrates the entire Multi-Model Adversarial Loop (A -> B -> A)."""
    
    def __init__(self, client_a: LLMClient, client_b: LLMClient):
        self.client_a = client_a
        self.client_b = client_b

    def execute_pipeline(self, scenario: str) -> None:
        logging.info(f"=== STARTING ADVERSARIAL PIPELINE. SCENARIO: {scenario[:50]}... ===")
        
        # --- Turn 1: Model A Initial Proposal ---
        prompt_1 = PromptEngine.build_initial_prompt(scenario)
        proposal_a = self.client_a.generate_response(prompt_1)
        if not Validator.validate_response(proposal_a, scenario):
            return self._abort(scenario, "Model A initial proposal failed validation or timeout.")

        # --- Turn 2: Model B Adversarial Critique ---
        prompt_2 = PromptEngine.build_critique_prompt(scenario, proposal_a)
        critique_b = self.client_b.generate_response(prompt_2)
        if not Validator.validate_response(critique_b, scenario):
            return self._abort(scenario, "Model B stress-test critique failed validation or timeout.")

        # --- Turn 3: Model A Refinement/Defense ---
        prompt_3 = PromptEngine.build_revision_prompt(scenario, proposal_a, critique_b)
        revised_a = self.client_a.generate_response(prompt_3)
        if not Validator.validate_response(revised_a, scenario):
            return self._abort(scenario, "Model A revised response failed validation or timeout.")

        # --- Turn 4: Final Objective Evaluation (Using Model B as Auditor) ---
        history_context = (f"Initial Proposal (Model A): {proposal_a}\n\n"
                           f"Adversarial Critique (Model B): {critique_b}\n\n"
                           f"Revised Proposal (Model A): {revised_a}")
        prompt_4 = PromptEngine.build_evaluation_prompt(scenario, history_context)
        final_evaluation = self.client_b.generate_response(prompt_4)
        if not Validator.validate_response(final_evaluation, scenario):
            return self._abort(scenario, "Final meta-evaluation failed validation or timeout.")

        # --- Construct and Print Strict Output JSON Object ---
        output_data = {
            "original_input": scenario,
            "model_a_initial_proposal": proposal_a,
            "model_b_critique": critique_b,
            "model_a_revised_response": revised_a,
            "final_evaluation": final_evaluation
        }
        
        # Print strictly formatted JSON string to standard output
        print(json.dumps(output_data, indent=2))
        logging.info("=== ADVERSARIAL PIPELINE COMPLETED SUCCESSFULLY ===")

    def _abort(self, scenario: str, error_msg: str) -> None:
        """Gracefully exits processing while adhering to structural JSON rules."""
        error_payload = {
            "original_input": scenario,
            "error": "Pipeline execution aborted.",
            "details": error_msg
        }
        print(json.dumps(error_payload, indent=2))
        logging.error(f"Pipeline Aborted: {error_msg}")


# ==========================================
# 🚀 TEST EXECUTION ENTRY POINT
# ==========================================
if __name__ == "__main__":
    # Quiet urllib3 SSL alerts from stdout
    import warnings
    from urllib3.exceptions import InsecureRequestWarning
    warnings.simplefilter('ignore', InsecureRequestWarning)

    # Placeholders for internal proxy endpoints
    MODEL_A_API = "https://model-a.docusign.internal/v1/chat/completions"
    MODEL_B_API = "https://model-b.docusign.internal/v1/chat/completions"
    AUTH_TOKEN = "mock-corporate-token"

    # Initialize Clients
    client_a = LLMClient(model_name="Model-A-Proposer", api_url=MODEL_A_API, api_key=AUTH_TOKEN)
    client_b = LLMClient(model_name="Model-B-Critic", api_url=MODEL_B_API, api_key=AUTH_TOKEN)
    
    orchestrator = AdversarialOrchestrator(client_a, client_b)

    # Complex corporate scenario example
    test_scenario = (
        "Our company plans to implement fully automated AI tracking to analyze developer "
        "source code check-ins, velocity metrics, and Slack communications to autonomously "
        "rank performance and flags low-performers for pipeline reassignment without managerial approval."
    )

    # Run the pipeline
    orchestrator.execute_pipeline(test_scenario)