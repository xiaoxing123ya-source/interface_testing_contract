import requests
import os
from utils.config import (
    BASE_URL, CONTRACT_UPLOAD, CONTRACT_INCREASE,
    CONTRACT_INQUIRE, CONTRACT_DELETE, TIMEOUT
)


class ContractApi:
    """合同接口封装"""

    def __init__(self, session=None):
        self.session = session if session else requests.Session()
        self.contract_id = None  # 存储最近新增的合同ID
        self.file_id = None  # 存储上传文件的ID

    def upload_contract(self, file_path):
        """上传合同文件"""
        if not os.path.exists(file_path):
            raise Exception(f"文件不存在：{file_path}")

        url = f"{BASE_URL}{CONTRACT_UPLOAD}"
        try:
            with open(file_path, "rb") as f:
                files = {"file": f}
                res = self.session.post(url, files=files, timeout=TIMEOUT)
                res_json = res.json()
                if res.status_code == 200 and res_json.get("code") == 200:
                    self.file_id = res_json.get("data", {}).get("fileId") or res_json.get("fileId")
                    if not self.file_id:
                        raise Exception("上传文件未返回fileId")
                    print(f"文件上传成功，fileId：{self.file_id}")
                    return res
                else:
                    raise Exception(f"文件上传失败：{res_json.get('msg')}")
        except Exception as e:
            raise Exception(f"上传文件请求失败：{e}")

    def add_contract(self, contract_data):
        """新增合同"""
        if not self.file_id:
            raise Exception("请先上传合同文件获取fileId")

        url = f"{BASE_URL}{CONTRACT_INCREASE}"
        headers = {"Content-Type": "application/json"}
        # 自动填充fileId到合同数据
        contract_data["fileId"] = self.file_id
        try:
            res = self.session.post(url, json=contract_data, headers=headers, timeout=TIMEOUT)
            res_json = res.json()
            if res.status_code == 200 and res_json.get("code") == 200:
                self.contract_id = res_json.get("data", {}).get("id") or res_json.get("id")
                if not self.contract_id:
                    raise Exception("新增合同未返回ID")
                print(f"新增合同成功，ID：{self.contract_id}")
                return res
            else:
                raise Exception(f"新增合同失败：{res_json.get('msg')}")
        except Exception as e:
            raise Exception(f"新增合同请求失败：{e}")

    def get_contract_list(self, params=None):
        """查询合同列表"""
        url = f"{BASE_URL}{CONTRACT_INQUIRE}"
        try:
            res = self.session.get(url, params=params, timeout=TIMEOUT)
            return res
        except Exception as e:
            raise Exception(f"查询合同列表失败：{e}")

    def delete_contract(self, contract_id=None):
        """删除合同"""
        target_id = contract_id or self.contract_id
        if not target_id:
            raise Exception("未指定合同ID，且无最近新增的合同ID")

        url = f"{BASE_URL}{CONTRACT_DELETE}"
        headers = {"Content-Type": "application/json"}
        data = {"id": target_id}
        try:
            res = self.session.post(url, json=data, headers=headers, timeout=TIMEOUT)
            res_json = res.json()
            if res.status_code == 200 and res_json.get("code") == 200:
                print(f"删除合同ID {target_id} 成功")
                self.contract_id = None  # 清空ID
                return res
            else:
                raise Exception(f"删除合同失败：{res_json.get('msg')}")
        except Exception as e:
            raise Exception(f"删除合同请求失败：{e}")