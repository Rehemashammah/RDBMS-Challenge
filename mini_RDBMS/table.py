from column import Column
from index import Index


class Table:
    def __init__(self, name, column_definitions):
        self.name = name
        self.columns = []
        self.rows = []
        self.indexes = {}
        self.primary_key = None

        self._create_schema(column_definitions)

    def _create_schema(self, column_definitions):
        for col_def in column_definitions:
            column = Column(
                name=col_def["name"],
                col_type=col_def["type"],
                constraints=col_def.get("constraints", [])
            )

            self.columns.append(column)

            if column.is_primary_key():
                if self.primary_key is not None:
                    raise ValueError("Multiple primary keys not allowed")

                self.primary_key = column.name
                self.indexes[column.name] = Index(column.name, unique=True)

            elif column.is_unique():
                self.indexes[column.name] = Index(column.name, unique=True)

    def insert(self, values):
        if len(values) != len(self.columns):
            raise ValueError("Column count does not match value count")

        row = {}

        for column, value in zip(self.columns, values):
            if column.type == "INT" and not isinstance(value, int):
                raise ValueError(f"Expected INT for column {column.name}")

            if column.type == "TEXT" and not isinstance(value, str):
                raise ValueError(f"Expected TEXT for column {column.name}")

            row[column.name] = value

        for col_name, index in self.indexes.items():
            index.insert(row[col_name], row)

        self.rows.append(row)

    def select(self, columns=None, where=None):
        if columns is None:
            columns = [col.name for col in self.columns]

        if where:
            col_name, value = where

            if col_name in self.indexes:
                row = self.indexes[col_name].get(value)
                rows = [row] if row else []
            else:
                rows = [r for r in self.rows if r.get(col_name) == value]
        else:
            rows = self.rows

        results = []
        for row in rows:
            projected = {col: row[col] for col in columns}
            results.append(projected)

        return results

    def delete(self, where):
        col_name, value = where
        rows_to_delete = [r for r in self.rows if r.get(col_name) == value]

        for row in rows_to_delete:
            for index in self.indexes.values():
                index.delete(row[index.column_name])

            self.rows.remove(row)
