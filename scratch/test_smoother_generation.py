import sys
import os
sys.path.insert(0, os.path.abspath("E:/Major project"))

import torch
from transformers import AutoModelForSeq2SeqLM, AutoTokenizer

MODEL_DIR = r"E:\Major project\campus_compressor_model"
tokenizer = AutoTokenizer.from_pretrained(MODEL_DIR)
model = AutoModelForSeq2SeqLM.from_pretrained(MODEL_DIR)
model.eval()

badminton_prompt = """Respected Sports Incharge Sir, good morning. I am very sorry to trouble you. 
The badminton court in the sports complex is in very bad condition and the wooden floor is broken and uneven, 
so students cannot play nicely and two students slipped yesterday. 
Kindly arrange for repair or renovation of the court as soon as possible. Thank you so much for your kind support!"""

input_prompt = "compress campus query: " + badminton_prompt
inputs = tokenizer(input_prompt, return_tensors="pt")

print("--- Testing Generation Parameter Combinations ---")

# Option A: Current (num_beams=2)
with torch.no_grad():
    out_a = model.generate(**inputs, max_length=100, num_beams=2, early_stopping=True)
print("\n[Current - num_beams=2]:")
print(tokenizer.decode(out_a[0], skip_special_tokens=True))

# Option B: Enhanced (num_beams=4, no_repeat_ngram_size=3, repetition_penalty=1.2)
with torch.no_grad():
    out_b = model.generate(
        **inputs, 
        max_length=100, 
        num_beams=4, 
        no_repeat_ngram_size=3,
        repetition_penalty=1.2,
        length_penalty=1.0,
        early_stopping=True
    )
print("\n[Enhanced - num_beams=4, no_repeat_ngram=3, rep_penalty=1.2]:")
print(tokenizer.decode(out_b[0], skip_special_tokens=True))
