from flask import Flask, render_template, request
import os

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/calculate", methods=["POST"])
def calculate():
    try:
        num1 = float(request.form["num1"])
        num2 = float(request.form["num2"])
        operation = request.form["operation"]

        if operation == "add":
            result = num1 + num2
            symbol = "+"
        elif operation == "subtract":
            result = num1 - num2
            symbol = "-"
        elif operation == "multiply":
            result = num1 * num2
            symbol = "×"
        elif operation == "divide":
            if num2 == 0:
                return render_template(
                    "result.html",
                    error="Cannot divide by zero."
                )
            result = num1 / num2
            symbol = "÷"
        else:
            return render_template(
                "result.html",
                error="Invalid operation selected."
            )

        return render_template(
            "result.html",
            num1=num1,
            num2=num2,
            operation=symbol,
            result=result
        )

    except ValueError:
        return render_template(
            "result.html",
            error="Please enter valid numbers."
        )


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=True)