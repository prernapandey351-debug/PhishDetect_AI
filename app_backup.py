from flask import Flask, render_template_string, request
from predict_url import predict_url

app = Flask(__name__)

HTML_PAGE = """
<!DOCTYPE html>
<html>
<head>
    <title>PhishDetect AI</title>
    <style>
        body {
            font-family: Arial;
            background: #101827;
            color: white;
            text-align: center;
            padding: 50px;
        }

        .container {
            background: #1e293b;
            padding: 30px;
            border-radius: 15px;
            max-width: 600px;
            margin: auto;
        }

        input {
            width: 80%;
            padding: 12px;
            border-radius: 8px;
            border: none;
            margin: 15px;
        }

        button {
            padding: 12px 25px;
            background: #16a34a;
            color: white;
            border: none;
            border-radius: 8px;
            cursor: pointer;
        }

        .result {
            margin-top: 25px;
            padding: 15px;
            background: #334155;
            border-radius: 10px;
        }
    </style>
</head>

<body>
    <div class="container">
        <h1>PhishDetect AI</h1>
        <p>AI Based Phishing URL Detection System</p>

        <form method="POST">
            <input type="text" name="url"
                   placeholder="Enter URL to check"
                   required>
            <br>
            <button type="submit">Scan URL</button>
        </form>

        {% if result %}
        <div class="result">
            <h2>Scan Result</h2>
            <p>URL: {{ result.url }}</p>
            <h3>Prediction: {{ result.prediction }}</h3>
            <p>Confidence: {{ result.confidence }}%</p>

            <h3>URL Features</h3>
            {% for name, value in result.features.items() %}
                <p>{{ name }} : {{ value }}</p>
            {% endfor %}
        </div>
        {% endif %}

        {% if error %}
        <div class="result">
            <p>{{ error }}</p>
        </div>
        {% endif %}
    </div>
</body>
</html>
"""


@app.route("/", methods=["GET", "POST"])
def home():

    result = None
    error = None

    if request.method == "POST":
        url = request.form.get("url", "").strip()

        try:
            result = predict_url(url)
        except Exception as e:
            error = str(e)

    return render_template_string(
        HTML_PAGE,
        result=result,
        error=error
    )


if __name__ == "__main__":
    app.run(debug=True)