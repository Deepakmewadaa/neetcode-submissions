class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.size = 0
        self.h={}
        self.time = 0
    def get(self, key: int) -> int:
        if key in self.h:
            self.h[key][1] = self.time
            self.time+=1
            return self.h[key][0]
        else:
            return -1
    def put(self, key: int, value: int) -> None:
        if key in self.h:
            self.h[key] = [value, self.time]
            self.time+=1
        elif self.size < self.capacity:
            self.h[key]=[value, self.time]
            self.time+=1
            self.size+=1
        else:
            mini = float('inf')
            mini_key = -1
            for k, v in self.h.items():
                if v[1]<mini:
                    mini = v[1]
                    mini_key = k
            self.h.pop(mini_key)
            self.h[key]=[value, self.time]
            self.time+=1
