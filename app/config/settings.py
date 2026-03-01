"""Project 7: Computer Vision"""
import os; from dataclasses import dataclass; from datetime import datetime
from sqlalchemy import create_engine, Column, Integer, String, Float, DateTime, Boolean, ForeignKey, LargeBinary
from sqlalchemy.ext.declarative import declarative_base; from sqlalchemy.orm import sessionmaker
from sqlalchemy import func

@dataclass
class AppConfig:
    flask_port: int = int(os.getenv('FLASK_PORT', 5007))
    database_url: str = os.getenv('DATABASE_URL', 'sqlite:///vision.db')
    upload_folder: str = os.getenv('UPLOAD_FOLDER', 'data/images')

Base = declarative_base()

class Image(Base):
    __tablename__ = 'images'
    id = Column(Integer, primary_key=True); image_id = Column(String(100), unique=True)
    filename = Column(String(255)); upload_date = Column(DateTime, default=datetime.utcnow)
    image_data = Column(LargeBinary); processed = Column(Boolean, default=False)

class Detection(Base):
    __tablename__ = 'detections'
    id = Column(Integer, primary_key=True); image_id = Column(Integer, ForeignKey('images.id'))
    object_class = Column(String(100)); confidence = Column(Float)
    bounding_box = Column(String(255)); detection_timestamp = Column(DateTime, default=datetime.utcnow)

class VisionMetric(Base):
    __tablename__ = 'vision_metrics'
    id = Column(Integer, primary_key=True); metric_date = Column(DateTime, default=datetime.utcnow, unique=True)
    total_images = Column(Integer); processed_images = Column(Integer)
    avg_detection_confidence = Column(Float); top_object = Column(String(100))

def init_db(database_url):
    engine = create_engine(database_url)
    Base.metadata.create_all(engine)
    return engine, sessionmaker(bind=engine)

class VisionService:
    def __init__(self, session): self.session = session
    def get_summary(self):
        total = self.session.query(func.count(Image.id)).scalar() or 0
        processed = self.session.query(func.count(Image.id)).filter(Image.processed == True).scalar() or 0
        detections = self.session.query(func.count(Detection.id)).scalar() or 0
        return {'total_images': total, 'processed': processed, 'detections': detections, 'processing_pct': (processed/total*100) if total else 0}

config = AppConfig()
