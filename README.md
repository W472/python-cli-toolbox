# MyCLI 命令行工具箱

一个基于 Click 的个人命令行工具箱，把日常零散操作收进一个命令入口，并可打包成单个 exe 分发。

## 功能

| 命令 | 作用 |
|---|---|
| `mycli rename <folder> <prefix>` | 批量给文件加前缀 |
| `mycli find <folder> <ext>` | 递归查找指定扩展名文件 |
| `mycli log <filepath>` | 统计日志文件中的词频 |
| `mycli pwd -l 24` | 生成指定长度的强随机密码 |
| `mycli title <url>` | 抓取网页标题 |

## 技术栈

- Python 3、Click
- PyInstaller（`mycli.spec`）打包为独立可执行文件

## 目录结构

```
mycli.py          # 命令入口（Click group）
file_utils.py     # 重命名、文件查找
log_utils.py      # 日志词频统计
pwd_utils.py      # 密码生成
crawl_utils.py    # 网页标题抓取
mycli.spec        # PyInstaller 打包配置
```

## 快速开始

```bash
python -m venv venv
venv\Scripts\activate
pip install click requests pyinstaller
python mycli.py --help
```

打包：

```bash
pyinstaller mycli.spec
```

产物在 `dist/` 下；`dist/` 与 `build/` 不纳入版本管理。
