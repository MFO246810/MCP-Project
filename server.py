from flask import Flask, send_from_directory

app = Flask(__name__)

@app.route('/')
def index():
    return send_from_directory('.', 'Arizona.html')

if __name__ == '__main__':
    print('Serving on http://127.0.0.1:8080')
    app.run(host='0.0.0.0', port=8080)
