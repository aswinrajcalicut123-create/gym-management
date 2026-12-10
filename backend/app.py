from flask import Flask
app =Flask(__name__)
@app.route("/")
def home():
    return "Gym Backend is Running"
app.run(debug=True)

