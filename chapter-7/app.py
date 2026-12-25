from flask import Flask, request

app = Flask(__name__)


def bill(units):
    """Sample slab rates in PKR per unit."""
    first = min(units, 100) * 20
    second = min(max(units - 100, 0), 200) * 30
    third = max(units - 300, 0) * 40
    return first + second + third


@app.route("/")
def home():
    page = ('<h1>Electricity Bill Calculator</h1>'
            '<form>Units used: <input name="units" type="number" min="0" required> '
            '<button>Calculate</button></form>')
    units = request.args.get("units", type=int)
    if units is not None and units >= 0:
        page += f"<h2>{units} units = PKR {bill(units):,}</h2>"
    return page


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
