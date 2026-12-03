import sys
import os
sys.path.insert(0, os.path.abspath("E:/Major project"))

from app.campus_compressor import compress_with_local_model

anonymous_prompt = """Respected Sir, good morning. I am very sorry to trouble you during your busy schedule. 
The water cooler on the 2nd floor of Academic Block 1 is dispensing muddy water with a foul smell since yesterday morning 
and we students cannot drink it. Kindly send someone to check and clean the filter as soon as possible. 
Thank you so much for your kind help!"""

print("Testing prompt with NO name and NO roll number:")
print("[INPUT]:", anonymous_prompt)
res = compress_with_local_model(anonymous_prompt)
print("\n[OUTPUT]:", res)
