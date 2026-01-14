class TestCourseModify:
    def test_modify_success(self, course_api, course_data):
        """修改课程成功"""
        # 前置：新增课程
        course_api.add_course(course_data["add_success"])
        # 执行修改
        modify_data = course_data["modify_success"]
        res = course_api.modify_course(modify_data)
        res_json = res.json()

        assert res.status_code == 200
        assert res_json["code"] == modify_data["expect_code"]
        assert modify_data["expect_msg"] in res_json["msg"]
        # 验证修改结果
        assert course_api.get_course_list({"name": modify_data["name"]}).json()["total"] > 0