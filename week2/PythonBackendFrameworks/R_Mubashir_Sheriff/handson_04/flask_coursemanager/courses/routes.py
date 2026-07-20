from flask import Blueprint, request, jsonify
from extensions import db
from courses.models import Course, Enrollment

courses_bp = Blueprint("courses", __name__, url_prefix="/api/courses")


@courses_bp.route("/", methods=["GET"])
def list_courses():
    courses = Course.query.all()
    return jsonify({"status": "success", "data": [c.to_dict() for c in courses]})


@courses_bp.route("/", methods=["POST"])
def create_course():
    body = request.get_json() or {}
    course = Course(name=body.get("name"), code=body.get("code"),
                     credits=body.get("credits"), department_id=body.get("department_id"))
    db.session.add(course)
    db.session.commit()
    return jsonify({"status": "success", "data": course.to_dict()}), 201


@courses_bp.route("/<int:course_id>/", methods=["GET"])
def get_course(course_id):
    course = Course.query.get_or_404(course_id)
    return jsonify({"status": "success", "data": course.to_dict()})


@courses_bp.route("/<int:course_id>/", methods=["PUT"])
def update_course(course_id):
    course = Course.query.get_or_404(course_id)
    body = request.get_json() or {}
    for field in ["name", "code", "credits", "department_id"]:
        if field in body:
            setattr(course, field, body[field])
    db.session.commit()
    return jsonify({"status": "success", "data": course.to_dict()})


@courses_bp.route("/<int:course_id>/", methods=["DELETE"])
def delete_course(course_id):
    course = Course.query.get_or_404(course_id)
    db.session.delete(course)
    db.session.commit()
    return "", 204


@courses_bp.route("/<int:course_id>/students/", methods=["GET"])
def course_students(course_id):
    Course.query.get_or_404(course_id)  # 404 if course doesn't exist
    enrollments = Enrollment.query.filter_by(course_id=course_id).all()
    students = [e.student.to_dict() for e in enrollments]
    return jsonify({"status": "success", "data": students})