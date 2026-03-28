#!/usr/bin/env python3
"""count_min2 - Count-Min Sketch for frequency estimation."""
import sys,hashlib,math
class CountMinSketch:
    def __init__(s,width=1000,depth=7):
        s.width=width;s.depth=depth;s.table=[[0]*width for _ in range(depth)];s.total=0
    def _hash(s,item,i):return int(hashlib.md5(f"{item}:{i}".encode()).hexdigest(),16)%s.width
    def add(s,item,count=1):
        s.total+=count
        for i in range(s.depth):s.table[i][s._hash(item,i)]+=count
    def estimate(s,item):return min(s.table[i][s._hash(item,i)] for i in range(s.depth))
    def heavy_hitters(s,threshold,items):return[(item,s.estimate(item)) for item in items if s.estimate(item)>=threshold]
if __name__=="__main__":
    import random;cms=CountMinSketch(1000,5)
    data=["apple"]*100+["banana"]*50+["cherry"]*10+[f"rare{i}" for i in range(1000)]
    random.shuffle(data)
    for item in data:cms.add(item)
    tests=["apple","banana","cherry","rare0","missing"]
    for t in tests:print(f"  {t}: estimated={cms.estimate(t)}")
    print(f"Total: {cms.total}")
