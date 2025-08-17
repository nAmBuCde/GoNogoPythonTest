import os

import cv2
import subprocess
import threading
import tkinter as tk
from tkinter import simpledialog
import time

# ==== ファイル名入力用GUI ====
def get_filename():
    root = tk.Tk()
    root.withdraw()  # メインウィンドウを非表示

    filename = simpledialog.askstring("ユーザー名", "ユーザー名を入力してください:")
    return filename

# ==== Webカメラ録画処理 ====
def record_camera(output_path, stop_flag):
    cap = cv2.VideoCapture(0)
    fourcc = cv2.VideoWriter_fourcc(*'mp4v')
    out = cv2.VideoWriter(output_path, fourcc, 20.0, (640, 480))

    while not stop_flag["stop"]:
        ret, frame = cap.read()
        if ret:
            out.write(frame)
        else:
            break

    cap.release()
    out.release()

# ==== メイン処理 ====
def main():
    filename = get_filename()
    if not filename:
        print("キャンセルされました")
        return

    directory = "Movie"
    os.makedirs(directory, exist_ok=True)

    output_file = os.path.join(directory, f"{filename}.mp4")
    print(f"保存ファイル名: {output_file}")

    stop_flag = {"stop": False}

    # 録画スレッドを開始
    recording_thread = threading.Thread(target=record_camera, args=(output_file, stop_flag))
    recording_thread.start()

    # Unityのexeを起動
    process = subprocess.Popen(["Game/CatChicken.exe"])
    process.wait()  # Unityの終了を待つ

    # 録画終了
    stop_flag["stop"] = True
    recording_thread.join()

    print(f"録画完了: {output_file}")

if __name__ == "__main__":
    main()
