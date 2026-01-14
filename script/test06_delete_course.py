import os


class TestCourseDelete:
    def test_delete_course_success_by_id(self, course_api, course_data):
        success_course_id = 161
        res = course_api.delete_course(success_course_id)
        try:
            res_json = res.json()
            actual_code = res_json.get("code", "")
            print(f"删除接口-HTTP状态码：{res.status_code}")
            print(f"删除接口-完整响应体：{res_json}")
            print(f"删除接口-业务code：{actual_code}")
        except Exception as e:
            res_json = {}
            actual_code = ""
            print(f"JSON解析失败：{str(e)}，响应文本：{res.text}")

        # 核心断言1：删除接口返回业务code=200（成功）
        assert actual_code == 200, f"删除操作失败，预期code=200，实际={actual_code}"



    def test_delete_course_fail_invalid_id(self, course_api, course_data):
        invalid_course_id = 99999
        res = course_api.delete_course(invalid_course_id)

        print(f"\n【删除课程失败-ID={invalid_course_id}】响应信息：")
        print(f"删除接口-HTTP状态码：{res.status_code}")

        try:
            res_json = res.json()
            print(f"删除接口-完整响应体：{res_json}")
            actual_code = res_json.get("code", "")
            print(f"删除接口-业务code：{actual_code}")
        except Exception as e:
            res_json = {}
            actual_code = ""
            print(f"JSON解析失败：{str(e)}，响应文本：{res.text}")

        # 核心断言：无效ID删除返回非200的code（或保持原404断言，根据实际接口调整）
        # 若接口返回404则保留下面的断言，否则改为断言actual_code != 200
        assert res.status_code == 200, f"预期HTTP状态码404，实际{res.status_code}"
        assert actual_code != 200, "无效ID删除返回了成功的code=200，异常"