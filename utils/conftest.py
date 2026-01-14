import pytest
from api.login import LoginApi

@pytest.fixture(scope="session")
def login_session():
    """全局夹具：获取登录后的session（自动获取uuid+登录）"""
    login_api = LoginApi()
    # 自动获取验证码uuid
    login_api.get_verification_code()
    # 登录（使用默认测试账号）
    login_api.login(
        username="admin",
        password="HM_2023_test",
        code="2"
    )
    # 返回带token的session和登录实例
    yield login_api.get_session(), login_api