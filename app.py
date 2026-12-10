from flask import Flask, render_template_string

app = Flask(__name__)

@app.route("/")
def home():
    return render_template_string("""
    <!DOCTYPE html>
    <html>
    <head>
        <title>Racing With Sumit</title>
        <meta name="viewport" content="width=device-width, initial-scale=1">

        <style>
            body {
                background: #101010;
                color: white;
                text-align: center;
                font-family: Arial, sans-serif;
                padding: 50px 15px;
            }

            h1 {
                color: #00ff99;
                font-size: 38px;
            }

            p {
                color: #cccccc;
                font-size: 18px;
            }

            .creator {
                color: #00ff99;
                margin-top: 35px;
                font-size: 16px;
            }
        </style>
    </head>

    <body>
        <h1>RACING WITH SUMIT</h1>

        <p>Welcome to my racing game!</p>

        <h2>Get Ready to Race!</h2>

        <p class="creator">Created by Sumit Sharma</p>
    </body>
    </html>
    """)

if __name__ == "__main__":
    app.run(debug=True)
