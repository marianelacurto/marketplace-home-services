from flask import Blueprint, jsonify, request
from flask_jwt_extended import jwt_required, get_jwt_identity
from src.api.models import db, Category, User, ProfessionalProfile, ServiceRequest, Review, Message, PortfolioImage
from math import radians, sin, cos, sqrt, atan2


api_bp = Blueprint("api", __name__, url_prefix="/api")

def haversine_distance(lat1, lon1, lat2, lon2):
    earth_radius_km = 6371

    lat1 = radians(lat1)
    lon1 = radians(lon1)
    lat2 = radians(lat2)
    lon2 = radians(lon2)

    delta_lat = lat2 - lat1
    delta_lon = lon2 - lon1

    a = (
        sin(delta_lat / 2) ** 2
        + cos(lat1) * cos(lat2) * sin(delta_lon / 2) ** 2
    )

    c = 2 * atan2(sqrt(a), sqrt(1 - a))

    return earth_radius_km * c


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

@api_bp.route("/professional-profile", methods=["POST"])
@jwt_required()
def create_professional_profile():
    user_id = int(get_jwt_identity())

    user = db.session.get(User, user_id)

    if user is None:
        return jsonify({"msg": "User not found"}), 404

    if user.role != "professional":
        return jsonify({
            "msg": "Only professional users can create a professional profile"
        }), 403

    existing_profile = db.session.execute(
        db.select(ProfessionalProfile).where(
            ProfessionalProfile.user_id == user.id
        )
    ).scalar_one_or_none()

    if existing_profile:
        return jsonify({
            "msg": "Professional profile already exists"
        }), 409

    body = request.get_json(silent=True) or {}

    category_id = body.get("category_id")
    description = body.get("description")
    service_area = body.get("service_area")

    if not category_id:
        return jsonify({
            "msg": "Category is required"
        }), 400

    category = db.session.get(Category, category_id)

    if category is None:
        return jsonify({
            "msg": "Category not found"
        }), 404

    new_profile = ProfessionalProfile(
        user_id=user.id,
        category_id=category.id,
        description=description,
        service_area=service_area
    )

    db.session.add(new_profile)
    db.session.commit()

    return jsonify({
        "msg": "Professional profile created successfully",
        "professional_profile": new_profile.serialize()
    }), 201

@api_bp.route("/professional-profile", methods=["GET"])
@jwt_required()
def get_professional_profile():
    user_id = int(get_jwt_identity())

    user = db.session.get(User, user_id)

    if user is None:
        return jsonify({"msg": "User not found"}), 404

    if user.role != "professional":
        return jsonify({
            "msg": "Only professional users have a professional profile"
        }), 403

    profile = db.session.execute(
        db.select(ProfessionalProfile).where(
            ProfessionalProfile.user_id == user.id
        )
    ).scalar_one_or_none()

    if profile is None:
        return jsonify({
            "msg": "Professional profile not found"
        }), 404

    return jsonify({
        "professional_profile": profile.serialize()
    }), 200

@api_bp.route("/professional-profile", methods=["PUT"])
@jwt_required()
def update_professional_profile():
    user_id = int(get_jwt_identity())

    user = db.session.get(User, user_id)

    if user is None:
        return jsonify({"msg": "User not found"}), 404

    if user.role != "professional":
        return jsonify({
            "msg": "Only professional users can update a professional profile"
        }), 403

    profile = db.session.execute(
        db.select(ProfessionalProfile).where(
            ProfessionalProfile.user_id == user.id
        )
    ).scalar_one_or_none()

    if profile is None:
        return jsonify({
            "msg": "Professional profile not found"
        }), 404

    body = request.get_json(silent=True) or {}

    category_id = body.get("category_id")
    description = body.get("description")
    service_area = body.get("service_area")

    if category_id is not None:
        category = db.session.get(Category, category_id)

        if category is None:
            return jsonify({
                "msg": "Category not found"
            }), 404

        profile.category_id = category.id

    if description is not None:
        profile.description = description

    if service_area is not None:
        profile.service_area = service_area

    db.session.commit()

    return jsonify({
        "msg": "Professional profile updated successfully",
        "professional_profile": profile.serialize()
    }), 200

