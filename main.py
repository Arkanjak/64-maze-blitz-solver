import os
import sys

_TABLE = bytes.maketrans(b"#.\nSE", b"01011")


def solve(data):
    find = data.find
    lf = find(10)
    t = int(data[:lf])
    pos = lf + 1
    out = []
    append = out.append
    table = _TABLE
    for _ in range(t):
        sp = find(32, pos)
        lf = find(10, sp)
        width = int(data[sp + 1:lf]) + 1
        start = lf + 1
        size = int(data[pos:sp]) * width
        grid = data[start:start + size]
        pos = start + size

        gfind = grid.find
        remaining = int(grid.translate(table), 2)
        s_bit = 1 << (size - 1 - gfind(83))
        e_bit = 1 << (size - 1 - gfind(69))
        remaining ^= s_bit | e_bit
        front_a = s_bit
        front_b = e_bit
        visited_a = s_bit
        visited_b = e_bit
        step = 0
        answer = -1
        while True:
            neigh = (front_a << 1) | (front_a >> 1) | (front_a << width) | (front_a >> width)
            step += 1
            if neigh & visited_b:
                answer = step
                break
            front_a = neigh & remaining
            if not front_a:
                break
            remaining ^= front_a
            visited_a |= front_a

            neigh = (front_b << 1) | (front_b >> 1) | (front_b << width) | (front_b >> width)
            step += 1
            if neigh & visited_a:
                answer = step
                break
            front_b = neigh & remaining
            if not front_b:
                break
            remaining ^= front_b
            visited_b |= front_b
        append(str(answer))
    return ("\n".join(out) + "\n").encode()


def main():
    name = None
    try:
        for entry in os.listdir("/input"):
            if entry.endswith(".in"):
                name = entry
                break
    except OSError:
        name = None
    if name is not None:
        with open("/input/" + name, "rb") as fh:
            data = fh.read()
        result = solve(data)
        os.makedirs("/output", exist_ok=True)
        with open("/output/" + name[:-3] + ".out", "wb") as fh:
            fh.write(result)
    else:
        data = sys.stdin.buffer.read()
        if data:
            sys.stdout.buffer.write(solve(data))


if __name__ == "__main__":
    main()
