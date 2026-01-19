from database import Database
from sql_parser import SQLParser


class REPL:
    def __init__(self):
        self.db = Database()
        self.parser = SQLParser()

    def run(self):
        print("Mini RDBMS — type 'exit' to quit")

        while True:
            try:
                query = input("db> ")

                if query.lower() == "exit":
                    break

                command = self.parser.parse(query)
                self.execute(command)

            except Exception as e:
                print("Error:", e)

    def execute(self, command):
        action = command["action"]

        if action == "CREATE":
            self.db.create_table(
                command["table"],
                command["columns"]
            )
            print("Table created.")

        elif action == "INSERT":
            table = self.db.get_table(command["table"])
            table.insert(command["values"])
            print("Row inserted.")

        elif action == "SELECT":
            table = self.db.get_table(command["table"])
            results = table.select(
                columns=command["columns"],
                where=command["where"]
            )
            for row in results:
                print(row)

        elif action == "DELETE":
            table = self.db.get_table(command["table"])
            table.delete(command["where"])
            print("Row deleted.")



if __name__ == "__main__":
    repl = REPL()
    repl.run()
