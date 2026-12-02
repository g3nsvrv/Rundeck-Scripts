from flask import Flask, Response

app = Flask(__name__)

DATA_FILE = "nodes.json"

@app.route("/nodes.json", methods=["GET"])
def get_data():
    with open(DATA_FILE, "rb") as f:
        content = f.read()

    return Response(
        content,
        status=200,
        headers={
            "Content-Type": "application/json",
            "Accept": "application/json"
        }
    )

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
