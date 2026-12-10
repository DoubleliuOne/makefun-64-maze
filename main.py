import sys, os
from collections import deque

def read_input():
    try:
        names = os.listdir('/input')
        if names:
            with open('/input/' + names[0], 'rb') as f:
                return f.read(), names[0]
    except OSError:
        pass
    return sys.stdin.buffer.read(), None

def write_output(text, name):
    if name:
        try:
            os.makedirs('/output', exist_ok=True)
            base = name[:-3] if name.endswith('.in') else name
            with open('/output/' + base + '.out', 'w') as f:
                f.write(text)
            return
        except OSError:
            pass
    sys.stdout.write(text)

def solve_maze(grid, R, C):
    # grid: bytes of length R*C
    start = grid.find(83)  # 'S'
    target = grid.find(69)  # 'E'
    if start < 0 or target < 0:
        return -1
    # Bidirectional BFS: expand the smaller frontier from S and E alternately.
    # dist values are signed: positive = reached from S (dist+1), negative = from E.
    dist = [0] * (R * C)
    dist[start] = 1
    dist[target] = -1
    front_s = [start]
    front_e = [target]
    depth_s = 0
    depth_e = 0
    wall = 35  # '#'
    last_row_start = (R - 1) * C
    while front_s and front_e:
        if len(front_s) <= len(front_e):
            depth_s += 1
            nxt = []
            for u in front_s:
                col = u % C
                for v in (u-1 if col > 0 else -1, u+1 if col < C-1 else -1,
                          u-C if u >= C else -1, u+C if u < last_row_start else -1):
                    if v < 0 or grid[v] == wall:
                        continue
                    dv = dist[v]
                    if dv < 0:
                        return depth_s + (-dv - 1)
                    if dv == 0:
                        dist[v] = depth_s + 1
                        nxt.append(v)
            front_s = nxt
        else:
            depth_e += 1
            nxt = []
            for u in front_e:
                col = u % C
                for v in (u-1 if col > 0 else -1, u+1 if col < C-1 else -1,
                          u-C if u >= C else -1, u+C if u < last_row_start else -1):
                    if v < 0 or grid[v] == wall:
                        continue
                    dv = dist[v]
                    if dv > 0:
                        return depth_e + (dv - 1)
                    if dv == 0:
                        dist[v] = -(depth_e + 1)
                        nxt.append(v)
            front_e = nxt
    return -1

def solve_maze_plain(grid, R, C):
    start = grid.find(83)
    target = grid.find(69)
    if start < 0 or target < 0:
        return -1
    dist = [-1] * (R * C)
    dist[start] = 0
    q = deque([start])
    wall = 35  # '#'
    last_row_start = (R - 1) * C
    while q:
        u = q.popleft()
        d = dist[u] + 1
        col = u % C
        # left
        if col > 0:
            v = u - 1
            if dist[v] < 0 and grid[v] != wall:
                if v == target: return d
                dist[v] = d; q.append(v)
        # right
        if col < C - 1:
            v = u + 1
            if dist[v] < 0 and grid[v] != wall:
                if v == target: return d
                dist[v] = d; q.append(v)
        # up
        if u >= C:
            v = u - C
            if dist[v] < 0 and grid[v] != wall:
                if v == target: return d
                dist[v] = d; q.append(v)
        # down
        if u < last_row_start:
            v = u + C
            if dist[v] < 0 and grid[v] != wall:
                if v == target: return d
                dist[v] = d; q.append(v)
    return -1

def main():
    raw, name = read_input()
    lines = raw.split(b'\n')
    if not lines:
        return
    pos = 0
    # skip possible BOM/empty
    while pos < len(lines) and lines[pos].strip() == b'':
        pos += 1
    T = int(lines[pos]); pos += 1
    out = []
    for _ in range(T):
        while pos < len(lines) and lines[pos].strip() == b'':
            pos += 1
        parts = lines[pos].split(); pos += 1
        R = int(parts[0]); C = int(parts[1])
        rows = []
        for _ in range(R):
            row = lines[pos].rstrip(b'\r'); pos += 1
            if len(row) < C:
                row = row + b'.' * (C - len(row))
            rows.append(row[:C])
        grid = b''.join(rows)
        out.append(str(solve_maze(grid, R, C)))
    write_output("\n".join(out) + "\n", name)

if __name__ == "__main__":
    main()
