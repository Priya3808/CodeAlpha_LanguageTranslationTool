from flask import Flask, render_template, request, jsonify
from deep_translator import GoogleTranslator

app = Flask(__name__)

@app.route('/')
def index():
    LANGUAGES = {
        'en': 'English',
        'hi': 'Hindi',
        'kn': 'Kannada',
        'ta': 'Tamil',
        'te': 'Telugu',
        'fr': 'French'
    }
    return render_template('index.html', languages=LANGUAGES)

@app.route('/translate', methods=['POST'])
def translate():
    data = request.json
    text = data.get('text', '')
    src = data.get('source', 'auto')
    dest = data.get('target', 'en')

    if not text.strip():
        return jsonify({'error': 'No text provided'}), 400

    try:
        translated = GoogleTranslator(source=src, target=dest).translate(text)
        return jsonify({'translated_text': translated, 'src': src})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# ✅ This line is very important!
if __name__ == '__main__':
    app.run(debug=True)