"""Flask application for emotion detection."""

from flask import Flask, render_template, request
from EmotionDetection import emotion_detector as detect_emotion

app = Flask(__name__)


@app.route("/")
def home():
    """Render the home page."""
    return render_template("index.html")


@app.route("/emotionDetector")
def emotion_detector_route():
    """Analyze the submitted text and return its detected emotions."""
    text_to_analyze = request.args.get("textToAnalyze")

    result = detect_emotion(text_to_analyze)

    if result["dominant_emotion"] is None:
        return "Texte invalide ! Veuillez réessayer !"

    response = (
        f"For the given statement, the system response is "
        f"'anger': {result['anger']}, "
        f"'disgust': {result['disgust']}, "
        f"'fear': {result['fear']}, "
        f"'joy': {result['joy']} and "
        f"'sadness': {result['sadness']}. "
        f"The dominant emotion is {result['dominant_emotion']}."
    )

    return response


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
