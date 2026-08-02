from flask import Flask
app = Flask(__name__)
visits = 0

@app.route('/')
def home():
    global visits
    visits += 1
    return f"<h1>Hello, visitor #{visits}!</h1>"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
