# YOLOv8-RKNN-Deployment

***This ultarlytics-main project is an instance containing several improved YOLOv8 versions.***

# Requirements

*First, download [`rknn_model_zoo`](https://github.com/airockchip/rknn_model_zoo)*

*1.For Rknn conversion,create an environment named Rknn or whatever you like ,activate it and run this command:*
```bash
pip install -r requirementsRknn.txt
```
*2.For YOLOv8,create another environment,activate it and run this:*
```bash
1.pip install -r requirementsYOLOv8.txt
2.cd ultralytics-main
3.pip install -e . ( 2 and 3 Optional,if you want to improve YOLOv8 by yourself,they are needed. )
```
*Or just simple training YOLOv8:*
```bash
1.conda install pytorch==2.0.0 torchvision==0.15.0 torchaudio==2.0.0 pytorch-cuda=11.8 -c pytorch -c nvidia
2.pip install ultralytics
3.pip install -e .
```

## YOLOv8 Training
There are two main ways for training:

**1. Writing Python script**

**2. Editing `.yaml` file (Recommended)**

Both methods have examples in this project.

**Usage Example**:
```bash
yolo cfg=ultralytics/cfg/default.yaml
```

## Format Conversion
1. First, convert your `best.pt` to `.ONNX` after modifying:
   - [`ultralytics-main/ultralytics/nn/modules/head.py`](./ultralytics-main/ultralytics/nn/modules/head.py) (Line 68)
   - [`ultralytics-main/ultralytics/engine/model.py`](./ultralytics-main/ultralytics/engine/model.py) (Line 149)

2. Then modify:
   - [`rknn_model_zoo/examples/yolov8/python/yolov8.py`](./rknn_model_zoo/examples/yolov8/python/yolov8.py) (Class list,Parameters)
   - [`rknn_model_zoo/examples/yolov8/python/convert.py`](./rknn_model_zoo/examples/yolov8/python/convert.py) (Path)

**Conversion Command**:
```bash
1.python exportONNX.py
2.python convert.py best.onnx rk3588
```

## C++ Deployment on RK3588

You can refer to [YOLOv8-NPU](https://github.com/Qengineering/YoloV8-NPU).

[RKNN_API](https://pan.baidu.com/s/1dgQT8NqBYRfgV9vGcBunQg) extraction code: **bg8b** 

[RKNN_C++_Reasoning](https://pan.baidu.com/s/1LLINkpyldZH23u5UfP8XgA) extraction code: **h77p** 

## License

[MIT](https://choosealicense.com/licenses/mit/)



