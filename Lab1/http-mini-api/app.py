from flask import Flask, request, abort, Response, jsonify, json
from werkzeug.serving import make_server
app = Flask(__name__)

notes_data = {}
notes_next_id = 0

@app.route("/")
def root():
    return ""


@app.route("/echo")
def echo():
    msg = request.args.get("msg")
    return {"msg": msg}

@app.route("/notes", methods=["POST"])
def post_notes():
    global notes_next_id
    newid = notes_next_id
    notes_next_id += 1
    if request.content_type != "application/json":
        abort(415)

    try:
        body = request.get_json()
        print("body", body)
        if type(body["text"]) is int:
            abort(400)
        notes_data[newid] = body["text"]
    except:
        abort(400)
    data = {"id": newid}
    return Response(response=json.dumps(data), mimetype="application/json", status=201)

@app.route("/notes/<int:noteid>", methods=["GET", "DELETE"])
def notesid(noteid:int):
    if request.method == "GET":
        print("getting note id", noteid)
        try:
            return {"id": noteid, "text": notes_data[noteid]}
        except:
            abort(404)
    else:
        print("delete note id", noteid)
        notes_data.pop(noteid)
        return Response(status=204)


if __name__ == "__main__":
    server = make_server("0.0.0.0", 8080, app, threaded=True)
    server.serve_forever()
