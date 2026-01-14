import pytest

class TestCourseAdd:
    def test_add_success(self, course_api, course_data):
        """新增课程成功"""
        data = course_data["add_success"]
        res = course_api.add_course(data)
        res_json = res.json()
        print(f"\n【新增课程成功】响应信息：")
        print(f"HTTP状态码：{res.status_code}")
        print(f"业务code：{res_json['code']}")
        print(f"响应消息：{res_json['msg']}")
        if course_api.get_course_id():
            print(f"新增课程ID：{course_api.get_course_id()}")
        assert res.status_code == 200
        assert res_json["code"] == data["expect_code"]
        assert data["expect_msg"] in res_json["msg"]
        assert course_api.get_course_id() is not None

    @pytest.mark.xfail(reason="重复名称预期失败")
    def test_add_fail_duplicate(self, course_api, course_data):
        """重复名称新增失败"""
        data = course_data["add_fail_duplicate"]
        res = course_api.add_course(data)
        res_json = res.json()
        print(f"\n【新增课程失败-缺少必填参数】响应信息：")
        print(f"HTTP状态码：{res.status_code}")
        print(f"业务code：{res_json['code']}")
        print(f"响应消息：{res_json['msg']}")

        assert res.status_code == 200
        assert res_json["code"] == data["expect_code"]
        assert data["expect_msg"] in res_json["msg"]