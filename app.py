from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)

DATABASE = "football.db"


def get_connection():
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    return connection


@app.route("/")
def home():
    return jsonify({
        "message": "Welcome to Football Manager Backend Pro"
    })


@app.route("/players", methods=["GET"])
def get_players():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM players")
    players = cursor.fetchall()

    connection.close()

    result = []

    for player in players:
        result.append({
            "id": player["id"],
            "name": player["name"],
            "position": player["position"],
            "rating": player["rating"]
        })

    return jsonify(result)


@app.route("/players", methods=["POST"])
def add_player():
    data = request.get_json()

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        """
        INSERT INTO players(name, position, rating)
        VALUES (?, ?, ?)
        """,
        (
            data["name"],
            data["position"],
            data["rating"]
        )
    )

    connection.commit()
    connection.close()

    return jsonify({
        "message": "Player added successfully!"
    })


if __name__ == "__main__":
    app.run(debug=True)            "name": player["name"],
            "position": player["position"],
            "rating": player["rating"]
        })

    return jsonify(result)


@app.route("/players", methods=["POST"])
def add_player():
    data = request.get_json()

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        """
        INSERT INTO players(name, position, rating)
        VALUES (?, ?, ?)
        """,
        (
            data["name"],
            data["position"],
            data["rating"]
        )
    )

    connection.commit()
    connection.close()

    return jsonify({
        "message": "Player added successfully!"
    })


if __name__ == "__main__":
    app.run(debug=True)
