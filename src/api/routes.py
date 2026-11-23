from flask import Blueprint, jsonify, request

from src.api.models import db, Category


api_bp = Blueprint("api", __name__, url_prefix="/api")


@api_bp.route("/categories", methods=["GET"])
def get_categories():
    categories = db.session.execute(
        db.select(Category).order_by(Category.name)
    ).scalars().all()

    return jsonify([
        category.serialize()
        for category in categories
    ]), 200


@api_bp.route("/categories", methods=["POST"])
def create_category():
    body = request.get_json(silent=True) or {}

    name = body.get("name")

    if not name:
        return jsonify({
            "msg": "Category name is required"
        }), 400

    existing_category = db.session.execute(
        db.select(Category).where(Category.name == name)
    ).scalar_one_or_none()

    if existing_category:
        return jsonify({
            "msg": "Category already exists"
        }), 409

    new_category = Category(name=name)

    db.session.add(new_category)
    db.session.commit()

    return jsonify({
        "msg": "Category created successfully",
        "category": new_category.serialize()
    }), 201