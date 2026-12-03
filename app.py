from flask import Flask

app = Flask(__name__)


def greet(name):
    return f"Hello, {name}!"


@app.route("/")
def home():
    return greet("Cloud Build")


@app.route("/health")
def health():
    return {"status": "ok"}


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
