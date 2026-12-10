from flask import Flask, render_template, jsonify

app = Flask(__name__)

# Updated medically structured values
data = {
    "Tissue": {
        "minimum": "60°C",
        "safe": "70–100°C",
        "threshold": "110°C",
    },
    "Intestine": {
        "minimum": "60°C",
        "safe": "70–100°C",
        "threshold": "105°C",
    },
    "Skin": {
        "minimum": "60°C",
        "safe": "70–100°C",
        "threshold": "105°C",
    },
}


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/procedure")
def procedure():
    return render_template("procedure.html")


@app.route("/get_data/<material>")
def get_data(material):
    if material not in data:
        return jsonify({"error": "Material not found"}), 404
    return jsonify(data[material])


if __name__ == "__main__":
    app.run(debug=True)