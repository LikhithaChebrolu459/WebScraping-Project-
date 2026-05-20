

!pip install -q scrapy

from scrapy import Selector
import requests

# Dictionary of known UWindsor program contact pages
# Each program maps to (URL, optional filter word)
programs = {
    "mom":                   ("https://www.uwindsor.ca/business/337/administration", "Master of Management"),
    "mm":                    ("https://www.uwindsor.ca/business/337/administration", "Master of Management"),
    "master of management":  ("https://www.uwindsor.ca/business/337/administration", "Master of Management"),

    "mba":                   ("https://www.uwindsor.ca/business/337/administration", "MBA"),
    "mem":                   ("https://www.uwindsor.ca/business/337/administration", "Master of Engineering Management"),
    "odette":                ("https://www.uwindsor.ca/business/337/administration", ""),

    "education":             ("https://www.uwindsor.ca/education/contact", ""),
}

# Ask the user
keyword = input("Enter a program name (e.g. MEM, MOM, MBA, Odette): ").lower().strip()

if keyword not in programs:
    print("Search results not found")
else:
    url, filter_text = programs[keyword]
    response = requests.get(url)
    sel = Selector(text=response.text)

    found = False
    for p in sel.css('p'):

        # If a filter is set, skip paragraphs that don't mention it
        if filter_text:
            text = ' '.join(p.css('::text').getall())
            if filter_text.lower() not in text.lower():
                continue

        name  = p.css('strong::text').get()
        email = p.css('a::text').get()

        # Get all text lines in this paragraph
        lines = [t.strip() for t in p.css('::text').getall() if t.strip()]

        designation = ""
        for line in lines:
            if line != name and "@" not in line:
                designation = line
                break

        if name and email and "@uwindsor.ca" in email:
            print("Name :", name)
            print("Designation:", designation)
            print("Email:", email)
            print()
            found = True

    if not found:
        print("Search results not found")

