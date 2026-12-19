# Question:54
'''
给定一个数字k，计算k在0到n中出现的次数
'''
def count_digit_occurrences(k:int, n:int) -> int:
    count = 0
    if n <= 0:
        return
    while n > 0:
        k = str(k)
        n = str(n)
        if k in n:
            count += 1
            n = int(n)
            n -= 1
        else:
            n = int(n)
            n -= 1
    return count
k = int(input("请输入k:").strip())
n = int(input("请输入n:").strip())
print("出现次数为:", count_digit_occurrences(k, n) ,"次")
