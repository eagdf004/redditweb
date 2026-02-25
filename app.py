from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Meu app do Reddit online funcionando!"

import os
port = int(os.environ.get("PORT", 5000))
app.run(host="0.0.0.0", port=port)