@api_bp.route("/service-requests", methods=["POST"])
@jwt_required()
def create_service_request():
    user_id = int(get_jwt_identity())

    client = db.session.get(User, user_id)

    if client is None:
        return jsonify({"msg": "User not found"}), 404

    if client.role != "client":
        return jsonify({
            "msg": "Only clients can create service requests"
        }), 403

    body = request.get_json(silent=True) or {}

    professional_id = body.get("professional_id")
    description = body.get("description")

    if not professional_id:
        return jsonify({
            "msg": "Professional is required"
        }), 400

    if not description:
        return jsonify({
            "msg": "Description is required"
        }), 400

    professional = db.session.get(User, professional_id)

    if professional is None:
        return jsonify({
            "msg": "Professional not found"
        }), 404

    if professional.role != "professional":
        return jsonify({
            "msg": "Selected user is not a professional"
        }), 400

    new_request = ServiceRequest(
        client_id=client.id,
        professional_id=professional.id,
        description=description
    )

    db.session.add(new_request)
    db.session.commit()

    return jsonify({
        "msg": "Service request created successfully",
        "service_request": new_request.serialize()
    }), 201

@api_bp.route("/service-requests", methods=["GET"])
@jwt_required()
def get_service_requests():
    user_id = int(get_jwt_identity())

    user = db.session.get(User, user_id)

    if user is None:
        return jsonify({"msg": "User not found"}), 404

    if user.role == "client":
        service_requests = db.session.execute(
            db.select(ServiceRequest).where(
                ServiceRequest.client_id == user.id
            )
        ).scalars().all()

    elif user.role == "professional":
        service_requests = db.session.execute(
            db.select(ServiceRequest).where(
                ServiceRequest.professional_id == user.id
            )
        ).scalars().all()

    else:
        return jsonify({
            "msg": "Invalid user role"
        }), 403

    return jsonify([
        service_request.serialize()
        for service_request in service_requests
    ]), 200

@api_bp.route("/service-requests/<int:request_id>/status", methods=["PUT"])
@jwt_required()
def update_service_request_status(request_id):
    user_id = int(get_jwt_identity())

    user = db.session.get(User, user_id)

    if user is None:
        return jsonify({"msg": "User not found"}), 404

    if user.role != "professional":
        return jsonify({
            "msg": "Only professionals can update service request status"
        }), 403

    service_request = db.session.get(ServiceRequest, request_id)

    if service_request is None:
        return jsonify({
            "msg": "Service request not found"
        }), 404

    if service_request.professional_id != user.id:
        return jsonify({
            "msg": "You cannot update this service request"
        }), 403

    body = request.get_json(silent=True) or {}
    new_status = body.get("status")

    allowed_transitions = {
        "pending": "accepted",
        "accepted": "completed"
    }

    expected_status = allowed_transitions.get(service_request.status)

    if new_status != expected_status:
        return jsonify({
            "msg": f"Invalid status transition from {service_request.status}"
        }), 400

    service_request.status = new_status

    db.session.commit()

    return jsonify({
        "msg": "Service request status updated successfully",
        "service_request": service_request.serialize()
    }), 200

