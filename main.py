import os

get = os.getenv
inp = get('MAKEFUN_INPUT_DIR', '/input')
outd = get('MAKEFUN_OUTPUT_DIR', '/output')
name = os.listdir(inp)[0]
with open(inp + '/' + name, 'rb') as fh:
    lines = fh.read().split(b'\n')
# Byte -> '1' for an open cell, '0' for a wall.  Joined with a wall
# byte between rows and read as a binary number, each cell becomes one
# bit of a big integer, so a whole BFS layer expands with a few
# C-level shifts of that integer.
TABLE = b'1' * 35 + b'0' + b'1' * 220
t = int(lines[0])
idx = 1
ans = []
for _ in range(t):
    r, c = map(int, lines[idx].split()); idx += 1
    grid = b'#'.join(lines[idx:idx + r]); idx += r
    s = grid.find(b'S'); e = grid.find(b'E')
    open_mask = int(grid.translate(TABLE), 2)
    step = c + 1
    last = len(grid) - 1
    fa = 1 << (last - s)
    fb = 1 << (last - e)
    va = fa
    vb = fb
    da = db = 0
    found = -1
    # Bidirectional layer BFS; expand whichever frontier is smaller.
    # The first frontier to touch the other side's visited set gives
    # the exact distance da + db.
    while fa and fb:
        if fa.bit_count() <= fb.bit_count():
            fa = ((fa << 1) | (fa >> 1) | (fa << step) | (fa >> step)) & open_mask & ~va
            da += 1
            if fa & vb:
                found = da + db
                break
            va |= fa
        else:
            fb = ((fb << 1) | (fb >> 1) | (fb << step) | (fb >> step)) & open_mask & ~vb
            db += 1
            if fb & va:
                found = da + db
                break
            vb |= fb
    ans.append(str(found))
out = outd + '/' + name[:-2] + 'out'
try:
    os.makedirs(outd, exist_ok=True)
except OSError:
    pass
with open(out, 'w') as fh:
    fh.write('\n'.join(ans))
try:
    os.chmod(out, 0o644)
except OSError:
    pass
