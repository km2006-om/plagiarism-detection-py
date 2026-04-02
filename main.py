import os
from difflib import SequenceMatcher

# Get current script directory (important fix)
base_path = os.path.dirname(os.path.abspath(__file__))

file1_path = os.path.join(base_path, "demo1.txt")
file2_path = os.path.join(base_path, "demo2.txt")

# Open files safely
with open(file1_path, 'r', encoding='utf-8') as one_file, \
     open(file2_path, 'r', encoding='utf-8') as two_file:

    data_file1 = one_file.read()
    data_file2 = two_file.read()

    # Calculate similarity
    matches = SequenceMatcher(None, data_file1, data_file2).ratio()

# Convert to percentage
print(f"Plagiarism detected: {matches * 100:.2f}%")