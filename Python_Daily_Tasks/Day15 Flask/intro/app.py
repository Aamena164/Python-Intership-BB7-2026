from flask import Flask

app=Flask(__name__)

@app.route("/")
def home():
    return "welcome to the homepage!"


@app.route("/contact")
def contact():
    return "Contact us at support@example.com"

@app.route("/help")
def help():
    return "This is the help page.How can we support you?"

if __name__=="__main__":
    app.run(debug=True)
