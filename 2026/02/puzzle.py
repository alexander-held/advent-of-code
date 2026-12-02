import fileinput

x = [line.strip() for line in fileinput.input()][0]

colors = "roygbv"
distance = lambda a, b: (colors.index(b) - colors.index(a) - 1) % 6 + 1

print(f"part 1: {sum(distance(a, b) for a, b in zip("r" + x, x))}")

remaining = list(x)
cur = "r"
total_dist = 0
while remaining:
    target = max(remaining, key=lambda n: distance(cur, n))
    total_dist += distance(cur, target)
    remaining.remove(target)
    cur = target

print(f"part 2: {total_dist}")
