import math

seed = "nhvfdcbj"
password_start = 1241
password_length = 16

def next_step(s, i):
    t = ""
    for j in range(i + 1):
        t = s[i + j] + t
    return t

s = seed
i = 0

while len(s) < password_start + password_length:
    s += next_step(s, i)
    i += 1

print(s[password_start - 1 : password_start - 1 + password_length])

seed = "nhvfdcbj"
password_start = 1241 + 100000000000000
password_length = 16

# finds n such that n(n-1)/2 \le j < n(n+1)/2
def get_n(j):
    return math.floor((math.sqrt(8 * j + 1) + 1) / 2)

def get_char(i):
    if i < len(seed):
        return seed[i]
    n = get_n(i - len(seed))
    return get_char(2 * n - 2 + len(seed) + n * (n - 1) // 2 - i)

s = ""
for i in range(password_length):
    s += get_char(password_start + i - 1)

print(s)
