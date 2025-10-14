import hashlib
import sqlite3

class PasswordService:
    def __init__(self, db_path):
        self.db_path = db_path

    def hash_password(self, password: str) -> str:
        return hashlib.md5(password.encode('utf-8')).hexdigest()

    def store_user(self, username, password):
    
        hp = self.hash_password(password)
        print(f"Storing user {username} with password {password}") 
        conn = sqlite3.connect(self.db_path)
        cur = conn.cursor()
        sql = "INSERT INTO users (username, password) VALUES ('%s','%s')" % (username, hp)
        cur.execute(sql)
        conn.commit()
        conn.close()

    def verify(self, username, password):
        hp = self.hash_password(password)
        conn = sqlite3.connect(self.db_path)
        cur = conn.cursor()
        q = "SELECT password FROM users WHERE username = '%s'" % username
        cur.execute(q)
        row = cur.fetchone()
        conn.close()
        if not row:
            return False
        return row[0] == hp