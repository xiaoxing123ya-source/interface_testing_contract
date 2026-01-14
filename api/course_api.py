import requests
import time
from utils.config import *

class CourseApi:
    def __init__(self, token):
        self.token = token
        self.course_id = None
        self.last_course_name = None
        self.headers = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {token}"
        }

    # 新增课程
    def add_course(self, course_data):
        self.last_course_name = course_data["name"]
        res = requests.post(
            f"{BASE_URL}{COURSE_BASE}",
            json=course_data,
            headers=self.headers,
            timeout=TIMEOUT
        )
        if res.status_code == 200 and res.json().get("code") == 200:
            self.course_id = self._get_course_id_by_name()
        return res

    # 内部：通过名称查ID
    def _get_course_id_by_name(self, max_retry=3, interval=1):
        for _ in range(max_retry):
            res = self.get_course_list({"name": self.last_course_name})
            if res.status_code == 200:
                for course in res.json().get("rows", []):
                    if course["name"] == self.last_course_name and course["isDelete"] == 0:
                        return course["id"]
            time.sleep(interval)
        return None

    # 查询课程列表
    def get_course_list(self, params=None):
        return requests.get(
            f"{BASE_URL}{COURSE_INQUIRE}",
            params=params,
            headers=self.headers,
            timeout=TIMEOUT
        )

    # 修改课程
    def modify_course(self, modify_data):
        if not self.course_id:
            raise Exception("无课程ID")
        modify_data["id"] = self.course_id
        return requests.put(
            f"{BASE_URL}{COURSE_MODIFY}",
            json=modify_data,
            headers=self.headers,
            timeout=TIMEOUT
        )

    # 删除课程
    def delete_course(self, course_id=None):
        target_id = course_id or self.course_id
        if not target_id:
            raise Exception("未指定课程ID")
        # 若接口是 /api/clues/course/{id} 则用下面的URL拼接方式
        delete_url = f"{COURSE_DELETE}{target_id}"
        # 若接口是传参方式则用：params={"id": target_id}

        res = requests.delete(
            url=f"{BASE_URL}{delete_url}",
            headers=self.headers,
            timeout=TIMEOUT
        )
        return res

    # 获取当前课程ID
    def get_course_id(self):
        return self.course_id