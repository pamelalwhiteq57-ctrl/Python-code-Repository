import re
text = "abc, Abc, ABC"
m = re.search(r"abc", text, flags=re.I)  # 返回Match对象
print(m.group())
text2 = "老大电话是19182160246，他还有一个电话是13219940259，他喜欢数字025，他的座机是：0571-52152166"
m = re.search(r"(\d{4})-(\d{8})", text2)
print(m.group(1, 2))
text3 = "aBc, abcd, Abc, ABC"
result1 = re.sub(r"abc", "***", text3, flags=re.I)
print(result1)
result2 = re.subn(r"abc", "***", text3, flags=re.I)
print(result2)
text4 = "foo,bar ; baz / qux"
print(re.split(r"\s*[,;/](\s*)", text4))