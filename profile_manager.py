import sqlite3

class ProfileManager:
    def __init__(self, db_path="profiles.db"):
        self.conn = sqlite3.connect(db_path)
        self.cursor = self.conn.cursor()
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS profiles (
                name TEXT PRIMARY KEY,
                grade TEXT,
                location TEXT,
                interests TEXT,
                goal TEXT,
                past_queries TEXT
            )
        """)
        self.conn.commit()

    def login_or_create(self, name):
        self.cursor.execute("SELECT * FROM profiles WHERE name = ?", (name,))
        profile = self.cursor.fetchone()
        if profile:
            return {"status": "logged_in", "profile": profile}
        else:
            return {"status": "new_user"}

    def create_profile(self, name, grade, location, interests, goal):
        self.cursor.execute("""
            INSERT INTO profiles (name, grade, location, interests, goal, past_queries)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (name, grade, location, interests, goal, ""))
        self.conn.commit()
        return {"status": "created", "name": name}

    def update_queries(self, name, new_query):
        self.cursor.execute("SELECT past_queries FROM profiles WHERE name = ?", (name,))
        current = self.cursor.fetchone()
        if current:
            updated = (current[0] + ";" + new_query) if current[0] else new_query
            self.cursor.execute("UPDATE profiles SET past_queries = ? WHERE name = ?", (updated, name))
            self.conn.commit()
