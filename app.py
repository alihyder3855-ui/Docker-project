

from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <html>
    <head>
    <title>ALI HAIDER DEVOPS-ENGINEER</title>

    <style>
    * {
        margin: 0;
        padding: 0;
        box-sizing: border-box;
    }

    body {
        background: #080D0B;
        color: white;
        font-family: Arial;
        text-align: center;
        padding: 100px 20px;
    }

    .container {
        max-width: 850px;
        margin: auto;
        padding: 60px 25px;
        background: #111B16;
        border: 1px solid #26382D;
        border-radius: 20px;
    }

    h1 {
        color: #22C55E;
        font-size: 55px;
        margin-bottom: 15px;
    }

    h2 {
        color: #FFFFFF;
        font-size: 30px;
    }

    p {
        color: #9CA3AF;
        margin: 25px;
        font-size: 18px;
    }

    .status {
        color: #22C55E;
        background: #202923;
        padding: 12px;
        border-radius: 8px;
        display: inline-block;
        margin-top: 20px;
    }

    .footer {
        color: #6B7280;
        margin-top: 40px;
    }
    </style>
    </head>

    <body>

    <div class="container">

        <h1>ALI HAIDER</h1>

        <h2>DEVOPS-ENGINEER</h2>

        <p>DOCKER MULTI-STAGE BUILD PROJECT 2</p>

        <div class="status">
            APPLICATION RUNNING SUCCESSFULLY
        </div>

        <div class="footer">
            POWERED BY DOCKER
        </div>

    </div>

    </body>
    </html>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000) 
