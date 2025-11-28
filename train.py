from ultralytics import YOLO

model = YOLO("yolov8n.pt")

model.train(
    data="Z:/projects/obj-detection/dataset/coco128/data.yaml",
    epochs=5,
    imgsz=320,
    batch=2,
    device="cpu",
    workers=1,
    mosaic=0,
    augment=False
)

