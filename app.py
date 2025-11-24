from flask import Flask
import os
import redis

# Cambiar el valor por defecto de localhost → redis
redisHost = os.getenv('REDIS_HOST', 'redis')
redisPort = int(os.getenv('REDIS_PORT', 6379))

redisClient = redis.Redis(host=redisHost, port=redisPort, decode_responses=True)

app = Flask(__name__)

@app.route('/')
def index():
    try:
        count = redisClient.incr('visits')
    except Exception as e:
        return f"Hola mundo — contador (Redis no disponible): {e}", 200
    
    return f"Hola mundo — visitas: {count}", 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)

