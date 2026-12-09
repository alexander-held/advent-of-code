import fileinput
from math import isqrt

x = [line.strip().split()[-1] for line in fileinput.input()]

seed, start, length = x[0], int(x[1]), int(x[2])


def source_for_idx(idx):
    # total length of string is starting length + N(N+1)/2 (+1, +2, +3, ...)
    # find the step that added the specific index by solving the quadratic equation
    nstep = (isqrt(1 + 8 * (idx - len(seed))) + 1) // 2
    # lower edge added by this step
    lo = len(seed) + ((nstep - 1) * (nstep)) // 2
    offset = idx - lo  # offset from start of newly added part
    # nstep copies reversed string from index nstep-1 to 2*nstep-2
    return 2 * nstep - 2 - offset  # index source


def get_password(shift=0):
    pw = ""
    for idx in range(start + shift - 1, start + shift + length - 1):
        while idx >= len(seed):
            idx = source_for_idx(idx)
        pw += seed[idx]
    return pw


print(f"part 1: {get_password()}")
print(f"part 2: {get_password(shift=100000000000000)}")
