import requests
from bs4 import BeautifulSoup
import pandas as pd


url = "https://imsciences.edu.pk/faculty/"

# Request page
response = requests.get(url)
response.raise_for_status()

# Parse HTML
soup = BeautifulSoup(response.text, "html.parser")

tab1 = soup.find("div", id="tab1")

if tab1:
    with open("tab1.html", "w", encoding="utf-8") as f:
        f.write(tab1.prettify())

    print("Saved to tab1.html")


divs = tab1.find_all("div", class_="col-sm-3")

# check if list is not empty
if divs:
    print(f"Found {len(divs)} divs")

    # get first div
    first_div = divs[0]

    # print HTML
    print(first_div.prettify())

    # save to file
    with open("first_div.html", "w", encoding="utf-8") as f:
        f.write(first_div.prettify())

    print("First div saved as first_div.html")
else:
    print("No divs found with class col-sm-3")
    
faculty_data = []
for div in divs:

    # -------- NAME --------

    h5 = div.find("h5")

    name = h5.get_text(strip=True) if h5 else None

    # -------- ROLE + ADDITIONAL ROLE --------

    span = div.find("span")

    role = None

    additional_role = None

    if span:

        parts = list(span.stripped_strings)

        role = parts[0] if len(parts) > 0 else None

        additional_role = parts[1] if len(parts) > 1 else None

    faculty_data.append({

        "Name": name,

        "Role": role,

        "Additional Role": additional_role

    })

# Create DataFrame

df = pd.DataFrame(faculty_data)
df = df.dropna(how="all")

print(df.head())

# Saving the DataFrame to both xlsx and csv.

df.to_csv("faculty_clean.csv", index=False)

df.to_excel("faculty_clean.xlsx", index=False)