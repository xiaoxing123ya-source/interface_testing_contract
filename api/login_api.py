import requests
from utils.config import *


class LoginApi:
    """登录接口封装（简洁版）"""

    def __init__(self):
        self.uuid = None  # 存储验证码uuid
        self.token = None  # 存储登录token

    def get_verification_code(self):
        """获取验证码（提取uuid）"""
        url = f"{BASE_URL}{VERIFICATION_URL}"
        try:
            res = requests.get(url, timeout=TIMEOUT)
            if res.status_code == 200:
                res_json = res.json()
                self.uuid = res_json.get("uuid")
            return res
        except Exception as e:
            raise Exception(f"获取验证码异常: {str(e)}")

    def login(self, username, password, code):
        """登录接口（携带uuid）"""
        if not self.uuid:
            raise Exception("请先调用get_verification_code获取uuid")

        url = f"{BASE_URL}{LOGIN_URL}"
        headers = {"Content-Type": "application/json"}
        data = {
            "username": username,
            "password": password,
            "code": code,
            "uuid": self.uuid
        }

        try:
            res = requests.post(url, json=data, headers=headers, timeout=TIMEOUT)
            if res.status_code == 200:
                res_json = res.json()
                self.token = res_json.get("token")
            return res
        except Exception as e:
            raise Exception(f"登录请求异常: {str(e)}")

    def get_token(self):
        """获取登录token"""
        return self.token

    def clear(self):
        """清空缓存"""
        self.uuid = None
        self.token = None