import torch
from ultralytics import YOLO
import onnx
import onnxsim

from ultralytics import YOLO
# 导出 onnx
model = YOLO(r"C:\Users\LENOVO\Desktop\best.pt")#path to your .pt model
results = model(task='detect', mode='predict', source=r'E:\github_project\ImprovedYoloV8\crackDatasetV1\crackDataset\images\train\5D030165EB597840390CC65DD5416D6E.jpg', line_width=3, show=True, save=True, device='cpu')
