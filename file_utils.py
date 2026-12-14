# file_utils.py
import os
import glob

def rename_files(folder, prefix):
    """给文件夹内所有文件添加前缀"""
    if not os.path.exists(folder):
        print(f"错误：文件夹 '{folder}' 不存在")
        return
    files = [f for f in os.listdir(folder) if os.path.isfile(os.path.join(folder, f))]
    if not files:
        print("文件夹为空，没有文件可重命名。")
        return
    for filename in files:
        old_path = os.path.join(folder, filename)
        new_path = os.path.join(folder, prefix + filename)
        os.rename(old_path, new_path)
        print(f"重命名: {filename} -> {prefix + filename}")
    print("完成！")

def find_files(folder, extension):
    """递归查找指定扩展名的文件"""
    if not os.path.exists(folder):
        print(f"错误：文件夹 '{folder}' 不存在")
        return
    pattern = os.path.join(folder, f"**/*.{extension}")
    found = glob.glob(pattern, recursive=True)
    if not found:
        print(f"没有找到 .{extension} 文件")
    else:
        for f in found:
            print(f)