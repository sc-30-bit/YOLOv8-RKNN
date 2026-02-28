from ultralytics.nn import DetectionModel

yaml_path = r'E:\github_project\ImprovedYoloV8\ultralytics-main\ultralytics\cfg\models\v8\myolov8_ContextGuided.yaml'
# 改进的模型结构路径

# 传入模型网络结构配置文件cfg, nc为模型检测类别数
DetectionModel(cfg=yaml_path)

