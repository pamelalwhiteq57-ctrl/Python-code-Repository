"""
正则表达式练习
1. 匹配 Email 地址。
2. 匹配网址 URL。
3. 判断账号是否合法：以字母开头，长度为 5～16 字节，只允许字母、数字和下划线。
4. 匹配国内电话号码，例如 0571-87655322、001-87666622、920-209642-964。
5. 匹配腾讯 QQ 号。
6. 匹配中国邮政编码（6 位数字）。
7. 匹配身份证号码（15 位或 18 位）。
8. 匹配 IP 地址。
9. 匹配由同一组三个字符连续重复两次构成的单词，例如 carcar、barbar。
"""
import re
match_mail_address = re.compile(r"\w+(?:[-+.]\w+)*@\w+(?:[-.]\w+)*", flags=re.A)
match_URL = re.compile(r"[a-zA-Z]+://\S+")
match_is_legal = re.compile(r"^[a-z][a-z0-9_]{4,15}", flags=re.I)
match_domestic_telephone = re.compile(r"\d{3,4}-\d{6,8}-\d{3,4}|\d{3,4}-\d{6,8}")
match_qq_number = re.compile(r"[1-9][0-9]{4,}")
match_postal_code = re.compile(r"\b([0-9]{6})\b")
match_ID = re.compile(r"[0-9]{18}|[0-9]{15}")
match_ipv4 = re.compile(r"[1-9]{1,3}\.[0-9]{1,3}\.[0-9]{1,3}\.[0-9]{1,3}")
mathc_solo_words = re.compile(r"(\w{3})\1")