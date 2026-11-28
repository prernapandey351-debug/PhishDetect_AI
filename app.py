from flask import Flask, render_template, request
from predict_url import predict_url

app = Flask(__name__)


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

    return render_template(
        "dashboard.html",
        result=result,
        error=error
    )


if __name__== "__main__":
    app.run(debug=True) 