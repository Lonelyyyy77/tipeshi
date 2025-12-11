class Cyclic:
    def __init__(self, data):
        self.data = list(data)
        self.i = 0

    def __iter__(self):
        return self

    def __next__(self):
        if not self.data:
            raise StopIteration
        v = self.data[self.i]
        self.i = (self.i + 1) % len(self.data)
        return v

    def shift(self, n):
        self.i = (self.i + n) % len(self.data)

    def insert(self, x):
        self.data.insert(self.i, x)

    def remove(self):
        if self.data:
            del self.data[self.i % len(self.data)]
            self.i %= len(self.data or [1])
