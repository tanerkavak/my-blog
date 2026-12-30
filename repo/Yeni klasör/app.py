from flask import Flask, render_template

app = Flask(__name__)

@app.route("/pages.tk")
def pages():
    return render_template("pages.html")

if __name__ == "__main__":
    app.run(debug=True)   # debug=True yalnızca geliştirme için