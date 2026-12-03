import sys
import os
sys.path.insert(0, os.path.abspath("E:/Major project"))

from app.campus_compressor import compress_with_local_model

test_text = "Respected Sir, good morning. I am extremely sorry to disturb you. My roll number is 0801CS231088. The geyser in the 2nd floor bathroom of Hostel Block B has stopped working and is tripping the main circuit breaker. Please send an electrician. Thank you!"

print("Testing compress_with_local_model...")
res = compress_with_local_model(test_text)
print("SUCCESS!")
print("COMPRESSED RESULT:")
print(res)
