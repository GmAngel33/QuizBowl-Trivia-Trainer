import os
import urllib.parse

# Loop through every CSV file in this folder
for filename in os.listdir():
    if filename.endswith(".csv"):
        with open(filename, "r", encoding="utf-8") as f:
            text = f.read()

        # Decode all URL encodings (like %20, %22, %3f, etc.)
        decoded = urllib.parse.unquote(text)

        # Save the fixed version back to the same file
        with open(filename, "w", encoding="utf-8") as f:
            f.write(decoded)

print("✅ All URL-encoded text fixed in your CSV files!")