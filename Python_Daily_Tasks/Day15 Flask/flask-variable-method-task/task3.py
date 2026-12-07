from flask import Flask,jsonify

app=Flask(__name__)

@app.route('/add/<int:num1>/<int:num2>')
def add(num1,num2):
    return f'{num1} + {num2} ={num1 + num2}'

if __name__=='__main__':
    app.run(debug=True)