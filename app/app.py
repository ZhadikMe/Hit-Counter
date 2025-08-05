from flask import Flask
import redis

app = Flask(__name__)
redis_client = redis.Redis(host='redis', port=6379, db=0)  # Redis

@app.route('/')
def home():
    # Счетчик
    visits = redis_client.incr('visits')
    return f"<h1>Счётчик посещений!</h1> <p>Посещений: {visits}</p>"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
