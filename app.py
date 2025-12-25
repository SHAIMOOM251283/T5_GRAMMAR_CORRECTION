# app.py
from flask import Flask, render_template, request, jsonify
from grammar_model import GrammarCorrector

app = Flask(__name__)

# Load model once (CRITICAL for performance)
grammar_corrector = GrammarCorrector()


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/correct", methods=["POST"])
def correct_text():
    data = request.get_json()
    text = data.get("text", "").strip()

    if not text:
        return jsonify({"error": "No text provided"}), 400

    try:
        corrected_text = grammar_corrector.correct_paragraph(text)
        return jsonify({"corrected": corrected_text})

    except ValueError as e:
        # Sentence limit or validation errors
        return jsonify({"error": str(e)}), 400

    except Exception:
        # Fallback for unexpected errors
        return jsonify({"error": "An unexpected error occurred"}), 500


if __name__ == "__main__":
    app.run(debug=True)
