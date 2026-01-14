import pytest
import json
from api.login import LoginApi
from api.course import CourseApi
from utils.conftest import login_session
# 读取完整课程测试数据（使用原始字符串避免转义警告）
with open(r"../data/course.json", "r", encoding="utf-8") as f:
    course_data = json.load(f)


@pytest.fixture(scope="function")
def course_api(login_session):
    """
    课程接口夹具：
    1. 自动注入登录后的session
    2. 初始化CourseApi实例
    3. 用例执行后自动清理创建的课程
    """
    # 从全局夹具获取登录后的session
    session, _ = login_session
    course_api = CourseApi(session=session)

    # 记录创建的课程ID，用于后续清理
    created_course_ids = []

    # 重写add_course方法，自动记录创建的课程ID
    original_add_course = course_api.add_course

    def wrapped_add_course(data):
        res = original_add_course(data)
        cid = course_api.get_course_id()
        if cid:
            created_course_ids.append(cid)
        return res

    course_api.add_course = wrapped_add_course

    yield course_api  # 提供给测试用例使用

    # 用例执行后自动清理所有创建的课程
    for cid in created_course_ids:
        try:
            course_api.delete_course(course_id=cid)
        except Exception:
            # 忽略已删除/不存在的情况，避免清理失败
            pass


class TestCourse:
    """课程接口测试（无任何冗余登录代码）"""

    def test_add_normal_course(self, course_api):
        """正常用例：新增有效课程"""
        res = course_api.add_course(course_data["normal_course"])
        # 核心断言（HTTP状态码+业务码+课程ID）
        assert res.status_code == 200, f"新增课程HTTP状态码异常，预期200，实际{res.status_code}"
        res_json = res.json()
        assert res_json.get("code") == 200, f"新增课程业务失败，响应：{res_json}"
        assert course_api.get_course_id() is not None, "新增课程未返回有效ID"

    def test_add_empty_name_course(self, course_api):
        """异常用例：新增空名称课程"""
        res = course_api.add_course(course_data["empty_name_course"])
        res_json = res.json()
        # 断言HTTP状态码（参数校验失败通常返回400/403，根据实际接口调整）
        assert res.status_code in [400, 403], f"空名称课程HTTP状态码异常，实际{res.status_code}"
        # 断言业务提示语（优先用接口返回的msg，而非捕获异常）
        assert "名称不能为空" in res_json.get("msg", ""), f"空名称课程提示语异常，响应：{res_json}"

    def test_add_negative_price_course(self, course_api):
        """异常用例：新增负价格课程"""
        res = course_api.add_course(course_data["negative_price_course"])
        res_json = res.json()
        assert res.status_code in [400, 403], f"负价格课程HTTP状态码异常，实际{res.status_code}"
        assert "价格不能为负数" in res_json.get("msg", ""), f"负价格课程提示语异常，响应：{res_json}"

    def test_add_zero_price_course(self, course_api):
        """边界用例：新增零价格课程（免费课程）"""
        res = course_api.add_course(course_data["zero_price_course"])
        res_json = res.json()
        # 零价格通常是合法场景，断言成功
        assert res.status_code == 200, f"零价格课程HTTP状态码异常，实际{res.status_code}"
        assert res_json.get("code") == 200, f"零价格课程业务失败，响应：{res_json}"
        assert course_api.get_course_id() is not None, "零价格课程未返回有效ID"

    def test_add_long_name_course(self, course_api):
        """边界用例：新增超长名称课程"""
        res = course_api.add_course(course_data["long_name_course"])
        res_json = res.json()
        # 两种情况：1. 接口允许超长名称（断言成功）；2. 接口限制名称长度（断言异常）
        # 先按“允许”断言，若失败可调整为异常断言
        assert res.status_code == 200, f"超长名称课程HTTP状态码异常，实际{res.status_code}"
        assert res_json.get("code") == 200, f"超长名称课程业务失败，响应：{res_json}"
        # 额外断言名称是否正确保存
        course_id = course_api.get_course_id()
        query_res = course_api.get_course_list(params={"id": course_id})
        query_course = [c for c in query_res.json()["data"] if c["id"] == course_id][0]
        assert query_course["name"] == course_data["long_name_course"]["name"], "超长名称未正确保存"

    def test_add_invalid_subject_course(self, course_api):
        """异常用例：新增非法科目课程"""
        res = course_api.add_course(course_data["invalid_subject_course"])
        res_json = res.json()
        assert res.status_code in [400, 403], f"非法科目课程HTTP状态码异常，实际{res.status_code}"
        assert "科目不存在" in res_json.get("msg", "") or "科目ID无效" in res_json.get("msg", ""), \
            f"非法科目课程提示语异常，响应：{res_json}"

    def test_modify_course(self, course_api):
        """正常用例：修改课程信息"""
        # 1. 先新增课程
        course_api.add_course(course_data["normal_course"])
        course_id = course_api.get_course_id()
        assert course_id is not None, "新增课程失败，无法执行修改操作"

        # 2. 执行修改操作
        res = course_api.modify_course(course_id, course_data["modify_course"])
        res_json = res.json()

        # 3. 核心断言
        assert res.status_code == 200, f"修改课程HTTP状态码异常，实际{res.status_code}"
        assert res_json.get("code") == 200, f"修改课程业务失败，响应：{res_json}"

        # 4. 额外断言：查询确认修改生效
        query_res = course_api.get_course_list(params={"id": course_id})
        query_course = [c for c in query_res.json()["data"] if c["id"] == course_id][0]
        assert query_course["name"] == course_data["modify_course"]["name"], "课程名称未修改成功"
        assert query_course["price"] == course_data["modify_course"]["price"], "课程价格未修改成功"

    def test_query_course_by_id(self, course_api):
        """正常用例：根据ID查询课程"""
        # 1. 先新增课程
        course_api.add_course(course_data["normal_course"])
        course_id = course_api.get_course_id()
        assert course_id is not None, "新增课程失败，无法执行查询操作"

        # 2. 按ID查询
        res = course_api.get_course_list(params={"id": course_id})
        res_json = res.json()

        # 3. 核心断言
        assert res.status_code == 200, f"查询课程HTTP状态码异常，实际{res.status_code}"
        course_list = res_json.get("data", [])
        assert any(course.get("id") == course_id for course in course_list), f"未查询到ID为{course_id}的课程，响应：{res_json}"