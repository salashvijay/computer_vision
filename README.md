# Computer Vision Platform

**ML Portfolio Project**: YOLOv8-based object detection with batch image processing.

## Features
- ✅ YOLOv8 object detection
- ✅ Batch image processing
- ✅ Bounding box extraction
- ✅ Confidence scoring
- ✅ GPU acceleration support
- ✅ Interactive detection dashboard
- ✅ REST API (10+ endpoints)

## Quick Start
```bash
bash setup.sh
python run.py
```

## API Endpoints
- `GET /api/health` - Health check
- `GET /api/summary` - Processing stats
- `GET /api/images` - Recent images
- `GET /api/classes` - Object classes
- `GET /api/high-confidence` - High-confidence detections
- `GET /api/daily-stats` - Processing trend
- `GET /api/queue` - Pending images
- `GET /api/performance` - Model performance
- `GET /api/image/<id>/detections` - Image detections
- `POST /api/process` - Mark image processed

## Docker Deployment
```bash
docker build -t computer-vision .
docker run -p 5007:5007 computer-vision
```

## Models
- YOLOv8 (COCO weights): 80 object classes
- Confidence threshold: 0.5 (configurable)
- GPU support: Optional (set ENABLE_GPU=true)

## Database Schema
- Image: metadata, storage path
- Detection: class, confidence, bbox
- VisionMetric: daily aggregation
