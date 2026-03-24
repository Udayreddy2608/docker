from flask import Flask

import utils.transport
import utils.session
app = Flask(__name__)

@app.route("/")
def hello():
    return "Hello from Flask running in Docker!"

@app.route("/health")
def health():
    return {"status": "ok"}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
