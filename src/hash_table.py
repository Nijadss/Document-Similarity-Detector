class HashNode:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.next = None


class HashTable:
    def __init__(self, capacity=101):
        self.capacity = capacity
        self.buckets = [None] * capacity
        self.size = 0
        self.collision_count = 0

    def _hash(self, key):
        """
        Polynomial rolling hash for strings.
        """
        hash_value = 0
        prime = 31
        for ch in str(key):
            hash_value = (hash_value * prime + ord(ch)) % self.capacity
        return hash_value

    def put(self, key, value):
        index = self._hash(key)
        head = self.buckets[index]

        if head is None:
            self.buckets[index] = HashNode(key, value)
            self.size += 1
            return

        current = head
        while current is not None:
            if current.key == key:
                current.value = value
                return
            if current.next is None:
                break
            current = current.next

        self.collision_count += 1
        current.next = HashNode(key, value)
        self.size += 1

    def get(self, key):
        index = self._hash(key)
        current = self.buckets[index]
        while current is not None:
            if current.key == key:
                return current.value
            current = current.next
        return None

    def contains(self, key):
        return self.get(key) is not None

    def increment(self, key, amount=1):
        current_value = self.get(key)
        if current_value is None:
            self.put(key, amount)
        else:
            self.put(key, current_value + amount)

    def keys(self):
        result = []
        for bucket in self.buckets:
            current = bucket
            while current is not None:
                result.append(current.key)
                current = current.next
        return result

    def items(self):
        result = []
        for bucket in self.buckets:
            current = bucket
            while current is not None:
                result.append((current.key, current.value))
                current = current.next
        return result

    def bucket_lengths(self):
        lengths = []
        for bucket in self.buckets:
            length = 0
            current = bucket
            while current is not None:
                length += 1
                current = current.next
            lengths.append(length)
        return lengths

    def stats(self):
        lengths = self.bucket_lengths()
        used_buckets = 0
        max_bucket = 0
        for length in lengths:
            if length > 0:
                used_buckets += 1
            if length > max_bucket:
                max_bucket = length

        load_factor = self.size / self.capacity
        return {
            "capacity": self.capacity,
            "entries": self.size,
            "used_buckets": used_buckets,
            "load_factor": load_factor,
            "collisions": self.collision_count,
            "max_bucket_size": max_bucket,
        }
