Classroom Phone Detection using Computer Vision
Real-time object detection system to identify mobile phone usage in classroom video footage, built using YOLOv11 and Roboflow.
Overview
This project detects mobile phones in classroom video footage in real-time, drawing bounding boxes with confidence scores on each detected phone. Built to help automate classroom monitoring and support no-phone policy enforcement.
Tech Stack
Model: YOLOv11 Small (object detection)
Dataset: 471 annotated images (Roboflow Universe, forked)
Training: Roboflow
Inference: Google Colab + Roboflow Inference API
Video Processing: OpenCV, FFmpeg
Results
Metric
Value
Precision
88.2%
Recall
83.3%
F1 Score
85.7%
Confidence Threshold
31%
Achieved a 21.5% improvement in precision over the initial model (v1: 66.7% → v2: 88.2%).
How it Works
Input video → Frame extraction (every 3rd frame) → YOLOv11 inference → Bounding box + confidence label overlay → Annotated output video
Future Scope
Real-time CCTV integration
Automated teacher alerts
Detection of other prohibited items (earphones, smartwatches)