from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# This is the secret key that was "accidentally" committed.
SECRET_KEY = 'supersecretkey123'
FLAG = 'CTF{git_history_is_a_time_machine}'

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/expose_for_server', methods=['POST'])
def expose_for_server():
    submitted_key = request.json.get('key')
    if submitted_key == SECRET_KEY:
        return jsonify({'flag': FLAG})
    else:
        return jsonify({'error': 'Invalid Key'}), 401

if __name__ == '__main__':
    app.run(debug=True)
