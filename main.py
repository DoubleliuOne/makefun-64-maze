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
