import fileinput
from itertools import permutations

x = [line.strip() for line in fileinput.input()]

nsquares_p1 = 0
nsquares_p2 = 0
cor = set((i, j) for i, l in enumerate(x) for j, c in enumerate(l) if c == "#")
# get two-corner pairs, calculate distances, check for complete square in one quadrant
for (ay, ax), (by, bx) in permutations(cor, 2):
    dx = bx - ax
    dy = by - ay
    if dx > 0 and dy >= 0 and (ay + dx, ax - dy) in cor and (by + dx, bx - dy) in cor:
        nsquares_p1 += dy == 0
        nsquares_p2 += 1


print(f"part 1: {nsquares_p1}")
print(f"part 2: {nsquares_p2}")
