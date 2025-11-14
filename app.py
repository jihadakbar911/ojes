from flask import Flask, render_template

app = Flask(__name__)
import logging
import os

logging.basicConfig(level=logging.INFO)

@app.route('/')
def index():
    return render_template('aniv.html')

if __name__ == "__main__":
    port = int(os.environ.get('PORT', 5000))
    app.run(debug=True, host='0.0.0.0', port=int(os.environ.get('PORT', 5000)))
