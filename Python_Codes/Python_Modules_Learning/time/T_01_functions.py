import time
t = time.localtime()
print(t.tm_wday)
s = time.ctime()
print(s)
u = time.gmtime()
print(u)

# 把上面的本地时间 t 按指定格式转成字符串
fmt = "%Y-%m-%d %H:%M:%S"  # 年-月-日 时:分:秒
print(time.strftime(fmt, t))
