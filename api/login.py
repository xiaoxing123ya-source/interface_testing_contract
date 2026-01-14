import requests
from utils.config import BASE_URL, LOGIN_URL, VERIFICATION_URL, TIMEOUT


class LoginApi:
    """登录接口封装（自动获取uuid）"""

    def __init__(self):
        self.session = requests.Session()
        self.uuid = None  # 存储验证码uuid
        self.token = None  # 存储登录token

    def get_verification_code(self):
        """获取验证码接口，自动提取uuid（带重试）"""
        max_retry = 3
        for retry in range(max_retry):
            try:
                url = f"{BASE_URL}{VERIFICATION_URL}"
                # ========== 打印请求信息 ==========
                print("\n" + "-" * 60)
                print(f"【获取验证码】第{retry + 1}次请求")
                print(f"请求URL: {url}")
                print(f"请求方法: GET")
                print(f"请求Header: {dict(self.session.headers)}")
                print("-" * 60)

                res = self.session.get(url, timeout=TIMEOUT)

                # ========== 打印响应信息 ==========
                print(f"响应状态码: {res.status_code}")
                print(f"响应Header: {dict(res.headers)}")
                print(f"响应内容: {res.text}")
                print("-" * 60 + "\n")

                if res.status_code == 200:
                    res_json = res.json()
                    self.uuid = res_json.get("uuid")
                    # 校验uuid有效性
                    if self.uuid and len(self.uuid) == 32:
                        print(f"成功获取uuid：{self.uuid}")
                        return res
                    else:
                        print(f"第{retry + 1}次重试：uuid为空/格式错误")
                else:
                    print(f"验证码接口返回异常：{res.status_code}")
            except Exception as e:
                print(f"第{retry + 1}次重试：获取验证码失败 {e}")
        raise Exception("多次重试后仍未获取有效uuid，请检查接口")

    def login(self, username, password, code):
        """登录接口（自动使用已获取的uuid）"""
        if not self.uuid:
            raise Exception("请先调用get_verification_code获取uuid")

        url = f"{BASE_URL}{LOGIN_URL}"
        headers = {"Content-Type": "application/json"}
        data = {
            "username": username,
            "password": password,
            "code": code,
            "uuid": self.uuid  # 自动填充uuid
        }

        # ========== 打印请求信息 ==========
        print("\n" + "-" * 60)
        print(f"【登录接口】请求信息")
        print(f"请求URL: {url}")
        print(f"请求方法: POST")
        print(f"请求Header: {headers}")
        print(f"请求参数: {data}")
        print("-" * 60)

        try:
            res = self.session.post(url, json=data, headers=headers, timeout=TIMEOUT)

            # ========== 打印响应信息 ==========
            print(f"响应状态码: {res.status_code}")
            print(f"响应Header: {dict(res.headers)}")
            print(f"响应内容: {res.text}")
            print("-" * 60 + "\n")

            res_json = res.json()
            # 提取token并绑定到session
            if res.status_code == 200 and res_json.get("code") == 200:
                self.token = res_json.get("token")
                self.session.headers["Authorization"] = self.token
                print(f"登录成功，token：{self.token[:10]}...")
            return res
        except Exception as e:
            raise Exception(f"登录失败：{e}")

    def get_session(self):
        """获取带token的session"""
        return self.session