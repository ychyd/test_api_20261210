from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/')
def home():
    return "服务已启动"

@app.route('/api/ping')
def ping():
    return jsonify({"msg": "ok", "from": "my server"})

if __name__ == '__main__':
    app.run()