import sys
import mysql.connector


class DBhelper:

    def __init__(self):
        try:
            self.conn = mysql.connector.connect(host='localhost', user='root', password='',
                                                database='hit-db-demo')
            self.mycursor = self.conn.cursor()
        except:
            print("Some error occured. Could not connect to DataBase")
            sys.exit(0)
        else:
            print("Connected to Database")

    def register(self, name, email, password):
        try:
            self.mycursor.execute("""
            INSERT INTO users (id, name, email, password) VALUES (NULL, '{}', '{}', '{}');
            """.format(name, email, password))
            self.conn.commit()
        except Exception as e:
            print("Error:", e)   # just to debug if needed
            return -1
        else:
            return 1

    def search(self, email, password):

        self.mycursor.execute("""
        SELECT * FROM users WHERE email LIKE '{}' AND password LIKE '{}'
        """.format(email,password))

        data = self.mycursor.fetchall()

        return data
