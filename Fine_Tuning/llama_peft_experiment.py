import torch
import gc
import time
from datasets import load_dataset
from transformers import (
    AutoModelForCausalLM, 
    AutoTokenizer, 
    BitsAndBytesConfig, 
    TrainingArguments
)
from peft import LoraConfig, get_peft_model, prepare_model_for_kbit_training
from trl import SFTTrainer

# ==========================================
# 1. EXPERIMENT CONFIGURATION
# ==========================================
# Using TinyLlama as our 1B LLaMA-based model
MODEL_ID = "TinyLlama/TinyLlama-1.1B-Chat-v1.0"

# LoRA Hyperparameters based on assignment constraints
LORA_RANK = 8
LORA_ALPHA = 16 # Usually 2x rank
TARGET_MODULES = ["q_proj", "v_proj"]
LEARNING_RATE = 2e-4
EPOCHS = 2

# Test Prompts
PROMPTS = [
    "Explain the theory of relativity in simple terms.",
    "Write a short poem about artificial intelligence.",
    "What are the main differences between Python and JavaScript?"
]

def print_memory_usage(prefix=""):
    """Helper to track peak GPU memory allocated."""
    peak_mem = torch.cuda.max_memory_allocated() / (1024 ** 2)
    print(f"[{prefix}] Peak GPU Memory Allocated: {peak_mem:.2f} MB")
    return peak_mem

def format_instruction(example):
    """Formats the Alpaca dataset into a standard prompt."""
    return {"text": f"User: {example['instruction']}\nAssistant: {example['output']}"}

print("📥 Loading Dataset (Alpaca Subset)...")
# Using a tiny subset of 500 samples to keep training times reasonable for the experiment
dataset = load_dataset("tatsu-lab/alpaca", split="train[:500]")
dataset = dataset.map(format_instruction)

# Load Tokenizer
tokenizer = AutoTokenizer.from_pretrained(MODEL_ID)
tokenizer.pad_token = tokenizer.eos_token

# ==========================================
# 2. PHASE 1: STANDARD LoRA (16-bit)
# ==========================================
def run_lora_experiment():
    print("\n" + "="*50)
    print("🚀 STARTING EXPERIMENT 1: STANDARD LoRA (16-bit)")
    print("="*50)
    
    torch.cuda.reset_peak_memory_stats()
    
    # Load model in standard FP16
    model = AutoModelForCausalLM.from_pretrained(
        MODEL_ID, 
        torch_dtype=torch.float16, 
        device_map="auto"
    )
    
    # Configure and apply LoRA
    lora_config = LoraConfig(
        r=LORA_RANK,
        lora_alpha=LORA_ALPHA,
        target_modules=TARGET_MODULES,
        bias="none",
        task_type="CAUSAL_LM"
    )
    model = get_peft_model(model, lora_config)
    
    # Record Trainable Parameters
    trainable_params, all_param = model.get_nb_trainable_parameters()
    print(f"LoRA Trainable Parameters: {trainable_params:,} / {all_param:,} ({100 * trainable_params / all_param:.4f}%)")
    
    # Setup Training
    training_args = TrainingArguments(
        output_dir="./results_lora",
        per_device_train_batch_size=4,
        gradient_accumulation_steps=4,
        learning_rate=LEARNING_RATE,
        num_train_epochs=EPOCHS,
        logging_steps=10,
        fp16=True,
        optim="adamw_torch"
    )
    
    trainer = SFTTrainer(
        model=model,
        train_dataset=dataset,
        dataset_text_field="text",
        max_seq_length=256,
        args=training_args,
    )
    
    # Train and extract metrics
    train_result = trainer.train()
    final_loss = train_result.metrics.get("train_loss", "N/A")
    peak_mem = print_memory_usage("Standard LoRA")
    print(f"[Standard LoRA] Final Training Loss: {final_loss}")
    
    # Inference Testing
    print("\n[Standard LoRA] Generating outputs for test prompts...")
    model.eval()
    responses = []
    for p in PROMPTS:
        inputs = tokenizer(f"User: {p}\nAssistant:", return_tensors="pt").to("cuda")
        with torch.no_grad():
            outputs = model.generate(**inputs, max_new_tokens=50, temperature=0.7)
            responses.append(tokenizer.decode(outputs[0], skip_special_tokens=True))
    
    # Aggressive Memory Cleanup to prevent OOM for Phase 2
    del model
    del trainer
    torch.cuda.empty_cache()
    gc.collect()
    
    return peak_mem, final_loss, responses

