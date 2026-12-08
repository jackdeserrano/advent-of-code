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

# split the resulting string into blocks, 0th block having length len(seed) 
# and the nth block having length n * (n + 1) / 2. say you want the character 
# at index i. determine which block you're in. say it's block n. block n consists 
# of the (n - 1)th through (n - 1) + (n - 1) = 2 * n - 2 th characters but in 
# reverse order. since you're in block n, i = len(seed) + (n - 1) * n / 2 + j for
# some j, and this means that the character at index i is the same as the character 
# at index 2 * n - 2 - j, which in terms of i is 2 * n - 2 + len(seed) + (n - 1) * n / 2 - i, 
# and this is less than i. repeating this process will get us to the 0th block, the seed. 
# i'm sure you can optimize it but just do this for each index you want and concatenate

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
