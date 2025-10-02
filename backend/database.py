import sqlite3

# Singleton Database
class Database:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(Database, cls).__new__(cls)
            cls._instance.conn = sqlite3.connect("notes.db", check_same_thread=False)
            cls._instance.cursor = cls._instance.conn.cursor()
            cls._instance.cursor.execute(
                "CREATE TABLE IF NOT EXISTS notes (id INTEGER PRIMARY KEY AUTOINCREMENT, content TEXT)"
            )
            cls._instance.conn.commit()
        return cls._instance

    def add_note(self, content):
        self.cursor.execute("INSERT INTO notes (content) VALUES (?)", (content,))
        self.conn.commit()

    def get_notes(self):
        self.cursor.execute("SELECT * FROM notes")
        return self.cursor.fetchall()
