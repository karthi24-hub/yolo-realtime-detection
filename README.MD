YOLO Real-Time Object Detection

This project demonstrates real-time object detection using a custom-trained YOLOv8 model.
The model is trained on the COCO128 dataset, which contains 128 images with 80 categories for fast experimentation.

It includes:

Custom YOLO training

Dataset configuration

Real-time webcam object detection

Optimized settings for CPU systems

Lightweight and fast model suitable for demos and portfolios

📌 Project Overview

This project focuses on building a complete end-to-end YOLO pipeline, including:

Preparing dataset (YOLO format)

Training the YOLOv8 model

Saving model weights

Running real-time object detection using a webcam

The project demonstrates how to train and deploy an AI model locally with minimal hardware.

📂 Project Structure

train.py – Script used to train the YOLO model

detect_realtime.py – Used to perform real-time detection via webcam

requirements.txt – Dependencies required for the project

data/ – Contains dataset configuration (data.yaml)

README.md – Documentation for the project

Dataset images and labels are not included in the repository due to size.

🧠 Dataset

The project uses the COCO128 dataset, a small but well-balanced version of the COCO dataset.
It includes 128 images and 929 total object instances belonging to 80 classes.

This dataset is perfect for quick training and demonstrations.

🏋️ Model Training

The model is trained on the COCO128 dataset using lightweight YOLOv8 settings optimized for CPUs.
Training focuses on:

Fast performance

Lower image sizes

Minimal augmentation

Few epochs for quick results

Model outputs such as accuracy, precision, and recall are saved inside the runs/ directory.

🎥 Real-Time Object Detection

After training, the model is used in a real-time webcam detection script.

The detection window shows:

Bounding boxes

Class labels

Confidence scores

This demonstrates a fully working end-to-end object detection system.

📈 Model Performance

Some typical results after training on COCO128:

mAP50: Around 0.50

mAP50-95: Around 0.37

Precision: ~0.78

Recall: ~0.39

These values are expected due to:

Small dataset

Short training time

CPU optimization

✨ Features

Real-time YOLO object detection

CPU-optimized training

Beginner-friendly project structure

Works on low-end hardware

Perfect for portfolios and interviews

🚀 Future Enhancements

Planned improvements:

Add Streamlit-based web UI

Flask API for model inference

Export model to ONNX

Support for custom datasets

Deploy model in a cloud environment

output has showned


![YOLO Output](output/result.png)
<p align="center">
  <img src="output/result.png" width="500">
</p>


⭐ Support

If this project helped you, please consider giving it a star on GitHub! ⭐
