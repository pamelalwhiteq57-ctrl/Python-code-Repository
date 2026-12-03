import random
m, n = 1, 6
x, y, z = "春", "江", "月"
words = [x, y, z]
# 1. randint(m, n)：抽一个整数，两个端点都可能取到。
print("randint：", random.randint(m, n))  # 可能是 1～6
# 2. choice(words)：抽一个元素，直接返回这个元素。
print("choice：", random.choice(words))  # 例如 "月"
# 3. random()：取一个满足 0 <= r < 1 的浮点数。
# 只抽一次，把 r 存下来，就能看到是哪一个值触发了判断。
p = 0.3
r = random.random()
print("random：", r)
print("是否触发概率为 30% 的事件：", r < p)
# 4. randrange(m, n, step)：从 range(m, n, step) 中抽一个整数。
step = 2
print("randrange(抽奇数)：", random.randrange(m, n, step))  # 只可能是 1、3、5
# 5. uniform(m, n)：在两个端点之间抽一个浮点数。
print("uniform(随机时长)：", random.uniform(m, n), "秒")
# 二、多次抽取与洗牌
k = 2  # 这次要抽几个
# 6. sample(words, k)：无放回抽样，得到一个新列表。
print("sample：", random.sample(words, k))  # 例如 ['月', '春']
# 7. shuffle(items)：直接打乱传入的列表，返回 None。
items = words.copy()
result = random.shuffle(items)
print("shuffle 前：", words, "shuffle 后：", items, "返回值：", result)
# 8. choices(words, weights=..., k=...)：有放回抽样，可设置权重。
# 三个权重依次对应春、江、月。月每次被抽中的概率为 2 / (1 + 1 + 2)，k为数字
weights = [1, 1, 2]
print("choices 加权抽两个：", random.choices(words, weights=weights, k=k))
# 可能得到 ['月', '月']。即使 k=1，结果也仍是列表。
# 三、重现一次随机过程
s = 42
# 9. seed(s)：把模块的生成器放回同一个起点。
random.seed(s)
first = [random.randint(m, n) for _ in range(3)]
random.seed(s)
second = [random.randint(m, n) for _ in range(3)]
print("seed 两次掷骰：", first, second, first == second)
# 10. Random(s)：创建独立生成器，各自记录进度。
rng_a = random.Random(s)
rng_b = random.Random(s)
a1 = rng_a.random()
a2 = rng_a.random()  # A 已抽了两次，B 还停在起点
b1 = rng_b.random()
print("Random 独立进度：", a1, a2, b1)
print("两个生成器的第一次抽取相同：", a1 == b1)
# 11. getstate()：保存当前进度，相当于抽签前“存档”。
state = random.getstate()
first_word = random.choice(words)
print("getstate 存档后抽到：", first_word)
# 12. setstate(state)：回到存档位置，重复同一次抽取。
random.setstate(state)
replayed_word = random.choice(words)
print("setstate 读档后抽到：", replayed_word)
print("两次令字相同：", first_word == replayed_word)