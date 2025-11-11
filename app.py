from flask import Flask

app = Flask(__name__)

@app.route("/")
def hello():
    # 이 문구만 바꿔도 나중에 CI/CD가 자동으로 반영합니다.
    return "Hello from Flask on K8s (v1.0)!"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)