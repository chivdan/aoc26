from collections import deque

def bfs_distance(g: dict[str, set[str]], start: str, target: str) -> int:
    if start == target:
        return 0
    visited = {start}
    queue = deque([(start, 0)])
    while queue:
        u, d = queue.popleft()
        for v in g[u]:
            if v == target:
                return d + 1
            if v not in visited:
                visited.add(v)
                queue.append((v, d + 1))
    raise ValueError("Target unreachable")

def find_coordinates(
    g: dict[str, set[str]],
    known: list[tuple[str, int, int]],
    target: str, 
) -> tuple[int, int]:
    # find distances from known nodes to target
    circles = []
    for node_id, x, y in known:
        d = bfs_distance(g, node_id, target)
        circles.append((x, y, d))

    x0, y0, d0 = circles[0]
    candidates = set()
    for dx in range(-d0, d0 + 1):
        rem = d0 - abs(dx)
        candidates.add((x0 + dx, y0 + rem))
        candidates.add((x0 + dx, y0 - rem))

    matches = [
        (x, y) for (x, y) in candidates
        if all(abs(x - kx) + abs(y - ky) == kd for kx, ky, kd in circles[1:])
    ]

    return matches

def solve(part1: bool):
    g = dict()
    for line in open("input.txt"):
        l, r = line.strip().split("-")
        if "," in r:
            r = r.split(",")
        else:
            r = {r}
        if l in g:
            g[l] = g[l].union(r)
        else:
            g[l] = set(r)
        
        for v in r:
            if v in g:
                g[v].add(l)
            else:
                g[v] = {l}

    # part1 solution is the node with max distance from the boundary (nodes with degree < 4)
    dist = dict()
    source = dict()
   
    queue = deque()
    
    # start from boundary nodes
    for s in [v for v in g if len(g[v]) < 4]:
        dist[s] = 0
        source[s] = s
        queue.append(s)
    
    while queue:
        u = queue.popleft()
        next_dist = dist[u] + 1
        src = source[u]
        
        for v in g[u]:
            if v not in dist:
                dist[v] = next_dist
                source[v] = src
                queue.append(v)
    
    max_len = max(dist.values())
    center_id = [v for v in dist if dist[v] == max_len][0]

    if part1:
        print(center_id)
        return

    coord = [("1", 47, 30),
             ("2", 29, 59),
             ("3", 56, 35)]

    # there might be several symmetrical solutions, we should be ok with the first
    print(find_coordinates(g, coord, "2026")[0])

if __name__ == '__main__':
    solve(True)
    solve(False)
