#!/usr/bin/env python3
"""Hash map with separate chaining."""
class HashMap:
    def __init__(self,size=16):self.size=size;self.buckets=[[] for _ in range(size)]
    def _hash(self,key):return hash(key)%self.size
    def put(self,key,value):
        bucket=self.buckets[self._hash(key)]
        for i,(k,v) in enumerate(bucket):
            if k==key:bucket[i]=(key,value);return
        bucket.append((key,value))
    def get(self,key,default=None):
        for k,v in self.buckets[self._hash(key)]:
            if k==key:return v
        return default
