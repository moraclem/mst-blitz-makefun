import os

def main():
    names = os.listdir('/input')
    name = names[0]
    with open('/input/' + name, 'rb') as f:
        data = f.read()
    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1]
    if n == 1:
        out = '0'
    else:
        # edges as (weight, u, v), built with C-level slicing/zip instead of
        # a Python-level loop. Self-loops stay in the list but can never be
        # accepted (find(u) == find(v) for u == v), so no filter pass needed.
        edges = list(zip(nums[4::3], nums[2::3], nums[3::3]))
        edges.sort()
        parent = list(range(n))
        size = [1] * n
        total = 0
        taken = 0
        need = n - 1
        for w, u, v in edges:
            # find root of u with path compression (halving)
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
                total += w
                taken += 1
                if taken == need:
                    break
        out = str(total) if taken == need else '-1'
    stem = name[:-3] if name.endswith('.in') else name
    os.makedirs('/output', exist_ok=True)
    with open('/output/' + stem + '.out', 'w') as f:
        f.write(out + '\n')

main()
