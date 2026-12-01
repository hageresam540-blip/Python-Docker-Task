from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <html>
    <head>
        <title>Student App</title>
    </head>
    <body style="font-family: Arial; text-align: center;
                 background-color: #f0f4f8; padding: 50px;">

        <h1>Welcome to Student App</h1>
        <h2>Student Information</h2>

        <p>Name: Hager Essam</p>
        <p>Faculty: Computers and Information</p>
        <p>University: Menoufia University</p>

        <h3>Application is running successfully!</h3>
    </body>
    </html>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)