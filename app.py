
from flask import Flask, render_template_string, request, jsonify

app = Flask(__name__)

APPS = [
    {"id":1, "name":"PhotoMagic AI", "desc":"Remove objects with 1 tap", "rating":4.8, "downloads":"2M+", "dna":{"battery":"Low", "data":"Camera only", "speed":"Fast"}, "demo":"https://example.com/demo1"},
    {"id":2, "name":"FocusFlow", "desc":"Block distractions with AI", "rating":4.9, "downloads":"5M+", "dna":{"battery":"Ultra Low", "data":"None", "speed":"Instant"}, "demo":"https://example.com/demo2"},
    {"id":3, "name":"VoiceNote Pro", "desc":"Speech → Perfect notes", "rating":4.7, "downloads":"1M+", "dna":{"battery":"Medium", "data":"Mic", "speed":"Fast"}, "demo":"https://example.com/demo3"}
]


@app.route('/')
def home():
    return render_template_string(HTML, apps=APPS)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080, debug=True)

