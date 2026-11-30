import re
text1 = "a1,b2,c3"
text2 = "4d, 5e, 6f"
print(re.findall(r"(?<=\w)\d", text1))
print(re.findall(r"(?<!\w)\d", text1))
print(re.findall(r"\d(?=\w)", text2))
print(re.findall(r"\d(?!\w)", text2))