from collections import deque

def parse_buttons(buttons: list[str]):
    for b in buttons:
        if len(b) == 1:
            yield ("append", b)
        elif b.startswith("*"):
            yield ("mul", int(b[1:]))
        elif b.startswith("/"):
            yield ("div", int(b[1:]))
        elif "->" in b:
            src, dst = b.split("->")
            yield ("rep", (src, dst))
        elif b == "oct":
            yield ("oct", None)
        elif b == "bksp":
            yield ("bksp", None)


def transform(n: str, buttons: list, part1: bool) -> set[str]:
    results = set()
    val = int(n)
    
    for op, arg in buttons:
        if op == "append":
            res = arg if n == "0" else n + arg
        elif op == "mul":
            res = str(val * arg)
        elif op == "div":
            res = str(val // arg)
        elif op == "rep":
            res = n.replace(arg[0], arg[1])
        elif op == "oct":
            res = oct(val)[2:]
        elif op == "bksp":
            res = "0" if len(n) == 1 else n[:-1]
            
        if not part1 and len(res) > 4:
            res = n
            
        results.add(res)
    return results


def solve(part1: bool):
    with open("input.txt") as f:
        buttons = list(parse_buttons([w.strip()[1:-1] for w in f.read().split()]))

    if part1:
        nums = {"0"}
        for _ in range(3):
            next_nums = set()
            for n in nums:
                next_nums.update(transform(n, buttons, part1))
            nums = next_nums
        print(sum(int(v) for v in nums))
        
    else:
        # BFS: transform all unique numbers we can reach

        nums = {"0"}
        queue = deque(["0"])
        
        while queue:
            n = queue.popleft()
            for nxt in transform(n, buttons, part1):
                if nxt not in nums:
                    nums.add(nxt)
                    queue.append(nxt)
                    
        print(sum(int(v) for v in nums))

if __name__ == '__main__':
    solve(True)
    solve(False)