from flask import Flask, request, render_template_string

app = Flask(__name__)

HTML_PAGE = """
<!DOCTYPE html>
<html>
<head>
    <title>QR Generator</title>
</head>
<body>
    <h2>Генератор QR-коду</h2>
    <form method="POST">
        <input type="text" name="text" placeholder="Введіть текст" required>
        <button type="submit">Згенерувати</button>
    </form>

    {% if qr_url %}
        <h3>Ваш QR-код:</h3>
        <img src="{{ qr_url }}">
    {% endif %}
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def index():
    qr_url = None

    if request.method == "POST":
        text = request.form["text"]
        qr_url = f"https://api.qrserver.com/v1/create-qr-code/?size=150x150&data={text}"

    return render_template_string(HTML_PAGE, qr_url=qr_url)

if __name__ == "__main__":
    app.run(debug=True)