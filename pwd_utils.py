# pwd_utils.py
import secrets
import string

def generate_password(length=16):
    """生成一个强随机密码"""
    alphabet = string.ascii_letters + string.digits + "!@#$%^&*"
    password = ''.join(secrets.choice(alphabet) for _ in range(length))
    print(f"生成的密码: {password}")