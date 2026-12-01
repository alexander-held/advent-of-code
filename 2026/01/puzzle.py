import fileinput
from collections import Counter
from math import prod

x = Counter([line for line in fileinput.input()]).most_common()

print(f"part 1: {prod([int(v[0]) for v in x[:3]])}")
print(f"part 2: {prod([int(v[0]) for v in x[-3:]])}")
