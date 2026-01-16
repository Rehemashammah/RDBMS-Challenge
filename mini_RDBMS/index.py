class Index:
    def __init__(self, column_name, unique=False):
        self.column_name = column_name
        self.unique = unique
        self.map = {}

    def insert(self, key, row):
        if self.unique and key in self.map:
            raise ValueError(
                f"Duplicate value '{key}' for unique column '{self.column_name}'"
            )
        self.map[key] = row

    def delete(self, key):
        if key in self.map:
            del self.map[key]

    def get(self, key):
        return self.map.get(key)
