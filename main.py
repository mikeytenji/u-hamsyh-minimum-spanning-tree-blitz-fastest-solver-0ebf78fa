from json import loads
from os import listdir

_TABLE = bytes.maketrans(b" " + bytes((10,)), b",,")
_LF = chr(10)


def main():
    name = listdir("/input")[0]
    with open("/input/" + name, "rb") as f:
        data = f.read()
    try:
        nums = loads(b"[" + data.rstrip().translate(_TABLE) + b"]")
    except ValueError:
        nums = list(map(int, data.split()))
    n = nums[0]
    if n == 1:
        with open("/output/" + name[:-3] + ".out", "w") as f:
            f.write("0" + _LF)
        return
    us = nums[2::3]
    vs = nums[3::3]
    ws = nums[4::3]
    order = sorted(range(len(ws)), key=ws.__getitem__)
    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1
    for i in order:
        u = us[i]
        v = vs[i]
        ru = u
        while parent[ru] != ru:
            parent[ru] = parent[parent[ru]]
            ru = parent[ru]
        rv = v
        while parent[rv] != rv:
            parent[rv] = parent[parent[rv]]
            rv = parent[rv]
        if ru != rv:
            if size[ru] < size[rv]:
                ru, rv = rv, ru
            parent[rv] = ru
            size[ru] += size[rv]
            total += ws[i]
            taken += 1
            if taken == need:
                break
    ans = total if taken == need else -1
    with open("/output/" + name[:-3] + ".out", "w") as f:
        f.write(str(ans) + _LF)


main()
