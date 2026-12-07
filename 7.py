import sympy

def solve(part1: bool):
    g = dict()
    for line in open("input.txt"):
        s = line.strip().split()
        l = s[0]
        # we have a multigraph, which is important for part2
        if l not in g:
            g[l] = []
        if "at" in line:
            c = tuple(int(v) for v in s[-1].split(","))
            g[l].append(("at", c))
        elif "from" in line:
            r = s[-1]
            offset = tuple(int(v) for v in s[2].replace("+", "").split(","))
            g[l].append(("from", offset, r))
        elif "between" in line:
            g[l].append(("between", s[3], s[-1]))
    
    def dfs(loc: str) -> tuple[int, int]:
        if loc not in g:
            return None
        for edge in g[loc]:
            if edge[0] == "at":
                return edge[1]
            elif edge[0] == "from":
                off_x, off_y = edge[1]    
                c = dfs(edge[2])
                if c is None:
                    continue
                x, y = c
                return x + off_x, y + off_y
            elif edge[0] == "between":
                c0 = dfs(edge[1])
                c1 = dfs(edge[2])
                if c0 is None or c1 is None:
                    continue
                x0, y0 = c0
                x1, y1 = c1
                return (x0 + x1) // 2, (y0 + y1) //2
        return None

    if part1:          
        x, y = dfs("SHOVEL")
        print(f"{x},{y}")
        return  

    # For part2, X is not directly defined, so just dfs("X") fails due to missing edges.
    # We have to figure it out based on indirect information about other nodes.
    # Notice that the rules defined can be interpreted as a system of linear equations.

    syms = {}
    # introduce a pair of x, y variables for each node
    def var(name: str):
        if name not in syms:
            syms[name] = (sympy.Symbol(f"{name}_x"), sympy.Symbol(f"{name}_y"))
        return syms[name]

    # build a system of linear equations via lhs = 0
    eqs = []
    for l, edges in g.items():
        lx, ly = var(l)
        for edge in edges:
            if edge[0] == "at":
                x, y = edge[1]
                # lx = x; ly = y
                eqs.extend([lx - x, ly - y])
            elif edge[0] == "from":
                (dx, dy), r = edge[1], edge[2]
                rx, ry = var(r)
                # lx = rx + dx; ly = ry + dy
                eqs.extend([lx - rx - dx, ly - ry - dy])
            elif edge[0] == "between":
                _, r1, r2 = edge
                r1x, r1y = var(r1)
                r2x, r2y = var(r2)
                # 2*lx = r1x + r2x; 2*ly = r1y + r2y
                eqs.extend([2 * lx - r1x - r2x, 2 * ly - r1y - r2y])

    all_vars = [v for pair in syms.values() for v in pair]
    sol = list(sympy.linsolve(eqs, all_vars))[0]
    
    X_x, X_y = var("X")
    print(f"{sol[all_vars.index(X_x)]},{sol[all_vars.index(X_y)]}")


if __name__ == '__main__':
    solve(True)
    solve(False)