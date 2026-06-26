import pandas as pd

print("=== Task 1: Casing Transformations ===")
strings = pd.Series(['python', 'pandas', 'data science', 'machine learning', 'ai workspace'])
print("Original Text Series:\n", strings)

# Transform text to uppercase using the .str accessor shortcut
uppercased = strings.str.upper()
print("\nUppercased Series:\n", uppercased)


print("\n=== Task 2: Character Slicing/Extraction ===")
text_series = pd.Series(['Alpha', 'Bravo', 'Charlie', 'Delta', 'Echo'])
print("Original Strings:\n", text_series)

# Slice out the first 3 characters using standard indexing boundaries
extracted_chars = text_series.str[:3]
print("\nExtracted First Three Letters:\n", extracted_chars)