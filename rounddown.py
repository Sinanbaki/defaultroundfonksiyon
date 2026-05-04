def round_down(x):
    i = int(x)
    if x < 0 and x != i:
        return i - 1
    return i

print(round_down(891.86))
print(round_down(-32.74))