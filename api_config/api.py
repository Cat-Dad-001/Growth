from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/", methods=["GET"])
def hello():
    return jsonify({
        "code": 200,
        "message": "你好"
    })

@app.route("/hello/<name>", methods=["GET"])
def hello_user(name):
    return jsonify({
        "code": 200,
        "message": f"你好，{name}"
    })

if __name__ == "__main__":
    # 开放外网访问
    app.run(host="0.0.0.0", port=8000, debug=True)