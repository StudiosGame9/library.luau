from flask import Flask

scripts = [{"Name": "cool script", "Code": "-- hello", "Author": "StudiosGame9", "Type": "Script"}]

app = Flask(__name__)

@app.route("/get_scripts")
def get_scripts(methods=["GET"]):
    return scripts

if __name__ == "__main__":
    app.run()