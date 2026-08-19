from flask import Flask, jsonify, request


app = Flask(__name__)

# Данные намеренно хранятся в списке Python: это задание без базы данных.
movies = [
    {"id": 1, "title": "Interstellar", "year": 2014, "rating": 8.7},
    {"id": 2, "title": "Inception", "year": 2010, "rating": 8.8},
    {"id": 3, "title": "The Matrix", "year": 1999, "rating": 8.7},
    {"id": 4, "title": "Dune", "year": 2021, "rating": 8.0},
    {"id": 5, "title": "Arrival", "year": 2016, "rating": 7.9},
]


@app.route("/")
def home():
    return jsonify({"project": "Movies API", "status": "running"})


@app.route("/movies")
def get_movies():
    return jsonify(movies)


@app.route("/movies/<int:movie_id>")
def get_movie(movie_id):
    for movie in movies:
        if movie["id"] == movie_id:
            return jsonify(movie)
    return jsonify({"error": "Movie not found"}), 404


@app.route("/hello/<name>")
def hello(name):
    return jsonify({"message": f"Hello, {name}"})


@app.route("/calculate/<operation>/<int:a>/<int:b>")
def calculate(operation, a, b):
    if operation == "add":
        result = a + b
    elif operation == "subtract":
        result = a - b
    elif operation == "multiply":
        result = a * b
    elif operation == "divide":
        if b == 0:
            return jsonify({"error": "Division by zero is not allowed"}), 400
        result = a / b
    else:
        return jsonify({"error": "Unknown operation. Use add, subtract, multiply or divide"}), 400

    return jsonify({"operation": operation, "a": a, "b": b, "result": result})


@app.route("/search")
def search_movies():
    title = request.args.get("title", "").strip()
    if not title:
        return jsonify([])

    title_lower = title.lower()
    result = [movie for movie in movies if title_lower in movie["title"].lower()]
    return jsonify(result)


@app.route("/movies/filter")
def filter_movies():
    min_rating = request.args.get("min_rating", default=0, type=float)
    result = [movie for movie in movies if movie["rating"] >= min_rating]
    return jsonify(result)


if __name__ == "__main__":
    app.run(debug=True)
