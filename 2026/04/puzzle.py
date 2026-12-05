import fileinput

x = [line.strip() for line in fileinput.input()]


def num_instructions(line):
    # make instructions increasingly longer until one matches
    for len_ins in range(1, len(line) + 1):
        # match implies at each shift all characters are the same or ?
        if all(len(set(line[idx::len_ins]) - {"?"}) <= 1 for idx in range(len_ins)):
            return len_ins


print(f"part 1: {sum(num_instructions(line) for line in x)}")
print(f"part 2: {num_instructions(''.join(x))}")
