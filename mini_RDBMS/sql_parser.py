import re


class SQLParser:
    def parse(self, query):
        query = query.strip().rstrip(";")

        if query.upper().startswith("CREATE TABLE"):
            return self._parse_create(query)

        if query.upper().startswith("INSERT INTO"):
            return self._parse_insert(query)

        if query.upper().startswith("SELECT"):
            return self._parse_select(query)

        if query.upper().startswith("DELETE FROM"):
            return self._parse_delete(query)

        raise ValueError("Unsupported SQL command")

    # ---------------- CREATE TABLE ----------------

    def _parse_create(self, query):
        match = re.match(
            r"CREATE TABLE (\w+)\s*\((.+)\)",
            query,
            re.IGNORECASE
        )
        if not match:
            raise ValueError("Invalid CREATE TABLE syntax")

        table_name = match.group(1)
        columns_raw = match.group(2)

        columns = []
        for col in columns_raw.split(","):
            parts = col.strip().split()
            col_name = parts[0]
            col_type = parts[1]
            constraints = []

            if "PRIMARY" in parts:
                constraints.append("PRIMARY_KEY")
            if "UNIQUE" in parts:
                constraints.append("UNIQUE")

            columns.append({
                "name": col_name,
                "type": col_type,
                "constraints": constraints
            })

        return {
            "action": "CREATE",
            "table": table_name,
            "columns": columns
        }

    # ---------------- INSERT ----------------

    def _parse_insert(self, query):
        match = re.match(
            r"INSERT INTO (\w+)\s*VALUES\s*\((.+)\)",
            query,
            re.IGNORECASE
        )
        if not match:
            raise ValueError("Invalid INSERT syntax")

        table = match.group(1)
        values_raw = match.group(2)

        values = []
        for v in values_raw.split(","):
            v = v.strip()
            if v.startswith("'") and v.endswith("'"):
                values.append(v[1:-1])
            else:
                values.append(int(v))

        return {
            "action": "INSERT",
            "table": table,
            "values": values
        }

    # ---------------- SELECT ----------------

    def _parse_select(self, query):
        match = re.match(
            r"SELECT (.+) FROM (\w+)( WHERE (.+))?",
            query,
            re.IGNORECASE
        )
        if not match:
            raise ValueError("Invalid SELECT syntax")

        columns = match.group(1)
        table = match.group(2)
        where_raw = match.group(4)

        columns = None if columns == "*" else [
            c.strip() for c in columns.split(",")
        ]

        where = None
        if where_raw:
            col, value = where_raw.split("=")
            col = col.strip()
            value = value.strip()
            if value.startswith("'"):
                value = value[1:-1]
            else:
                value = int(value)
            where = (col, value)

        return {
            "action": "SELECT",
            "table": table,
            "columns": columns,
            "where": where
        }

    # ---------------- DELETE ----------------

    def _parse_delete(self, query):
        match = re.match(
            r"DELETE FROM (\w+) WHERE (.+)",
            query,
            re.IGNORECASE
        )
        if not match:
            raise ValueError("Invalid DELETE syntax")

        table = match.group(1)
        col, value = match.group(2).split("=")
        col = col.strip()
        value = value.strip()

        if value.startswith("'"):
            value = value[1:-1]
        else:
            value = int(value)

        return {
            "action": "DELETE",
            "table": table,
            "where": (col, value)
        }
