class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = {}
        from collections import deque
        self.dq = deque([])
        

    def get(self, key: int) -> int:
        value = self.cache.get(key, -1)
        #update the cache and the dq
        if value!=-1: self.put(key, value)
        return value

        

    def put(self, key: int, value: int) -> None:
        if key in self.cache.keys():
            self.cache[key] = value
            #update the dq
            self.dq.remove(key)
            self.dq.append(key)
        else:
            if len(self.dq) == self.capacity:
                key_to_pop = self.dq.popleft()
                self.cache.pop(key_to_pop)
            self.dq.append(key)
            self.cache[key] = value


        
