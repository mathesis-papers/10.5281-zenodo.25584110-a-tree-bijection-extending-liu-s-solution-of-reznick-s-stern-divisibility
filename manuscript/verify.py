"""Exact checks for the Stern tables and the sharp cutoff. Python 3.9+."""
from collections import defaultdict
from math import gcd
from pathlib import Path
import re

if not __debug__:
    raise SystemExit("Run Python with assertions enabled.")

rows = [line.split("&") for line in Path(__file__).with_name("note.tex").read_text(
    encoding="utf-8").splitlines() if re.match(r"^\d+ &", line)]
assert len(rows) == 26

def pairs(cell):
    found = re.findall(r"\((\d+),(\d+)\)", cell)
    assert found and not re.sub(r"\(\d+,\d+\)|[,$\s\\]", "", cell)
    return [(int(a), int(b)) for a, b in found]

def children(x, d):
    a, b = x
    c = (a + b) % d
    return (a, c), (c, b)

def check_table(block, moduli, sizes):
    for column, d in enumerate(moduli, 1):
        units = [u for u in range(d) if gcd(u, d) == 1]
        states = {(a,b) for a in range(d) for b in range(d) if gcd(a,b,d) == 1}
        label = {}
        for i, row in enumerate(block):
            assert len(row) == 2 + len(moduli) and int(row[0]) == i
            for a, b in pairs(row[column]):
                assert (a,b) in states
                for u in units:
                    x = a*u % d, b*u % d
                    assert x not in label
                    label[x] = i
        assert set(label) == states
        for x, i in label.items():
            assert (x[0] == 0) == (i == 0)
            assert (x[1] == 0) == (i == 1)
            assert ((x[0]+x[1]) % d == 0) == (i == len(block)-1)
            actual = tuple(sorted(label[y] for y in children(x,d)))
            assert pairs(block[i][-1]) == [actual], (d,x,i,actual)
        # Repeatedly split classes by the multiset of the two child classes.
        color = {x:int(x[0] == 0) for x in states}
        for count in sizes:
            ids = {}
            new = {}
            for x in sorted(states):
                key = color[x], tuple(sorted(color[y] for y in children(x,d)))
                new[x] = ids.setdefault(key, len(ids))
            assert len(ids) == count
            color = new
        assert len(set((color[x],label[x]) for x in states)) == len(block)
        print(d, len(states), "primitive pairs,", len(states)//len(units),
              "unit orbits,", len(block), "distinct classes")

check_table(rows[:14], (22,27), (3,4,5,6,9,12,14))
check_table(rows[14:19], (4,5), (3,4,5))
check_table(rows[19:], (6,9,11), (3,4,5,6,7))

# Marked descendants, counted with multiplicity from each table row.
v = [[int(i == 0)] for i in range(14)]
for t, expected in enumerate([3,4,5,6,9,10,13,14]):
    w = []
    for i, row in enumerate(rows[:14]):
        (j,k), = pairs(row[-1])
        w.append(v[i] + [v[j][t] + v[k][t]])
    v = w
    assert len(set(map(tuple, v))) == expected
assert v[2][:8] == v[9][:8] and (v[2][8], v[9][8]) == (8,12)
print("Depth 8 distinguishes the 14 rows. Depth 7 merges rows 2 and 9.")

# Direct recursion, including n=0 and excluding n=2**r.
s = [0,1]
for n in range(2, 2**14):
    k = n//2
    s.append(s[k] + (s[k+1] if n%2 else 0))
assert [n for n in range(1,256) if s[n]%22 == 0] == [141,177,207,243]
assert [n for n in range(1,256) if s[n]%27 == 0] == [155,167,217,229]
vectors = {d:tuple(sum(a%d == 0 for a in s[:2**r]) for r in range(15))
           for d in range(2,129)}

def ties(r):
    classes = defaultdict(list)
    for d,v in vectors.items():
        classes[v[:r+1]].append(d)
    return [g for g in classes.values() if len(g)>1]

families = [[4,5], [6,9,11], [22,27]]
near = [[90,120], [93,98], [94,121]]
assert ties(13) == families + near and ties(14) == families
assert [(vectors[d][14],vectors[e][14]) for d,e in near] == [(53,49),(113,121),(129,141)]
assert (vectors[8][5],vectors[6][5]) == (3,1)
print("Ties through depth 14:", ties(14))
for d,e in near:
    print(d,e,"agree through depth 13:", *vectors[d][:14],
          "and separate at 14:",vectors[d][14],vectors[e][14])