@api_bp.route("/service-requests/<int:request_id>/review", methods=["POST"])
@jwt_required()
def create_review(request_id):
    user_id = int(get_jwt_identity())

    user = db.session.get(User, user_id)

    if user is None:
        return jsonify({"msg": "User not found"}), 404

    if user.role != "client":
        return jsonify({
            "msg": "Only clients can create reviews"
        }), 403

    service_request = db.session.get(ServiceRequest, request_id)

    if service_request is None:
        return jsonify({
            "msg": "Service request not found"
        }), 404

    if service_request.client_id != user.id:
        return jsonify({
            "msg": "You cannot review this service request"
        }), 403

    if service_request.status != "completed":
        return jsonify({
            "msg": "The service must be completed before leaving a review"
        }), 400

    existing_review = db.session.execute(
        db.select(Review).where(
            Review.service_request_id == service_request.id
        )
    ).scalar_one_or_none()

    if existing_review:
        return jsonify({
            "msg": "This service request already has a review"
        }), 409

    body = request.get_json(silent=True) or {}

    rating = body.get("rating")
    comment = body.get("comment")

    if rating is None:
        return jsonify({
            "msg": "Rating is required"
        }), 400

    if not isinstance(rating, int) or rating < 1 or rating > 5:
        return jsonify({
            "msg": "Rating must be an integer between 1 and 5"
        }), 400

    new_review = Review(
        service_request_id=service_request.id,
        rating=rating,
        comment=comment
    )

    db.session.add(new_review)

    reviews = db.session.execute(
        db.select(Review)
        .join(ServiceRequest)
        .where(ServiceRequest.professional_id == service_request.professional_id)
    ).scalars().all()

    ratings = [review.rating for review in reviews]

    average_rating = sum(ratings) / len(ratings)

    professional_profile = db.session.execute(
        db.select(ProfessionalProfile).where(
            ProfessionalProfile.user_id == service_request.professional_id
        )
    ).scalar_one_or_none()

    if professional_profile:
        professional_profile.average_rating = average_rating

    db.session.commit()

    return jsonify({
        "msg": "Review created successfully",
        "review": new_review.serialize()
    }), 201

@api_bp.route("/service-requests/<int:request_id>/messages", methods=["POST"])
@jwt_required()
def create_message(request_id):
    user_id = int(get_jwt_identity())

    user = db.session.get(User, user_id)

    if user is None:
        return jsonify({"msg": "User not found"}), 404

    service_request = db.session.get(ServiceRequest, request_id)

    if service_request is None:
        return jsonify({"msg": "Service request not found"}), 404

    allowed_users = [
        service_request.client_id,
        service_request.professional_id
    ]

    if user.id not in allowed_users:
        return jsonify({
            "msg": "You are not part of this service request"
        }), 403

    body = request.get_json(silent=True) or {}
    content = body.get("content")

    if not content:
        return jsonify({
            "msg": "Message content is required"
        }), 400

    if user.id == service_request.client_id:
        receiver_id = service_request.professional_id
    else:
        receiver_id = service_request.client_id

    new_message = Message(
        sender_id=user.id,
        receiver_id=receiver_id,
        service_request_id=service_request.id,
        content=content
    )

    db.session.add(new_message)
    db.session.commit()

    return jsonify({
        "msg": "Message sent successfully",
        "message": new_message.serialize()
    }), 201

@api_bp.route("/service-requests/<int:request_id>/messages", methods=["GET"])
@jwt_required()
def get_messages(request_id):
    user_id = int(get_jwt_identity())

    user = db.session.get(User, user_id)

    if user is None:
        return jsonify({"msg": "User not found"}), 404

    service_request = db.session.get(ServiceRequest, request_id)

    if service_request is None:
        return jsonify({"msg": "Service request not found"}), 404

    allowed_users = [
        service_request.client_id,
        service_request.professional_id
    ]

    if user.id not in allowed_users:
        return jsonify({
            "msg": "You are not part of this service request"
        }), 403

    messages = db.session.execute(
        db.select(Message)
        .where(Message.service_request_id == service_request.id)
        .order_by(Message.created_at)
    ).scalars().all()

    return jsonify([
        message.serialize()
        for message in messages
    ]), 200

@api_bp.route("/professionals", methods=["GET"])
def get_professionals():
    category_id = request.args.get("category_id", type=int)

    query = db.select(ProfessionalProfile)

    if category_id:
        query = query.where(
            ProfessionalProfile.category_id == category_id
        )

    professionals = db.session.execute(
        query
    ).scalars().all()

    return jsonify([
        professional.serialize()
        for professional in professionals
    ]), 200

@api_bp.route("/professionals/<int:professional_id>", methods=["GET"])
def get_professional(professional_id):
    professional = db.session.get(
        ProfessionalProfile,
        professional_id
    )

    if professional is None:
        return jsonify({
            "msg": "Professional not found"
        }), 404

    reviews = db.session.execute(
        db.select(Review)
        .join(ServiceRequest)
        .where(
            ServiceRequest.professional_id == professional.user_id
        )
        .order_by(Review.created_at.desc())
    ).scalars().all()

    portfolio_images = db.session.execute(
        db.select(PortfolioImage)
        .where(
            PortfolioImage.professional_profile_id == professional.id
        )
        .order_by(PortfolioImage.created_at.desc())
    ).scalars().all()

    professional_data = professional.serialize()

    professional_data["reviews"] = [
        review.serialize()
        for review in reviews
    ]

    professional_data["portfolio_images"] = [
        image.serialize()
        for image in portfolio_images
    ]

    return jsonify({
        "professional": professional_data
    }), 200

