from flask import Flask, render_template, redirect, url_for, request

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/sobre")
def sobre():
    return render_template("sobre.html")

@app.route("/projeto")
def projeto():
    return render_template("projeto.html")

@app.route("/materiais")
def materiais():
    return render_template("materiais.html")

@app.route("/depoimentos")
def depoimentos():
    return render_template("depoimentos.html")

@app.route("/extras")
def extras():
    return render_template("extras.html")

if __name__ == "__main__":
    app.run(debug=True)


