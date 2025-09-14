from flask import Flask, request, jsonify

app = Flask(_name_)

# Hardcoded secret token (vulnerable to timing attacks)
SECRET_TOKEN = b"supersecret"

def vulnerable_compare(val1: bytes, val2: bytes) -> bool:
    """Naive comparison vulnerable to timing attacks."""
    if len(val1) != len(val2):
        return False
    for x, y in zip(val1, val2):
        if x != y:
            return False
    return True

@app.route("/verify", methods=["POST"])
def verify_token():
    user_token = request.json.get("token", "").encode()
    if vulnerable_compare(user_token, SECRET_TOKEN):
        return jsonify({"status": "success"}), 200
    return jsonify({"status": "failure"}), 403

if _name_ == "_main_":
    app.run(debug=True, port=5000)