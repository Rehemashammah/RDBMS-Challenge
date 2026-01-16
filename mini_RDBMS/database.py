from table import Table


class Database:
    def __init__(self):
        self.tables = {}

    def create_table(self, name, column_definitions):
        if name in self.tables:
            raise ValueError(f"Table '{name}' already exists")

        self.tables[name] = Table(name, column_definitions)

    def get_table(self, name):
        if name not in self.tables:
            raise ValueError(f"Table '{name}' does not exist")
        return self.tables[name]