# ==========================================
# 3. PHASE 2: QLoRA (4-bit nf4)
# ==========================================
def run_qlora_experiment():
    print("\n" + "="*50)
    print("🚀 STARTING EXPERIMENT 2: QLoRA (4-bit nf4)")
    print("="*50)
    
    torch.cuda.reset_peak_memory_stats()
    
    # Configure 4-bit Quantization (bitsandbytes)
    bnb_config = BitsAndBytesConfig(
        load_in_4bit=True,
        bnb_4bit_quant_type="nf4",
        bnb_4bit_compute_dtype=torch.float16,
        bnb_4bit_use_double_quant=False
    )
    
    # Load quantized model
    model = AutoModelForCausalLM.from_pretrained(
        MODEL_ID, 
        quantization_config=bnb_config, 
        device_map="auto"
    )
    
    # Prepare for k-bit training and apply LoRA
    model = prepare_model_for_kbit_training(model)
    lora_config = LoraConfig(
        r=LORA_RANK,
        lora_alpha=LORA_ALPHA,
        target_modules=TARGET_MODULES,
        bias="none",
        task_type="CAUSAL_LM"
    )
    model = get_peft_model(model, lora_config)
    
    # Record Trainable Parameters
    trainable_params, all_param = model.get_nb_trainable_parameters()
    print(f"QLoRA Trainable Parameters: {trainable_params:,} / {all_param:,} ({100 * trainable_params / all_param:.4f}%)")
    
    # Setup Training
    training_args = TrainingArguments(
        output_dir="./results_qlora",
        per_device_train_batch_size=4,
        gradient_accumulation_steps=4,
        learning_rate=LEARNING_RATE,
        num_train_epochs=EPOCHS,
        logging_steps=10,
        fp16=True,
        optim="paged_adamw_32bit" # Optimized optimizer for QLoRA
    )
    
    trainer = SFTTrainer(
        model=model,
        train_dataset=dataset,
        dataset_text_field="text",
        max_seq_length=256,
        args=training_args,
    )
    
    # Train and extract metrics
    train_result = trainer.train()
    final_loss = train_result.metrics.get("train_loss", "N/A")
    peak_mem = print_memory_usage("QLoRA")
    print(f"[QLoRA] Final Training Loss: {final_loss}")
    
    # Inference Testing
    print("\n[QLoRA] Generating outputs for test prompts...")
    model.eval()
    responses = []
    for p in PROMPTS:
        inputs = tokenizer(f"User: {p}\nAssistant:", return_tensors="pt").to("cuda")
        with torch.no_grad():
            outputs = model.generate(**inputs, max_new_tokens=50, temperature=0.7)
            responses.append(tokenizer.decode(outputs[0], skip_special_tokens=True))
            
    return peak_mem, final_loss, responses

# ==========================================
# 4. EXECUTE & COMPARE
# ==========================================
lora_mem, lora_loss, lora_res = run_lora_experiment()
qlora_mem, qlora_loss, qlora_res = run_qlora_experiment()

print("\n" + "="*50)
print("📊 FINAL ASSIGNMENT REPORT MATRIX")
print("="*50)
print(f"Metric                 | Standard LoRA         | QLoRA (4-bit)")
print(f"-----------------------|-----------------------|-----------------------")
print(f"Peak GPU Memory        | {lora_mem:.2f} MB       | {qlora_mem:.2f} MB")
print(f"Final Training Loss    | {lora_loss:.4f}                | {qlora_loss:.4f}")

print("\n📝 QUALITATIVE PROMPT COMPARISON")
for i, prompt in enumerate(PROMPTS):
    print(f"\n--- Prompt {i+1}: {prompt} ---")
    print(f"🤖 LoRA Response: {lora_res[i].split('Assistant:')[-1].strip()}")
    print(f"🤖 QLoRA Response: {qlora_res[i].split('Assistant:')[-1].strip()}")