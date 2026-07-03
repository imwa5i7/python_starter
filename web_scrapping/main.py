import sys
import requests
from bs4 import BeautifulSoup
import pandas as pd

URL = "https://imsciences.edu.pk/faculty/"


def exit_program(message):
    print(f"[ERROR] {message}")
    sys.exit(1)


# -----------------------------
# 1. Request Page Safely
# -----------------------------
try:
    response = requests.get(URL, timeout=10)
    response.raise_for_status()
except requests.exceptions.RequestException as e:
    exit_program(f"Failed to fetch page: {e}")


# -----------------------------
# 2. Parse HTML
# -----------------------------
soup = BeautifulSoup(response.text, "html.parser")

tab1 = soup.find("div", id="tab1")

if not tab1:
    exit_program("tab1 div not found. Page structure may have changed or content is loaded via JS.")


# Optional debug save
with open("tab1.html", "w", encoding="utf-8") as f:
    f.write(tab1.prettify())

print("[INFO] tab1 saved successfully")


# -----------------------------
# 3. Extract Faculty Cards
# -----------------------------
divs = tab1.find_all("div", class_="col-sm-3")

if not divs:
    exit_program("No faculty divs found (col-sm-3).")


print(f"[INFO] Found {len(divs)} faculty cards")


# -----------------------------
# 4. Parse Data
# -----------------------------
faculty_data = []

for div in divs:

    # ---- Name ----
    h5 = div.find("h5")
    name = h5.get_text(strip=True) if h5 else None

    # ---- Role + Additional Role ----
    span = div.find("span")

    role = None
    additional_role = None

    if span:
        parts = list(span.stripped_strings)

        if len(parts) > 0:
            role = parts[0]
        if len(parts) > 1:
            additional_role = parts[1]

    # Skip completely empty entries
    if not name and not role and not additional_role:
        continue

    faculty_data.append({
        "Name": name,
        "Role": role,
        "Additional Role": additional_role
    })


# -----------------------------
# 5. Create DataFrame
# -----------------------------
df = pd.DataFrame(faculty_data)

if df.empty:
    exit_program("DataFrame is empty after parsing.")


# -----------------------------
# 6. Clean Data
# -----------------------------
df = df.dropna(how="all")

df["Name"] = df["Name"].str.replace(r"\s+", " ", regex=True).str.strip()
df["Role"] = df["Role"].str.replace(r"\s+", " ", regex=True).str.strip()
df["Additional Role"] = df["Additional Role"].str.replace(r"\s+", " ", regex=True).str.strip()


# -----------------------------
# 7. Save Output
# -----------------------------
csv_file = "faculty_clean.csv"
excel_file = "faculty_clean.xlsx"

df.to_csv(csv_file, index=False)
df.to_excel(excel_file, index=False)

print(f"[SUCCESS] Saved CSV → {csv_file}")
print(f"[SUCCESS] Saved Excel → {excel_file}")
print(f"[SUCCESS] Total records → {len(df)}")

print(df.head())