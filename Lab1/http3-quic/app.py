import hashlib

from flask import Flask, request
from werkzeug.serving import make_server

app = Flask(__name__)

@app.route("/hash", methods=["POST"])
def post_notes():
    body = request.get_data()
    sha = hashlib.sha256(body).hexdigest()
    #print("Got body", body.encode())
    print("Returning hash", sha)

    return sha

if __name__ == "__main__":
    server = make_server("0.0.0.0", 8080, app, threaded=True)
    server.serve_forever()
