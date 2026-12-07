from flask import Flask, render_template

app = Flask(__name__)

@app.route('/profile')
def profile():
    name = "Ayesha"
    age = 20
    languages = ["Python", "JavaScript", "Java"]
    return render_template(
        "profile.html",
        name=name, 
        age=age, 
        languages=languages)

if __name__ == '__main__':
    app.run(debug=True)