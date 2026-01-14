# test/test_login.py
import pytest
import json
import os
from api.login_api import LoginApi

def get_login_test_data():
    with open("D:\\testlearning\interface_testing_contract\data\login.json", "r", encoding="utf-8") as f:
        return json.load(f)
# 加载测试数据
login_test_data = get_login_test_data()

# 构造参数化用例数据
test_params = [
    ("登录成功", login_test_data["success_case"]),
    ("用户名空失败", login_test_data["empty_username_case"]),
    ("密码错误失败", login_test_data["wrong_password_case"]),
    ("验证码错误失败", login_test_data["wrong_code_case"])
]
class TestLogin:
    def setup_class(self):
        self.login_api = LoginApi()
    def teardown_class(self):
        self.login_api.clear()

    @pytest.mark.parametrize("case_name, case_data", test_params)
    def test_login(self, case_name, case_data):
        """登录参数化测试"""
        # 每次登录前重新获取验证码
        self.login_api.get_verification_code()
        # 执行登录
        res = self.login_api.login(
            username=case_data["username"],
            password=case_data["password"],
            code=case_data["code"]
        )
        res_json = res.json()
        # ========== 打印登录返回的全部信息 ==========
        print(f"\n===== 【{case_name}】登录返回完整信息 =====")
        print(f"1. HTTP状态码: {res.status_code}")
        print(f"2. 响应头: {dict(res.headers)}")
        print(f"3. 响应体（原始文本）: {res.text}")
        print(f"4. 响应体（JSON格式）: {json.dumps(res_json, ensure_ascii=False, indent=2)}")
        print("=" * 60)
        # 核心断言
        assert res_json.get("code") == case_data["expect_code"], \
            f"{case_name} - 业务code错误：预期{case_data['expect_code']}，实际{res_json.get('code')}"

        # 第三步：断言响应消息
        assert case_data["expect_msg"] in res_json.get("msg", ""), \
            f"{case_name} - 消息错误：预期包含{case_data['expect_msg']}，实际{res_json.get('msg')}"
        # 登录成功额外断言token
        if case_name == "登录成功":
            assert self.login_api.get_token() is not None, "登录成功但未返回token"