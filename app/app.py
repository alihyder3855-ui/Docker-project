

from flask import Flask
import mysql.connector

app = Flask(__name__)

@app.route("/")
def home():
    db = mysql.connector.connect(
        host="database",
        user="studentuser",
        password="student123",
        database="company"
    )

    cursor = db.cursor()
    cursor.execute("SELECT 'MySQL Connected Successfully!'")
    result = cursor.fetchone()

    cursor.close()
    db.close()

    return result[0]

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000) 
