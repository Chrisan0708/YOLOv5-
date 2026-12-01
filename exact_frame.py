import os

import cv2

VIDEO_PATH = "./test.mp4"
SAVE_DIR = "./images"
save_step = 30

# 自动创建文件夹，不存在就新建，存在也不报错
os.makedirs(SAVE_DIR, exist_ok=True)

video = cv2.VideoCapture(VIDEO_PATH)
num = 0

while True:
    ret, frame = video.read()
    if not ret:
        break
    num += 1
    if num % save_step == 0:
        save_path = os.path.join(SAVE_DIR, f"{num}.jpg")
        cv2.imwrite(save_path, frame)
        print(f"已保存：{save_path}")

video.release()
print("✅ 视频抽帧全部完成")
