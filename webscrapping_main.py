from bs4 import BeautifulSoup
import requests
import re



def printHeader(title):

    print("\n" + "=" * 60)

    print(title)

    print("=" * 60)


URL = "https://keithgalli.github.io/web-scraping/example.html"

res = requests.get(URL)

print(res.content)

soup = BeautifulSoup(res.content,features="lxml")

print(soup.prettify)

headers = soup.find("h2")
printHeader("Find")
print(headers)
printHeader("Find All")
headers = soup.find_all("h2")
print(headers)
printHeader("")
first_header = soup.find(["h1", "h2"])
print(first_header)
headers = soup.find_all(["h1","h2"])
print(headers)
printHeader("")
print(soup.prettify)
printHeader("")

paragraphs = soup.find_all("p",attrs={"id":"paragraph-id"})
print(paragraphs)
printHeader("")

body = soup.find('body')
print("_______Body_______")
print(body)
div = body.find('div')
print("_______Div_______")
print(div)
header = div.find('h1')
print("_______Header_______")
print(header)

printHeader("Regular Expressions")
paragraphs = soup.find_all("p", string=re.compile("Some",re.IGNORECASE))
print(paragraphs)
headers = soup.find_all("h2", string=re.compile("(H|h)eader")) 
print(headers)
printHeader("Prettify")
print(soup.body.prettify())
printHeader("Select")
content = soup.select("div p")
print(content)

paragraphs = soup.select("h2 + p")
print(paragraphs)