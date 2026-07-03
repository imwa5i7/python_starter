import re

# -----------------------------
# REGEX PATTERNS + EXPLANATION
# -----------------------------
patterns = {
    r"\$[0-9]+": {
        "description": "Matches dollar amounts with ONLY integers (e.g., $10, $999)",
        "examples": ["$10", "$999", "$0", "$10.99", "$abc","80"]
    },

    r"\$[0-9]+\.[0-9][0-9]": {
        "description": "Matches dollar amounts with exactly 2 decimal places",
        "examples": ["$10.00", "$99.95", "$5", "$10.9", "$100.999"]
    },

    r"(ˆ|\W)\$[0-9]+(\.[0-9][0-9])?\b": {
        "description": "Matches dollar amounts (integer or 2-decimal) with proper boundaries",
        "examples": ["$10", "$10.99", "price $5", "abc$10", "$10.9"]
    },

    r"(ˆ|\W)\$[0-9]{0,3}(\.[0-9][0-9])?\b": {
        "description": "Matches dollar amounts from $0 to $999 with optional cents",
        "examples": ["$0", "$5", "$999.99", "$1000", "$12.5"]
    },

    r"\b[6-9]+ *(GHz|[Gg]igahertz)\b": {
        "description": "Matches frequency values using digits 6–9 followed by GHz/Gigahertz",
        "examples": ["6 GHz", "9 Gigahertz", "66 GHz", "5 GHz", "10 GHz"]
    },

    r"\b[0-9]+(\.[0-9]+)? *(GB|[Gg]igabytes?)": {
        "description": "Matches storage sizes like GB or Gigabytes (integer or decimal)",
        "examples": ["8 GB", "16.5 GB", "1 Gigabyte", "2.75 gigabytes", "GB"]
    }
}


# -----------------------------
# FUNCTION TO TEST REGEX
# -----------------------------
# def test_regex(pattern, test_strings):
#     print("\n" + "="*60)
#     print(f"Regex: {pattern}")
#     print("="*60)

#     for text in test_strings:
#         match = re.search(pattern, text)
#         result = "MATCH" if match else "NO MATCH"
#         print(f"{text:25} -> {result}")

def test_regex(pattern, test_strings, file):

    file.write("\n" + "="*60 + "\n")

    file.write(f"Regex: {pattern}\n")

    file.write("="*60 + "\n")

    for text in test_strings:

        match = re.search(pattern, text)

        result = "MATCH" if match else "NO MATCH"

        file.write(f"{text:25} -> {result}\n")
# -----------------------------
# RUN TESTS
# -----------------------------
# for pattern, info in patterns.items():
#     print("\n🧾 Description:", info["description"])
#     test_regex(pattern, info["examples"])
    
# -----------------------------

# SAVE OUTPUT TO TEXT FILE

# -----------------------------

output_file = "regex_output.txt"

with open(output_file, "w", encoding="utf-8") as f:

    f.write("REGEX LANGUAGE TEST REPORT\n")

    f.write("="*60 + "\n\n")

    for pattern, info in patterns.items():

        f.write("\n🧾 Description: " + info["description"] + "\n")

        test_regex(pattern, info["examples"], f)

print(f"✅ Output saved to {output_file}")
    