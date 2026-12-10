from flask import Flask, render_template, jsonify

app = Flask(__name__)

# Tissue -> Biological Material -> Thermal thresholds (°C)
TISSUE_MATERIALS = {
    "Delicate": {
        "Intestine": {"min": 60, "safe_low": 70, "safe_high": 95, "threshold": 105},
        "Peritoneum": {"min": 60, "safe_low": 70, "safe_high": 95, "threshold": 105},
    },
    "Vascular": {
        "Tissue": {"min": 60, "safe_low": 70, "safe_high": 100, "threshold": 110},
        "Vessel Wall": {"min": 60, "safe_low": 70, "safe_high": 95, "threshold": 105},
    },
    "Skin": {
        "Skin": {"min": 60, "safe_low": 70, "safe_high": 100, "threshold": 105},
    },
    "Dense": {
        "Fascia": {"min": 65, "safe_low": 75, "safe_high": 100, "threshold": 110},
        "Tendon": {"min": 65, "safe_low": 75, "safe_high": 100, "threshold": 110},
    },
    "Fat": {
        "Adipose Tissue": {"min": 60, "safe_low": 70, "safe_high": 100, "threshold": 110},
    },
    "Necrotic": {
        "Devitalized Tissue": {"min": 65, "safe_low": 75, "safe_high": 105, "threshold": 115},
    },
}

LEGACY_DATA = {
    "Tissue": {"minimum": "60°C", "safe": "70–100°C", "threshold": "110°C"},
    "Intestine": {"minimum": "60°C", "safe": "70–100°C", "threshold": "105°C"},
    "Skin": {"minimum": "60°C", "safe": "70–100°C", "threshold": "105°C"},
}


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/procedure")
def procedure():
    return render_template("procedure.html")


@app.route("/get_materials/<tissue>")
def get_materials(tissue):
    materials = TISSUE_MATERIALS.get(tissue)
    if materials is None:
        return jsonify({"error": "Tissue type not found"}), 404
    return jsonify(list(materials.keys()))


@app.route("/get_values/<tissue>/<material>")
def get_values(tissue, material):
    values = TISSUE_MATERIALS.get(tissue, {}).get(material)
    if values is None:
        return jsonify({"error": "Material not found for tissue"}), 404
    return jsonify(values)


@app.route("/get_data/<material>")
def get_data(material):
    if material not in LEGACY_DATA:
        return jsonify({"error": "Material not found"}), 404
    return jsonify(LEGACY_DATA[material])


if __name__ == "__main__":
    app.run(debug=True)