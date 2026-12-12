import sys


def solve(data):
    # Large inputs: numpy parses/packs/sorts in C (import cost ~0.25s is
    # only worth paying when the input is big); small inputs stay pure.
    if len(data) > 2_000_000:
        try:
            import numpy as np

            a = np.fromstring(data, dtype=np.int64, sep=" ")
            if a.size >= 2:
                n, m = int(a[0]), int(a[1])
                if n <= 1:
                    return "0" if n == 1 else "-1"
                b = n.bit_length()
                body = a[2:2 + 3 * m]
                if body.size == 3 * m:
                    u, v, w = body[0::3], body[1::3], body[2::3]
                    wmax = int(max(w.max(initial=0), -w.min(initial=0)))
                    if wmax.bit_length() + 2 * b <= 62:
                        keys = (w << (2 * b)) | (u << b) | v
                        return kruskal(n, b, np.sort(keys).tolist())
        except Exception:
            pass
    nums = list(map(int, data.split()))
    if len(nums) < 2:
        return "-1"
    n, m = nums[0], nums[1]
    if n <= 1:
        return "0" if n == 1 else "-1"
    b = n.bit_length()
    it = iter(nums[2:2 + 3 * m])
    edges = sorted(
        (w << (2 * b)) | (u << b) | v
        for u, v, w in zip(it, it, it)
    )
    return kruskal(n, b, edges)


def kruskal(n, b, edges):
    mask = (1 << b) - 1
    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1
    for key in edges:
        v = key & mask
        u = (key >> b) & mask
        ru = u
        while parent[ru] != ru:
            parent[ru] = parent[parent[ru]]
            ru = parent[ru]
        rv = v
        while parent[rv] != rv:
            parent[rv] = parent[parent[rv]]
            rv = parent[rv]
        if ru == rv:
            continue
        if size[ru] < size[rv]:
            ru, rv = rv, ru
        parent[rv] = ru
        size[ru] += size[rv]
        total += key >> (2 * b)
        taken += 1
        if taken == need:
            return str(total)
    return "-1"


def main():
    data = sys.stdin.buffer.read()
    if data.strip():
        sys.stdout.write(solve(data) + "\n")
        return
    # Fallback: file-based harness (/input/<id>.in -> /output/<id>.out).
    import glob
    import os

    files = glob.glob("/input/*.in")
    if files:
        os.makedirs("/output", exist_ok=True)
        for path in files:
            with open(path, "rb") as fh:
                answer = solve(fh.read())
            out = "/output/" + os.path.basename(path)[:-3] + ".out"
            with open(out, "w") as fh:
                fh.write(answer + "\n")
    else:
        sys.stdout.write(solve(data) + "\n")


if __name__ == "__main__":
    main()
