# app.py - Medina Dog Grooming (end of Day 1)

from flask import Flask, render_template, request

app = Flask(__name__)   

# The services the shop sells. Each service is a dictionary
# with a name and a price.
# The variable is in ALL CAPS to show it's set once and shared by every route.
SERVICES = [
    {"name": "Bath", "price": 40},
    {"name": "Haircut", "price": 65},
    {"name": "Nail trim", "price": 15},
]

@app.route("/")
def home():
    pet = request.args.get("pet", "friend")
    return render_template("home.html", pet=pet)


@app.route("/about")
def about():
    return render_template("about.html")


@app.route("/checkin")
def checkin():
    return render_template("checkin.html", services=SERVICES)

@app.route("/thanks", methods=["POST"])
def thanks():
    owner = request.form.get("owner")
    pet = request.form.get("pet")
    service = request.form.get("service")
    return render_template("thanks.html", owner=owner, pet=pet, service=service)

@app.route("/services")
def services():
    # Send the whole list to the template
    return render_template("services.html", services=SERVICES)


def main():
    app.run(debug=True)


if __name__ == "__main__":
    main()