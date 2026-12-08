from flask import Flask, render_template, send_from_directory


app = Flask(__name__)

@app.route("/")
def index():
    meta_description = "Northstar Digital helps thoughtful teams build clear, useful digital experiences."
    link_canonical = "/"
    title = "Northstar Digital | Home"

    return render_template(
        "index.html",
        meta_description=meta_description,
        link_canonical=link_canonical,
        title=title,
    )

@app.route("/about")
def about():
    meta_description = "Meet the people and principles behind Northstar Digital, an independent digital studio."
    link_canonical = "/about"
    title = "Northstar Digital | About"

    return render_template(
        "about.html",
        meta_description=meta_description,
        link_canonical=link_canonical,
        title=title,
    )

@app.route("/robots.txt")
def robots():
    return send_from_directory(
        app.static_folder,
        "robots.txt",
    )

if __name__ == "__main__":
    app.run(debug=True)