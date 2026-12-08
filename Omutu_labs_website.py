
from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>OMUTU LABS</title>
        <meta name="viewport"
              content="width=device-width, initial-scale=1">

        <style>
            body {
                background: #111;
                color: white;
                font-family: Arial;
                text-align: center;
                padding: 80px 15px;
            }

            h1 {
                color: #D4AF37;
                font-size: 42px;
            }

            .tagline {
                color: #D4AF37;
                letter-spacing: 2px;
            }

            .whatsapp {
                display: inline-block;
                background: #20A85A;
                color: white;
                padding: 18px 30px;
                margin-top: 30px;
                text-decoration: none;
                border-radius: 10px;
                font-weight: bold;
            }
        </style>
    </head>

    <body>

        <h1>OMUTU LABS</h1>

        <p class="tagline">
            TECHNOLOGY | INNOVATION | SOLUTIONS
        </p>

        <h2>Welcome to Omutu Labs</h2>

        <p>Connect with us today.</p>

        <a class="whatsapp"
           href="https://wa.me/254708363643"
           target="_blank">
           CALL US ON WHATSAPP
           <br><br>
           +254 708 363 643
        </a>

    </body>
    </html>
    """

if __name__ == "__main__":
    app.run(debug=True)