def min_pattern_len(w: str) -> int:
    n = len(w)
    for pattern_len in range(1, n + 1):
        valid = True
        # check if we can make it with this pattern length
        for rest in range(pattern_len):
            chars = {w[i] for i in range(rest, n, pattern_len) if w[i] != "?"}
            if len(chars) > 1:
                valid = False
                break
        if valid:
            return pattern_len
    return n

def solve_1():
    ans = 0
    for w in open("input.txt"):
        w = w.strip()
        if not w:
            continue
        ans += min_pattern_len(w)
    print(ans)

def solve_2():
    barcode = "".join([w.strip() for w in open("input.txt")])
    print(min_pattern_len(barcode))
        

if __name__ == '__main__':
    solve_1()
    solve_2()