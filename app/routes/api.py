"""Computer Vision API Routes"""
from flask import Blueprint, jsonify, request
from app.services.vision_service import VisionServiceImpl
from sqlalchemy.orm import Session

api_bp = Blueprint('api', __name__, url_prefix='/api')

def get_service(db_session: Session):
    return VisionServiceImpl(db_session)

@api_bp.route('/health', methods=['GET'])
def health(): return jsonify({'status': 'healthy'}), 200

@api_bp.route('/summary', methods=['GET'])
def summary():
    from app import db
    service = get_service(db.session)
    return jsonify(service.get_summary_metrics()), 200

@api_bp.route('/images', methods=['GET'])
def images():
    from app import db
    service = get_service(db.session)
    limit = request.args.get('limit', 20, type=int)
    return jsonify(service.get_recent_images(limit)), 200

@api_bp.route('/classes', methods=['GET'])
def classes():
    from app import db
    service = get_service(db.session)
    return jsonify(service.get_object_classes_distribution()), 200

@api_bp.route('/high-confidence', methods=['GET'])
def high_conf():
    from app import db
    service = get_service(db.session)
    threshold = request.args.get('threshold', 0.8, type=float)
    return jsonify(service.get_high_confidence_detections(threshold)), 200

@api_bp.route('/daily-stats', methods=['GET'])
def daily_stats():
    from app import db
    service = get_service(db.session)
    days = request.args.get('days', 7, type=int)
    return jsonify(service.get_daily_processing_stats(days)), 200

@api_bp.route('/queue', methods=['GET'])
def queue():
    from app import db
    service = get_service(db.session)
    return jsonify(service.get_processing_queue()), 200

@api_bp.route('/performance', methods=['GET'])
def perf():
    from app import db
    service = get_service(db.session)
    return jsonify(service.get_model_performance()), 200

@api_bp.route('/image/<int:image_id>/detections', methods=['GET'])
def image_detections(image_id):
    from app import db
    service = get_service(db.session)
    return jsonify(service.get_detections_by_image(image_id)), 200

@api_bp.route('/process', methods=['POST'])
def process_image():
    from app import db
    from app.config.settings import Image
    data = request.get_json()
    image = db.session.query(Image).filter_by(id=data.get('image_id')).first()
    if image:
        image.processed = True
        db.session.commit()
        return jsonify({'message': 'Image marked processed'}), 200
    return jsonify({'error': 'Not found'}), 404
