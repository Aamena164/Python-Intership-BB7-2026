from flask import Flask,jsonify

app=Flask(__name__)

@app.route('/square/<int:number>')
def square(number):
    result=number ** 2
    return f"The squrae of {number} is {result}" 


if __name__=='__main__':
    app.run(debug=True)
