from flask import Flask
from flask import render_template
from flask import Response
from flask import jsonify
from gesture import state

from gesture.video_stream import generate_frames

app = Flask(__name__)


@app.route("/")
def home():

    return render_template("index.html")


@app.route("/video_feed")
def video_feed():

    return Response(

        generate_frames(),

        mimetype="multipart/x-mixed-replace; boundary=frame"

    )
@app.route("/gesture")
def gesture():

    return jsonify({

        "gesture": state.current_gesture,
        "confidence": state.confidence,
        "action": state.last_action

    })


if __name__ == "__main__":

    app.run(debug=True)