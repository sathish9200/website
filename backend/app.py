from flask import Flask, request, jsonify, render_template
from business import get_data

app = Flask(__name__)

@app.route('/', methods=['GET'])
def hello_world():

    return render_template('index.html')

@app.route('/api', methods=['GET'])
def api():

    data = get_data()

    data = {
        'data': data
    }

    return jsonify(data)

@app.route('/coffee_success', methods=['GET'])
def coffee_success():
    return render_template('coffee_success.html')

@app.route('/coffee_failure', methods=['GET'])
def coffee_failure():
    return render_template('coffee_failure.html')

if __name__ == '__main__':

    app.run(port=8000,host='0.0.0.0', debug=True)