class AtomicVar:
    def __init__(self, value):
        self._value = value
        self._stack = []

    @property
    def value(self):
        return self._value

    def set(self, new_value):
        self._value = new_value

    def begin(self):
        self._stack.append(self._value)

    def commit(self):
        if not self._stack:
            raise RuntimeError("No transaction to commit")
        self._stack.pop()

    def rollback(self):
        if not self._stack:
            raise RuntimeError("No transaction to rollback")
        self._value = self._stack.pop()
