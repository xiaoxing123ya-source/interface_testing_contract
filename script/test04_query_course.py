class TestCourseQuery:
    def test_query_exist(self, course_api, course_data):
        """查询存在的课程"""
        # 前置：新增课程
        course_api.add_course(course_data["add_success"])
        # 执行查询
        query_data = course_data["query_exist"]
        res = course_api.get_course_list(query_data["params"])
        res_json = res.json()

        assert res.status_code == 200
        assert res_json["code"] == query_data["expect_code"]
        assert query_data["expect_msg"] in res_json["msg"]
        assert res_json["total"] > query_data["expect_total_gt"]

    def test_query_not_exist(self, course_api, course_data):
        """查询不存在的课程"""
        query_data = course_data["query_not_exist"]
        res = course_api.get_course_list(query_data["params"])
        res_json = res.json()

        assert res.status_code == 200
        assert res_json["code"] == query_data["expect_code"]
        assert query_data["expect_msg"] in res_json["msg"]
        assert res_json["total"] == query_data["expect_total"]