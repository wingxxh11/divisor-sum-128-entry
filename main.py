import os
from math import gcd


def is_prime(number):
    value = number - 1
    count = 0
    while value % 2 == 0:
        value //= 2
        count += 1
    for base in [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37]:
        if base % number == 0:
            continue
        result = pow(base, value, number)
        if result in (1, number - 1):
            continue
        for _ in range(count - 1):
            result = result * result % number
            if result == number - 1:
                break
        else:
            return False
    return True


def find_factor(number):
    if number % 2 == 0:
        return 2
    step = 1
    while True:
        slow = fast = 2
        divisor = 1
        while divisor == 1:
            slow = (slow * slow + step) % number
            fast = (fast * fast + step) % number
            fast = (fast * fast + step) % number
            divisor = gcd(abs(slow - fast), number)
        if divisor < number:
            return divisor
        step += 1


def add_factors(number, factors):
    if number == 1:
        return
    if is_prime(number):
        factors[number] = factors.get(number, 0) + 1
        return
    divisor = find_factor(number)
    add_factors(divisor, factors)
    add_factors(number // divisor, factors)


def divisor_sum(number):
    factors = {}
    add_factors(number, factors)
    total = 1
    for prime, count in factors.items():
        total *= (prime ** (count + 1) - 1) // (prime - 1)
    return total


file = os.listdir("/input")[0]
with open("/input/" + file) as data:
    values = [int(line) for line in data.read().split()]
lines = [str(divisor_sum(value)) for value in values[1:]]
with open("/output/" + file[:-3] + ".out", "w") as data:
    data.write("\n".join(lines))
