"""Computer Vision Service Layer"""
from datetime import datetime, timedelta
from sqlalchemy import func, desc

class VisionServiceImpl:
    def __init__(self, session): self.session = session
    
    def get_summary_metrics(self):
        from app.config.settings import Image, Detection
        total_images = self.session.query(func.count(Image.id)).scalar() or 0
        processed = self.session.query(func.count(Image.id)).filter(Image.processed == True).scalar() or 0
        total_detections = self.session.query(func.count(Detection.id)).scalar() or 0
        avg_confidence = self.session.query(func.avg(Detection.confidence)).scalar() or 0.0
        return {'total_images': total_images, 'processed': processed, 'detections': total_detections, 'avg_confidence': float(avg_confidence)}
    
    def get_recent_images(self, limit=20):
        from app.config.settings import Image
        images = self.session.query(Image).order_by(desc(Image.upload_date)).limit(limit).all()
        return [{'id': i.id, 'filename': i.filename, 'processed': i.processed, 'date': i.upload_date.isoformat()} for i in images]
    
    def get_object_classes_distribution(self):
        from app.config.settings import Detection
        classes = self.session.query(Detection.object_class, func.count(Detection.id)).group_by(Detection.object_class).all()
        return {cls: count for cls, count in classes}
    
    def get_high_confidence_detections(self, threshold=0.8, limit=20):
        from app.config.settings import Detection
        detections = self.session.query(Detection).filter(Detection.confidence >= threshold).order_by(desc(Detection.confidence)).limit(limit).all()
        return [{'class': d.object_class, 'confidence': float(d.confidence), 'timestamp': d.detection_timestamp.isoformat()} for d in detections]
    
    def get_detections_by_image(self, image_id):
        from app.config.settings import Detection
        detections = self.session.query(Detection).filter(Detection.image_id == image_id).all()
        return [{'class': d.object_class, 'confidence': float(d.confidence)} for d in detections]
    
    def get_daily_processing_stats(self, days=7):
        from app.config.settings import Image
        start_date = datetime.utcnow() - timedelta(days=days)
        daily = self.session.query(func.date(Image.upload_date), func.count(Image.id)).filter(Image.upload_date >= start_date).group_by(func.date(Image.upload_date)).all()
        return [{'date': str(d[0]), 'count': d[1]} for d in daily]
    
    def get_processing_queue(self):
        from app.config.settings import Image
        queued = self.session.query(func.count(Image.id)).filter(Image.processed == False).scalar() or 0
        return {'pending_count': queued}
    
    def get_model_performance(self):
        from app.config.settings import VisionMetric
        latest = self.session.query(VisionMetric).order_by(desc(VisionMetric.metric_date)).first()
        if latest:
            return {'avg_confidence': float(latest.avg_detection_confidence), 'top_object': latest.top_object}
        return {'avg_confidence': 0.0, 'top_object': None}
