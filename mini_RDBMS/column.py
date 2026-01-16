class Column:
    def __init__(self, name, col_type, constraints=None):
        self.name = name
        self.type = col_type.upper()
        self.constraints = constraints or []

    def is_primary_key(self):
        return "PRIMARY_KEY" in self.constraints

    def is_unique(self):
        return "UNIQUE" in self.constraints or self.is_primary_key()

