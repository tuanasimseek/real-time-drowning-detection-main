from ultralytics import YOLO

# YOLOv8 modelini başlat
model = YOLO('yolov7.yaml')

# Modeli eğitin
model.train(data='/Users/semanurcan/Desktop/DrowningDetection/Drowning Detection.v2i.yolov7pytorch/data.yaml', epochs=50, imgsz=640)
