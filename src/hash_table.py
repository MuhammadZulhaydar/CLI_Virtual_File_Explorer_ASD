class HashTable:
    def __init__(self, capacity=8):
        self.capacity = capacity
        self.size = 0
        self.load_factor = 0.75
        self.buckets = [[] for _ in range(self.capacity)]

    def hash(self, key):
        total = 0
        for char in str(key):
            total = (total * 31 + ord(char)) % self.capacity
        return total

    def insert(self, key, value):
        index = self.hash(key)
        bucket = self.buckets[index]

        for i, item in enumerate(bucket):
            if item[0] == key:
                bucket[i] = (key, value)
                return

        if (self.size + 1) / self.capacity > self.load_factor:
            self._resize()
            index = self.hash(key)
            bucket = self.buckets[index]

        bucket.append((key, value))
        self.size += 1

    def search(self, key):
        index = self.hash(key)
        for k, v in self.buckets[index]:
            if k == key:
                return v
        return None

    def delete(self, key):
        index = self.hash(key)
        bucket = self.buckets[index]
        for item in bucket:
            if item[0] == key:
                bucket.remove(item)
                self.size -= 1
                return True
        return False

    def _resize(self):
        old_buckets = self.buckets
        self.capacity *= 2
        self.buckets = [[] for _ in range(self.capacity)]
        self.size = 0

        for bucket in old_buckets:
            for key, value in bucket:
                self.insert(key, value)
