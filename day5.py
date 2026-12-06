import re

def time_to_int(time):
    n = 0
    for i in range(len(time)):
        n += 10 ** i * time[len(time) - 1 - i]
    return n

def int_to_time(n):
    return list(map(int, str(n)))

def time_append(current_time, a):
    if current_time == [0]:
        return [a]
    new_time = current_time.copy()
    new_time.append(a)
    return new_time

def time_multiply(current_time, a):
    n = time_to_int(current_time)
    n *= a
    return int_to_time(n)

def time_divide(current_time, a):
    n = time_to_int(current_time)
    n //= a
    return int_to_time(n)

def time_replace(current_time, a, b):
    return [b if d == a else d for d in current_time]

def time_oct(current_time):
    return int_to_time(int(f"{time_to_int(current_time):o}"))

def time_bksp(current_time):
    if len(current_time) == 1:
        return [0]
    return current_time[:-1]

types = [0, 1, 2, 3, 4, 5]
# 0: append
# 1: multiply
# 2: divide
# 3: replace
# 4: oct
# 5: bksp

def interpret_buttons(s):
    buttons = re.findall(r"\[(.*?)\]", s)
    functions = []
    for button in buttons:
        if "*" in button:
            functions.append((1, int(button[1:])))
        elif "/" in button:
            functions.append((2, int(button[1:])))
        elif "-" in button:
            functions.append((3, list(map(int, button.split("->")))))
        elif "o" in button:
            functions.append((4, 0))
        elif "b" in button:
            functions.append((5, 0))
        else:
            functions.append((0, int(button)))
    return functions

def sum_possibilities_one(s):
    functions = interpret_buttons(s)
    times = {0}
    done_times = set()
    for i in range(3):
        new_times = set()
        for n in times:
            time = int_to_time(n)
            for j, arg in functions:
                if j == 0:
                    new_time = time_to_int(time_append(time, arg))
                elif j == 1:
                    new_time = time_to_int(time_multiply(time, arg))
                elif j == 2:
                    new_time = time_to_int(time_divide(time, arg))
                elif j == 3:
                    new_time = time_to_int(time_replace(time, arg[0], arg[1]))
                elif j == 4:
                    new_time = time_to_int(time_oct(time))
                elif j == 5:
                    new_time = time_to_int(time_bksp(time))
                new_times.add(new_time)
            done_times.add(n)
        times = (new_times - done_times).copy()
    return sum(times | done_times)

def sum_possibilities_two(s):
    functions = interpret_buttons(s)
    times = {0}
    done_times = set()
    while times:
        new_times = set()
        for n in times:
            time = int_to_time(n)
            for j, arg in functions:
                if j == 0 and len(time) < 4:
                    new_time = time_to_int(time_append(time, arg))
                elif j == 1 and n * arg < 10000:
                    new_time = time_to_int(time_multiply(time, arg))
                elif j == 2:
                    new_time = time_to_int(time_divide(time, arg))
                elif j == 3:
                    new_time = time_to_int(time_replace(time, arg[0], arg[1]))
                elif j == 4 and n < 4096:
                    new_time = time_to_int(time_oct(time))
                elif j == 5:
                    new_time = time_to_int(time_bksp(time))
                new_times.add(new_time)
            done_times.add(n)
        times = (new_times - done_times).copy()
    return sum(done_times)

buttons = "[/3] [*9] [9] [*7] [bksp] [oct] [0->3] [1->9] [7]"

print(sum_possibilities_one(buttons))
print(sum_possibilities_two(buttons))