@api_bp.route("/users/location", methods=["PUT"])
@jwt_required()
def update_user_location():
    user_id = int(get_jwt_identity())

    user = db.session.get(User, user_id)

    if user is None:
        return jsonify({"msg": "User not found"}), 404

    body = request.get_json(silent=True) or {}

    address = body.get("address")
    latitude = body.get("latitude")
    longitude = body.get("longitude")

    if latitude is None or longitude is None:
        return jsonify({
            "msg": "Latitude and longitude are required"
        }), 400

    user.address = address
    user.latitude = latitude
    user.longitude = longitude

    db.session.commit()

    return jsonify({
        "msg": "Location updated successfully",
        "user": user.serialize()
    }), 200

@api_bp.route("/professionals/nearby", methods=["GET"])
def get_nearby_professionals():
    latitude = request.args.get("latitude", type=float)
    longitude = request.args.get("longitude", type=float)
    radius = request.args.get("radius", default=20, type=float)

    if latitude is None or longitude is None:
        return jsonify({
            "msg": "Latitude and longitude are required"
        }), 400

    professionals = db.session.execute(
        db.select(ProfessionalProfile)
    ).scalars().all()

    nearby_professionals = []

    for professional in professionals:
        user = professional.user

        if user.latitude is None or user.longitude is None:
            continue

        distance = haversine_distance(
            latitude,
            longitude,
            user.latitude,
            user.longitude
        )

        if distance <= radius:
            professional_data = professional.serialize()
            professional_data["distance_km"] = round(distance, 2)

            nearby_professionals.append(professional_data)

    nearby_professionals.sort(
        key=lambda professional: professional["distance_km"]
    )

    return jsonify(nearby_professionals), 200

@api_bp.route("/professional-profile/portfolio", methods=["POST"])
@jwt_required()
def add_portfolio_image():
    user_id = int(get_jwt_identity())

    user = db.session.get(User, user_id)

    if user is None:
        return jsonify({"msg": "User not found"}), 404

    if user.role != "professional":
        return jsonify({
            "msg": "Only professionals can add portfolio images"
        }), 403

    profile = db.session.execute(
        db.select(ProfessionalProfile).where(
            ProfessionalProfile.user_id == user.id
        )
    ).scalar_one_or_none()

    if profile is None:
        return jsonify({
            "msg": "Professional profile not found"
        }), 404

    body = request.get_json(silent=True) or {}

    image_url = body.get("image_url")
    caption = body.get("caption")

    if not image_url:
        return jsonify({
            "msg": "Image URL is required"
        }), 400

    new_image = PortfolioImage(
        professional_profile_id=profile.id,
        image_url=image_url,
        caption=caption
    )

    db.session.add(new_image)
    db.session.commit()

    return jsonify({
        "msg": "Portfolio image added successfully",
        "portfolio_image": new_image.serialize()
    }), 201

@api_bp.route("/professional-profile/portfolio", methods=["GET"])
@jwt_required()
def get_portfolio_images():
    user_id = int(get_jwt_identity())

    user = db.session.get(User, user_id)

    if user is None:
        return jsonify({"msg": "User not found"}), 404

    if user.role != "professional":
        return jsonify({
            "msg": "Only professionals have a portfolio"
        }), 403

    profile = db.session.execute(
        db.select(ProfessionalProfile).where(
            ProfessionalProfile.user_id == user.id
        )
    ).scalar_one_or_none()

    if profile is None:
        return jsonify({
            "msg": "Professional profile not found"
        }), 404

    images = db.session.execute(
        db.select(PortfolioImage)
        .where(
            PortfolioImage.professional_profile_id == profile.id
        )
        .order_by(PortfolioImage.created_at.desc())
    ).scalars().all()

    return jsonify([
        image.serialize()
        for image in images
    ]), 200