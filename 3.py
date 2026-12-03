def solve(part1: bool):
    grid = [[c == "#" for c in line.strip()] for line in open("input.txt")]

    h, w = len(grid), len(grid[0])
    ans = 0
    for i in range(h):
        for j in range(w):
            if grid[i][j]:
                for d in range(1, min(h - i, w - j)):
                    if grid[i + d][j] and grid[i][j + d] and grid[i + d][j + d]:
                        ans += 1

                if not part1:
                    for d in range(2, h - i):
                        for rot in range(1, d):
                            if j - rot >= 0 and j + d - rot < w:
                                if (grid[i + d - rot][j - rot] and grid[i + rot][j + d - rot] and grid[i + d][j + d - 2 * rot]):
                                    ans += 1
    print(ans)
    

if __name__ == '__main__':
    solve(True)
    solve(False)