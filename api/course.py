import requests
from utils.config import (
    BASE_URL, COURSE_BASE, COURSE_INQUIRE,
    COURSE_MODIFY, COURSE_DELETE, TIMEOUT
)


class CourseApi:
    """课程接口封装（自动提取/使用课程ID）"""

    def __init__(self, session=None):
        self.session = session if session else requests.Session()
        self.course_id = None  # 存储最近新增的课程ID

    def add_course(self, course_data):
        """新增课程，自动提取ID"""
        url = f"{BASE_URL}{COURSE_BASE}"
        headers = {"Content-Type": "application/json"}
        try:
            res = self.session.post(url, json=course_data, headers=headers, timeout=TIMEOUT)
            res_json = res.json()
            if res.status_code == 200 and res_json.get("code") == 200:
                # 兼容两种返回格式：data.id / id
                self.course_id = res_json.get("data", {}).get("id") or res_json.get("id")
                if not self.course_id:
                    raise Exception("新增课程返回数据中未找到ID")
                print(f"新增课程成功，ID：{self.course_id}")
                return res
            else:
                raise Exception(f"新增课程失败：{res_json.get('msg', '未知错误')}")
        except Exception as e:
            raise Exception(f"新增课程请求失败：{e}")

    def get_course_list(self, params=None):
        """查询课程列表"""
        url = f"{BASE_URL}{COURSE_INQUIRE}"
        try:
            res = self.session.get(url, params=params, timeout=TIMEOUT)
            return res
        except Exception as e:
            raise Exception(f"查询课程列表失败：{e}")

    def modify_course(self, modify_data, course_id=None):
        """修改课程（默认使用最近新增的ID）"""
        target_id = course_id or self.course_id
        if not target_id:
            raise Exception("未指定课程ID，且无最近新增的课程ID")

        url = f"{BASE_URL}{COURSE_MODIFY}/{target_id}"  # 拼接路径参数ID
        headers = {"Content-Type": "application/json"}
        try:
            res = self.session.put(url, json=modify_data, headers=headers, timeout=TIMEOUT)
            res_json = res.json()
            if res.status_code == 200 and res_json.get("code") == 200:
                print(f"修改课程ID {target_id} 成功")
                return res
            else:
                raise Exception(f"修改课程失败：{res_json.get('msg')}")
        except Exception as e:
            raise Exception(f"修改课程请求失败：{e}")

    def delete_course(self, course_id=None):
        """删除课程（默认使用最近新增的ID）"""
        target_id = course_id or self.course_id
        if not target_id:
            raise Exception("未指定课程ID，且无最近新增的课程ID")

        url = f"{BASE_URL}{COURSE_DELETE}/{target_id}"  # 拼接路径参数ID
        try:
            res = self.session.delete(url, timeout=TIMEOUT)
            res_json = res.json()
            if res.status_code == 200 and res_json.get("code") == 200:
                print(f"删除课程ID {target_id} 成功")
                self.course_id = None  # 清空已删除的ID
                return res
            else:
                raise Exception(f"删除课程失败：{res_json.get('msg')}")
        except Exception as e:
            raise Exception(f"删除课程请求失败：{e}")

    def get_course_id(self):
        """获取最近新增的课程ID"""
        return self.course_id