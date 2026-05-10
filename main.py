import os
import time
import sys

def scan_logs(path, days):
    print(f"开始扫描路径: {path}, 清理 {days} 天前的日志...")

    # 获取当前时间
    now = time.time()
    # 换算秒数
    threshold = days * 24 * 3600

    if not os.path.exists(path):
        print("错误: 目标路径不存在！")
        return

    for item in os.listdir(path):
        item_path = os.path.join(path, item)

        # 只处理文件，跳过文件夹
        if os.path.isfile(item_path) and item.endswith('.log'):
            mtime = os.path.getmtime(item_path)
            age = now - mtime

            if age > threshold:
                print(f"发现过期文件: {item}, 最后修改于 {time.ctime(mtime)}")
                # 下一步在这里添加 shutil.move 的逻辑


if __name__ == "__main__":
    # 简单测试：扫描当前目录，清理 0 天前（所有）的 log
    scan_logs('.', 0)