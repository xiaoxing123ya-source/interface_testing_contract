import pytest
from api.login import LoginApi

class TestVerificationCode:
    """验证码接口测试（验证uuid自动获取）"""
    def test_get_verification_code(self):
        """测试获取验证码并提取uuid"""
        login_api = LoginApi()
        res = login_api.get_verification_code()
        # 断言
        assert res.status_code == 200, "验证码接口返回状态码异常"
        assert login_api.uuid is not None, "未提取到uuid"
        assert len(login_api.uuid) == 32, f"uuid格式错误：{login_api.uuid}"