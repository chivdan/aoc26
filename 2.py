def solve(part1: bool):
    wp = "roygbv"
    d = 0
    pos = 0
    prog = open("input.txt").read()

    if not part1:
        new_prog = "r" * prog.count("r")
        for c in "vbgyo":
            new_prog += c * prog.count(c)
        prog = new_prog

    for i in prog:
        pos_of_i = wp.find(i)
        if pos_of_i == pos:
            d += len(wp)
        elif pos_of_i > pos:
            d += pos_of_i - pos
        elif pos_of_i < pos:
            d += len(wp) - (pos - pos_of_i)
        pos = pos_of_i
    print(d)

if __name__ == '__main__':
    solve(True)
    solve(False)