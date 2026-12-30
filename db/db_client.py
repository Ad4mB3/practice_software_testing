import mysql.connector


class DatabaseClient:
    def __init__(self):
        self.connection = mysql.connector.connect(
            host="localhost",
            port=3306,
            database="toolshop",
            user="user",
            password="root",
            autocommit=True,
        )

    def get_user_by_email(self, email: str) -> dict | None:
        cursor = self.connection.cursor(dictionary=True)
        query = "SELECT id, first_name, last_name, email, password, phone FROM users WHERE email = %s"
        cursor.execute(query, (email,))
        result = cursor.fetchone()
        cursor.close()
        return result

    def close(self):
        if self.connection.is_connected():
            self.connection.close()




