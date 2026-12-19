# Question:56
'''
计算一串字符串大小写字母各自数量:
'''
text = input("输入字符串:").strip()
upper_count = 0
lower_count = 0
for char in text:
    if char.isupper():
        upper_count += 1
    elif char.islower():
        lower_count += 1
    else:
        continue
print("大写字母量:", upper_count)
print("小写字母量:", upper_count)
