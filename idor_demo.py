import os

from flask import Flask, jsonify
from flask_login import LoginManager, UserMixin, login_required

app = Flask(__name__)
app.secret_key = os.environ["FLASK_SECRET_KEY"]

login_manager = LoginManager()
login_manager.init_app(app)


class User(UserMixin):
    def __init__(self, user_id: str):
        self.id = user_id


USERS_DB = {
    "alice": User("alice"),
    "bob": User("bob"),
}

# Mock persistence layer: order_id -> order record (each owned by a user_id).
ORDERS_DB = {
    "1001": {"order_id": "1001", "user_id": "alice", "item": "Laptop", "total": 1299.00},
    "1002": {"order_id": "1002", "user_id": "bob", "item": "Headphones", "total": 199.00},
    "1003": {"order_id": "1003", "user_id": "alice", "item": "Monitor", "total": 349.00},
}


@login_manager.user_loader
def load_user(user_id):
    return USERS_DB.get(user_id)


@app.route("/api/orders/<order_id>", methods=["GET"])
@login_required
def get_order(order_id):
    order = ORDERS_DB.get(order_id)
    if order is None:
        return jsonify({"error": "order not found"}), 404

    return jsonify(order)


if __name__ == "__main__":
    app.run(debug=True)
