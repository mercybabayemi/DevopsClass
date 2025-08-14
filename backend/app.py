from flask import Flask, render_template
from flask_socketio import SocketIO, emit
from flask_mongoengine import MongoEngine
import redis

app = Flask(__name__)

# MongoDB Config
app.config['MONGODB_SETTINGS'] = {
    'db': 'mydb',
    'host': 'mongodb://mongo:27017/mydb'
}

# Initialize DB
db = MongoEngine(app)

# Redis client
redis_client = redis.Redis(host='redis', port=6379, decode_responses=True)

# SocketIO
socketio = SocketIO(app, cors_allowed_origins="*")

# Example Model
class Message(db.Document):
    username = db.StringField(required=True)
    text = db.StringField(required=True)

@app.route("/")
def index():
    return render_template("index.html")

@socketio.on("send_message")
def handle_message(data):
    msg = Message(username=data["username"], text=data["message"])
    msg.save()
    redis_client.set(f"last_message:{data['username']}", data["message"])
    emit("receive_message", data, broadcast=True)

if __name__ == "__main__":
    socketio.run(app, host="0.0.0.0", port=5000)
