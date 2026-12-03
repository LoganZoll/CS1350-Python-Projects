import re

text = """
Project due 2026-12-10. Exam on 2026-12-15,
grades posted by 2026-12-20. Meet in room 2026-A at 12-30.
"""

def find_dates(text):
    return re.findall(r"\d\d\d\d-\d\d-\d\d", text)

print(find_dates(text))

print(find_dates("no dates here"))