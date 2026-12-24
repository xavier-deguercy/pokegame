class KeyListener:
    """Retient les touches enfoncées, dans l'ordre où elles ont été pressées."""

    def __init__(self):
        self.keys: list[int] = []

    def add_key(self, key: int):
        if key not in self.keys:
            self.keys.append(key)

    def remove_key(self, key: int):
        if key in self.keys:
            self.keys.remove(key)

    def clear(self):
        self.keys.clear()
