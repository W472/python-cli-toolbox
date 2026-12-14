# log_utils.py
import re
from collections import Counter

def analyze_log(filepath):
    """统计日志文件中的单词频率"""
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            text = f.read()
    except FileNotFoundError:
        print(f"错误：文件 '{filepath}' 不存在")
        return
    # 提取所有英文单词（连续字母）
    words = re.findall(r'[a-zA-Z]+', text.lower())
    counter = Counter(words)
    print(f"总单词数: {len(words)}")
    print("最常见的 10 个单词:")
    for word, count in counter.most_common(10):
        print(f"  {word}: {count}")