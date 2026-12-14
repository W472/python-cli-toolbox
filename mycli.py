# mycli.py
import click
from file_utils import rename_files, find_files
from log_utils import analyze_log
from pwd_utils import generate_password
from crawl_utils import get_title

@click.group()
def cli():
    """MyCLI —— 个人命令行工具箱"""
    pass

@cli.command()
@click.argument('folder')
@click.argument('prefix')
def rename(folder, prefix):
    """批量重命名文件：给文件添加前缀"""
    rename_files(folder, prefix)

@cli.command()
@click.argument('folder')
@click.argument('extension')
def find(folder, extension):
    """递归查找指定扩展名的文件"""
    find_files(folder, extension)

@cli.command()
@click.argument('filepath')
def log(filepath):
    """统计日志文件中单词出现频率"""
    analyze_log(filepath)

@cli.command()
@click.option('--length', '-l', default=16, help='密码长度，默认16')
def pwd(length):
    """生成强随机密码"""
    generate_password(length)

@cli.command()
@click.argument('url')
def crawl(url):
    """抓取网页标题"""
    get_title(url)

if __name__ == '__main__':
    import sys
    # 如果没有命令行参数，就显示交互菜单
    if len(sys.argv) == 1:
        print("=== MyCLI 工具箱 ===")
        print("1. 批量重命名文件")
        print("2. 查找文件")
        print("3. 日志统计")
        print("4. 生成密码")
        print("5. 抓取网页标题")
        choice = input("请输入数字选择功能: ").strip()
        if choice == '1':
            folder = input("文件夹路径: ").strip()
            prefix = input("前缀: ").strip()
            rename_files(folder, prefix)
        elif choice == '2':
            folder = input("文件夹路径: ").strip()
            ext = input("扩展名(不含点): ").strip()
            find_files(folder, ext)
        elif choice == '3':
            fp = input("日志文件路径: ").strip()
            analyze_log(fp)
        elif choice == '4':
            length = input("密码长度(默认16): ").strip()
            length = int(length) if length.isdigit() else 16
            generate_password(length)
        elif choice == '5':
            url = input("网址: ").strip()
            get_title(url)
        else:
            print("无效选择")
        input("按回车键退出...")
    else:
        # 有命令行参数时，直接调用 click
        cli()