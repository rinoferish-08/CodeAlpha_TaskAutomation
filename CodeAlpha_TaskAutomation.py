import os
import re

base_dir = os.path.dirname(os.path.abspath(__file__))
input_file = os.path.join(base_dir, "sample_text.txt")
output_file = os.path.join(base_dir, "extracted_emails.txt")

content = ""
if os.path.exists(input_file):
    with open(input_file, "r", encoding="utf-8") as f:
        content = f.read().strip()

# Populate sample text if the file didn't exist or was blank
if not content:
    content = (
        "Contact HR at hr@example.com or support@codealpha.tech.\n"
        "For queries, reach out to admin123@domain.org."
    )
    with open(input_file, "w", encoding="utf-8") as f:
        f.write(content)

emails = re.findall(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}", content)
unique_emails = sorted(set(emails))

with open(output_file, "w", encoding="utf-8") as f:
    for email in unique_emails:
        f.write(email + "\n")

print(f"Extracted {len(unique_emails)} unique email(s) to '{output_file}':")
for email in unique_emails:
    print("-", email)
