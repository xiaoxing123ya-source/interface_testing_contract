import pytest
from api.login_api import LoginApi
from api.course_api import CourseApi
from api.contract_api import ContractApi
import json
@pytest.fixture(scope="session")
def login_token():
    login_api = LoginApi()
    # 获取验证码
    login_api.get_verification_code()
    login_api.login(
        username="admin",
        password="HM_2023_test",
        code="2"
    )
    yield login_api.get_token()

@pytest.fixture(scope="function")
def course_api(login_token):
    """每个用例一个课程接口实例，自动清理"""
    api = CourseApi(login_token)
    yield api
    # 后置清理：删除当前用例创建的课程
    if api.get_course_id():
        api.delete_course()

@pytest.fixture(scope="function")
def course_data():
    """读取课程测试数据"""
    with open("D:\\testlearning\interface_testing_contract\data\course.json", "r", encoding="utf-8") as f:
        return json.load(f)

@pytest.fixture(scope="function")
def contract_api(login_token):
    api = ContractApi(login_token)
    yield api
    # 后置清理：删除当前用例创建的合同
    if api.get_contract_id():
        api.delete_contract()

# 3. 合同测试数据夹具
@pytest.fixture(scope="function")
def contract_data():
    with open("D:\\testlearning\interface_testing_contract\data\contract.json", "r", encoding="utf-8") as f:
        return json.load(f)