def solve(part1: bool):
    
    cnt = [[0, i] for i in range(1000)]
    for s in open("input.txt"):
        i = int(s)
        cnt[i][0] += 1

    cnt = sorted(cnt, reverse=part1)

    if not part1:
        cnt = [[count, i] for count, i in cnt if count > 0]

    print(cnt[0][1] * cnt[1][1] * cnt[2][1])

if __name__ == '__main__':
    solve(True)
    solve(False)