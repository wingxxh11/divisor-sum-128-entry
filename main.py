import os, math

def check(line):
    value = line - 1
    count = 0
    while value % 2 == 0:
        value //= 2
        count += 1
    for data in range(38):
        if data % line == 0:
            continue
        total = pow(data, value, line)
        if total in (1, line - 1):
            continue
        for data in range(count - 1):
            total = total * total % line
            if total == line - 1:
                break
        else:
            return False
    return True

def find(line, count=1):
    if line % 2 == 0:
        return 2
    data = total = 2
    value = 1
    while value == 1:
        data = (data * data + count) % line
        total = (total * total + count) % line
        total = (total * total + count) % line
        value = math.gcd(data - total, line)
    return value if value < line else find(line, count + 1)

def solve(line):
    if line == 1:
        return 1
    if check(line):
        return line + 1
    value = find(line)
    while not check(value):
        value = find(value)
    total = 1
    while line % value == 0:
        line //= value
        total = total * value + 1
    return total * solve(line)

line = os.listdir("/input")[0]
open("/output/" + line[:-3] + ".out", "w").write("\n".join(
    str(solve(int(value)))
    for value in open("/input/" + line).read().split()[1:]))