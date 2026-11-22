import json
import os

from flask import Flask, Response

app = Flask(__name__)
app.json.ensure_ascii = False 
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

def load_dictionary():
    with open(os.path.join(BASE_DIR, "dictionary.json"), encoding="utf-8") as file: 
        data = json.load(file)
    return {english.lower(): finnish for english, finnish in data.items()}

def json_response(body, status):
    return Response(response=json.dumps(body, ensure_ascii=False),
                    status=status,
                    mimetype="application/json")

@app.route('/translate/<word>')
def translate(word):
    dictionary = load_dictionary()
    english = word.strip().lower()

    if english in dictionary:
        response = {
            "English": english,
            "Finnish": dictionary[english]
        }
        return response

    return json_response({"error": "word not found"}, 404)


@app.route('/words')
def words():
    return json_response(sorted(load_dictionary().keys()), 200)
@app.errorhandler(404)
def page_not_found(error_code):
    return json_response({"message": "Invalid endpoint", "status": 404}, 404)


if __name__=='__main__':
    app.run(use_reloader=True, host='127.0.0.1', port=3000)

