"""Demo: Insecure Direct Object Reference / Broken Object Level Authorization
(OWASP API Security Top 10 - API1:2023, CWE-639).

Simulates an orders API endpoint that returns a user's saved order by object
ID taken straight from the URL. The endpoint authenticates the caller (so we
know *who* is asking) but never checks that the requested order actually
belongs to that caller - so any authenticated user can enumerate order IDs
and read other users' orders.

For Checkmarx AI Security demo purposes only.
"""

from flask import Flask, jsonify, request

app = Flask(__name__)

# Mock persistence layer: order_id -> order record (each owned by a user_id).
ORDERS_DB = {
    "1001": {"order_id": "1001", "user_id": "alice", "item": "Laptop", "total": 1299.00},
    "1002": {"order_id": "1002", "user_id": "bob", "item": "Headphones", "total": 199.00},
    "1003": {"order_id": "1003", "user_id": "alice", "item": "Monitor", "total": 349.00},
}


def get_current_user() -> str:
    """Resolve the authenticated caller from the request (auth itself is out of scope)."""
    return request.headers.get("X-User-Id", "anonymous")


@app.route("/api/orders/<order_id>", methods=["GET"])
def get_order(order_id):
    """Return a single saved order by ID."""
    current_user = get_current_user()

    order = ORDERS_DB.get(order_id)
    if order is None:
        return jsonify({"error": "order not found"}), 404

    # VULNERABLE (IDOR / Broken Object Level Authorization - CWE-639): the
    # order is looked up purely by the ID supplied in the URL and returned
    # to whoever is authenticated, with no check that order["user_id"]
    # matches current_user. Any logged-in caller can walk
    # /api/orders/1001, /api/orders/1002, ... and read every other user's
    # order history, PII, and purchase amounts - the request is
    # authenticated, but never authorized against the specific resource.
    return jsonify(order)


if __name__ == "__main__":
    app.run(debug=True)
