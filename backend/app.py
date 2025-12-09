from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def health_check():
    return jsonify({"status": "ok", "message": "Cloud video app backend is running"}), 200

@app.route("/videos", methods=["GET"])
def get_videos():
    sample_videos = [
        {"id": 1, "title": "Test Video 1", "url": "https://example.com/video1.mp4"},
        {"id": 2, "title": "Test Video 2", "url": "https://example.com/video2.mp4"},
    ]
    return jsonify(sample_videos), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
