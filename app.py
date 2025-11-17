from flask import Flask, render_template, redirect, url_for, request

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/gallery")
def gallery():

    imagens = ["img1.webp", "img2.webp", "img3.webp", "img4.webp"]
    return render_template("index.html", imagens=imagens)

