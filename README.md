# YOLOv5 自定义目标检测：海滩场景（dog / woman / man / ball）

用 YOLOv5s 在自建数据集上微调，检测视频中的 4 类目标，覆盖抽帧 → 标注 → 训练 → 推理全流程。验证集 **mAP50 0.968 / mAP50-95 0.550**，单帧推理约 16 ms。

![检测结果](docs/demo.jpg)

## 方案

- **数据**：从 1920×1080 / 50 fps 的海滩视频每 30 帧抽一帧，得到 61 张；labelImg 按 YOLO 格式标注 4 类；按 8:2 划分训练集 48 张、验证集 13 张（不重叠）。
- **模型**：`yolov5s.pt`（COCO 预训练）微调 100 轮，SGD，640×640，batch 4，默认数据增强。
- **指标**：验证集 52 个实例，P 0.827 / R 0.973 / mAP50 0.968 / mAP50-95 0.550。
- **难点**：红色小球直径仅约 30 像素、背景是密集海浪纹理，`ball` 的 mAP50-95 只有 0.309（P 0.604），明显拉低整体定位精度。

## 指标

| 类别  | 实例数 | P     | R     | mAP50 | mAP50-95 |
| ----- | ------ | ----- | ----- | ----- | -------- |
| all   | 52     | 0.827 | 0.973 | 0.968 | 0.550    |
| dog   | 13     | 0.921 | 0.893 | 0.951 | 0.649    |
| woman | 13     | 0.818 | 1.000 | 0.995 | 0.524    |
| man   | 13     | 0.966 | 1.000 | 0.995 | 0.719    |
| ball  | 13     | 0.604 | 1.000 | 0.932 | 0.309    |

![训练曲线](docs/results.png)

## 数据集

`datasets/` 随仓库提供（46 MB，61 张图 + 同名标注），可直接复现训练。

| 类别  | 训练集 | 验证集 |
| ----- | ------ | ------ |
| dog   | 49     | 13     |
| woman | 48     | 13     |
| man   | 48     | 13     |
| ball  | 38     | 13     |
| 合计  | 183    | 52     |

`datasets/test.yaml`：`nc: 4`，`names: ['dog', 'woman', 'man', 'ball']`；标注每行为 `类别 中心x 中心y 宽 高`（归一化到 0–1）。

## 复现

```bash
pip install -r requirements.txt
python train.py  --data datasets/test.yaml --weights yolov5s.pt --epochs 100 --batch-size 4 --imgsz 640
python val.py    --weights best.pt --data datasets/test.yaml
python detect.py --weights best.pt --source result.mp4
```

环境：Python 3.10 · PyTorch 2.9.1（CUDA 12.8）· RTX 5070 Laptop。

## 文件

- `best.pt`：训练权重（YOLOv5s，100 轮）
- `result.mp4`：检测结果视频（20 秒）；`frame_01~03.png`：检测截图
- `exact_frame.py`：抽帧脚本；`datasets/test.yaml`：数据集配置
- `docs/`：README 配图（检测效果、训练曲线）
