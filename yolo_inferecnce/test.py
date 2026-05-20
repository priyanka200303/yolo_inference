from ultralytics import YOLO
model= YOLO("yolov8n.pt")
results= model("image.jpeg")
results[0].show()


