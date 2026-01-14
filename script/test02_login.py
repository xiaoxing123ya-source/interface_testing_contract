import pytest
import json
from api.login import LoginApi

# 读取登录测试数据
with open("../data/login.json", "r", encoding="utf-8") as f:
    login_data = json.load(f)

# 参数化用例数据
login_params = [
    ("登录成功", login_data["success_case"], 200, "操作成功"),
    ("用户名空失败", login_data["empty_username"], 403, "Forbidden"),
    ("密码错误失败", login_data["wrong_password"], 500, "用户名或密码错误"),
    ("验证码错误失败", login_data["wrong_code"], 500, "验证码错误")
]

class TestLogin:
    """登录接口测试（自动使用uuid）"""
    def setup_class(self):
        self.login_api = LoginApi()
        self.login_api.get_verification_code()  # 自动获取uuid

    @pytest.mark.parametrize("case_name, data, expect_code, expect_msg", login_params)
    def test_login(self, case_name, data, expect_code, expect_msg):
        """登录参数化测试"""
        res = self.login_api.login(
            username=data["username"],
            password=data["password"],
            code=data["code"]
        )
        # 断言状态码
        assert res.status_code == expect_code, f"{case_name} 状态码错误：预期{expect_code}，实际{res.status_code}"
        # 断言提示语
        actual_msg = res.json().get("msg", "未返回msg字段")
        print(f"【{case_name}】实际返回的msg：{actual_msg}")
        assert expect_msg in res.json().get("msg", ""), f"{case_name} 提示语错误：预期{expect_msg}，实际{res.json()['msg']}"

    def test_login_token(self):
        """验证登录后获取token"""
        self.login_api.login(**login_data["success_case"])
        assert self.login_api.token is not None, "登录未返回token"