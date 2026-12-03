import sys
import os
sys.path.insert(0, os.path.abspath("E:/Major project"))

from app.prompt_optimizer import optimize_prompt_text

student_prompt = """Respected Sir, good morning. I am extremely sorry to disturb you during your busy schedule. 
My roll number is 0801CS231088. The geyser in the 2nd floor bathroom of Hostel Block B has stopped working 
and is tripping the main circuit breaker whenever switched on. Could you please send an electrician as soon as possible? 
Thank you so much in advance for your kind support!"""

print("Running optimize_prompt_text with Campus-Compressor...")
result = optimize_prompt_text(student_prompt)

print("\n--- RESULTS ---")
print("Original Tokens:", result["tokens_original"])
print("Optimized Tokens:", result["tokens_optimized"])
print("Tokens Saved:", result["tokens_saved"])
print("Efficiency Score:", result["efficiency_score"], "%")
print("Flaws Detected:", result["flaws_detected"])
print("Explanations:", result["explanations"])
print("\n--- OPTIMIZED PROMPT ---")
print(result["optimized_prompt"])

assert result["tokens_saved"] > 0
print("\nTEST PASSED SUCCESSFULLY! Local model is powering PromptLens!")
