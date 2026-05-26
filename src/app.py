"""
This module takes care of starting the API Server, Loading the DB and Adding the endpoints
"""
import os
from flask import Flask, request, jsonify, url_for
from flask_migrate import Migrate
from flask_swagger import swagger
from flask_cors import CORS
from utils import APIException, generate_sitemap
from admin import setup_admin
from models import db, User, Planet, People, Favorite

app = Flask(__name__)
app.url_map.strict_slashes = False

db_url = os.getenv("DATABASE_URL")

if db_url is not None:
    app.config["SQLALCHEMY_DATABASE_URI"] = db_url.replace("postgres://", "postgresql://")
else:
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///starwars.db"

app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

MIGRATE = Migrate(app, db)
db.init_app(app)
CORS(app)
setup_admin(app)

@app.errorhandler(APIException)
def handle_invalid_usage(error):
    return jsonify(error.to_dict()), error.status_code

@app.route("/")
def sitemap():
    return generate_sitemap(app)

@app.route("/people", methods=["GET"])
def get_all_people():
    people = People.query.all()
    return jsonify([person.serialize() for person in people]), 200

@app.route("/people/<int:people_id>", methods=["GET"])
def get_one_person(people_id):
    person = People.query.get(people_id)

    if person is None:
        return jsonify({"msg": "Person not found"}), 404

    return jsonify(person.serialize()), 200

@app.route("/planets", methods=["GET"])
def get_all_planets():
    planets = Planet.query.all()
    return jsonify([planet.serialize() for planet in planets]), 200

@app.route("/planets/<int:planet_id>", methods=["GET"])
def get_one_planet(planet_id):
    planet = Planet.query.get(planet_id)

    if planet is None:
        return jsonify({"msg": "Planet not found"}), 404

    return jsonify(planet.serialize()), 200

@app.route("/users", methods=["GET"])
def get_all_users():
    users = User.query.all()
    return jsonify([user.serialize() for user in users]), 200

@app.route("/users/favorites", methods=["GET"])
def get_user_favorites():
    user = User.query.first()

    if user is None:
        return jsonify({"msg": "No users found"}), 404

    favorites = Favorite.query.filter_by(user_id=user.id).all()
    return jsonify([favorite.serialize() for favorite in favorites]), 200

@app.route("/favorite/planet/<int:planet_id>", methods=["POST"])
def add_favorite_planet(planet_id):
    user = User.query.first()
    planet = Planet.query.get(planet_id)

    if user is None:
        return jsonify({"msg": "No users found"}), 404

    if planet is None:
        return jsonify({"msg": "Planet not found"}), 404

    existing_favorite = Favorite.query.filter_by(
        user_id=user.id,
        planet_id=planet.id
    ).first()

    if existing_favorite:
        return jsonify({"msg": "Planet already in favorites"}), 400

    favorite = Favorite(user_id=user.id, planet_id=planet.id)
    db.session.add(favorite)
    db.session.commit()

    return jsonify({
        "msg": "Planet added to favorites",
        "favorite": favorite.serialize()
    }), 201

@app.route("/favorite/people/<int:people_id>", methods=["POST"])
def add_favorite_people(people_id):
    user = User.query.first()
    person = People.query.get(people_id)

    if user is None:
        return jsonify({"msg": "No users found"}), 404

    if person is None:
        return jsonify({"msg": "Person not found"}), 404

    existing_favorite = Favorite.query.filter_by(
        user_id=user.id,
        people_id=person.id
    ).first()

    if existing_favorite:
        return jsonify({"msg": "Person already in favorites"}), 400

    favorite = Favorite(user_id=user.id, people_id=person.id)
    db.session.add(favorite)
    db.session.commit()

    return jsonify({
        "msg": "Person added to favorites",
        "favorite": favorite.serialize()
    }), 201

@app.route("/favorite/planet/<int:planet_id>", methods=["DELETE"])
def delete_favorite_planet(planet_id):
    user = User.query.first()

    if user is None:
        return jsonify({"msg": "No users found"}), 404

    favorite = Favorite.query.filter_by(
        user_id=user.id,
        planet_id=planet_id
    ).first()

    if favorite is None:
        return jsonify({"msg": "Favorite planet not found"}), 404

    db.session.delete(favorite)
    db.session.commit()

    return jsonify({"msg": "Planet removed from favorites"}), 200

@app.route("/favorite/people/<int:people_id>", methods=["DELETE"])
def delete_favorite_people(people_id):
    user = User.query.first()

    if user is None:
        return jsonify({"msg": "No users found"}), 404

    favorite = Favorite.query.filter_by(
        user_id=user.id,
        people_id=people_id
    ).first()

    if favorite is None:
        return jsonify({"msg": "Favorite person not found"}), 404

    db.session.delete(favorite)
    db.session.commit()

    return jsonify({"msg": "Person removed from favorites"}), 200

if __name__ == "__main__":
    PORT = int(os.environ.get("PORT", 3000))
    app.run(host="0.0.0.0", port=PORT, debug=True)