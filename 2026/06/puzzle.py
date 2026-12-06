import fileinput
from collections import defaultdict

x = [line.strip() for line in fileinput.input()]

conn = defaultdict(list)  # light: [neighbors]

for line in x:
    l, r = line.split("-")
    for rr in r.split(","):
        conn[l].append(rr)
        conn[rr].append(l)


# pick a corner and follow the edge for the first row
len_grid = int(len(conn) ** 0.5)
row = [next(l for l, r in conn.items() if len(r) == 2)]
while len(row) < len_grid:
    row.append(next(c for c in conn[row[-1]] if c not in row and len(conn[c]) <= 3))

# place neighbors of previous row to build remaining rows
rows = [row]
seen = set(row)
while len(rows) < len_grid:
    rows.append([next(c for c in conn[prev] if c not in seen) for prev in rows[-1]])
    seen.update(rows[-1])


grid = {c: (i, j) for i, r in enumerate(rows) for j, c in enumerate(r)}
pos = {"1": [47, 30], "2": [29, 59], "3": [56, 35]}  # positions for each ID
# transpose rows/columns if needed to match x/y convention
if abs(grid["2"][0] - grid["1"][0]) != abs(pos["2"][0] - pos["1"][0]):
    grid = {c: (j, i) for c, (i, j) in grid.items()}

x_stretch = (pos["2"][0] - pos["1"][0]) // (grid["2"][0] - grid["1"][0])
y_stretch = (pos["2"][1] - pos["1"][1]) // (grid["2"][1] - grid["1"][1])


def new_pos(light_id):
    x_new = pos["1"][0] + (grid[light_id][0] - grid["1"][0]) * x_stretch
    y_new = pos["1"][1] + (grid[light_id][1] - grid["1"][1]) * y_stretch
    return [x_new, y_new]


assert new_pos("3") == pos["3"]  # ensure point 3 is constructed correctly
pos_2026 = new_pos("2026")

print(f"part 1: {rows[len_grid//2][len_grid//2]}")
print(f"part 2: {pos_2026[0]},{pos_2026[1]}")
