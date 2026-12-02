from flask import Flask, render_template, request, jsonify

import database

app = Flask(__name__)
database.init_db()


@app.route("/")
def index():
    users = database.get_users()
    available_count = sum(1 for u in users if u["available"])
    return render_template("index.html", users=users, available_count=available_count)


@app.route("/api/users/<int:user_id>/availability", methods=["POST"])
def update_availability(user_id):
    data = request.get_json(silent=True) or {}
    if not isinstance(data.get("available"), bool):
        return jsonify(error="'available' must be true or false"), 400
    if not database.set_availability(user_id, data["available"]):
        return jsonify(error="User not found"), 404
    users = database.get_users()
    return jsonify(
        id=user_id,
        available=data["available"],
        available_count=sum(1 for u in users if u["available"]),
        total=len(users),
    )


if __name__ == "__main__":
    app.run(debug=True)
