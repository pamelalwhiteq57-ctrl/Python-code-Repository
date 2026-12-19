# Question:55
'''
手机马赛克(把中间四位换位*)
'''
def mask_phone(p:str) -> str:
    if len(p) != 11:
        return "长度不对\n"
    if not p.isdigit():
        return "格式不对\n"
    return p[:3] + "*" * 4 + p[7:]
num = input("输入手机号:").strip()
print(mask_phone(num))
