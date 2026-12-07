import fileinput
import re
import sympy

x = [line.strip() for line in fileinput.input()]

# # more manual approach for part 1 (below can solve both parts)
# def get_location(name):
#     line = next(l for l in x if l.split()[0] == name)
#     if "at" in line:
#         return tuple(map(int, re.findall(r"-?\d+", line)))
#     elif "from" in line:
#         ref = get_location(line.split()[-1])
#         dx, dy = map(int, re.findall(r"-?\d+", line))
#         return ref[0] + dx, ref[1] + dy
#     elif "between" in line:
#         ref1, ref2 = map(get_location, re.findall(r"between (\w+) and (\w+)", line)[0])
#         return (ref2[0] + ref1[0]) // 2, (ref2[1] + ref1[1]) // 2
#
# p1 = get_location("SHOVEL")
# print(f"part 1: {p1[0]},{p1[1]}")

names = sorted(set(w for l in x for w in re.findall(r"[A-Z]+", l)))
symbols = dict((n, sympy.symbols(n)) for n in names)
equations = []
for line in x:
    if " at " in line:
        px, py = map(int, re.findall(r"-?\d+", line))
        equations.append(symbols[line.split()[0]] - px - py * sympy.I)
    elif " from " in line:
        px, py = map(int, re.findall(r"-?\d+", line))
        c1, c2 = symbols[line.split()[0]], symbols[line.split()[-1]]
        equations.append(c1 - c2 - px - py * sympy.I)
    elif " between " in line:
        c1, c2, c3 = [symbols[c] for c in re.findall(r"[A-Z]+", line)]
        equations.append(c1 - (c2 + c3) / 2)

A, b = sympy.linear_eq_to_matrix(equations, symbols.values())
res = sympy.solve_linear_system(A.row_join(b), *symbols.values())

print(f"part 1: {sympy.re(res[symbols['SHOVEL']])},{sympy.im(res[symbols['SHOVEL']])}")
print(f"part 2: {sympy.re(res[symbols['X']])},{sympy.im(res[symbols['X']])}")
