from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h1>CloudDeploy Sample App</h1>
    <p>Application deployed successfully!</p>
    <p>Deployment managed by Jenkins and Docker.</p>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
