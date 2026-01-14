import requests
import os
import time
from utils.config import *


class ContractApi:
    def __init__(self, token):
        self.token = token
        self.contract_id = None  # 存储当前合同ID
        self.upload_file_name = None  # 存储上传文件名称
        self.headers = {"Authorization": f"Bearer {token}"}  # 携带token

    # 1. 上传合同文件（仅支持PDF）
    def upload_file(self, file_path):
        # 校验文件
        if not os.path.exists(file_path):
            raise Exception(f"文件不存在：{file_path}")
        if not file_path.endswith(".pdf"):
            raise Exception("仅支持PDF格式文件")

        # 构造文件数据
        files = {
            "file": (os.path.basename(file_path), open(file_path, "rb"), "application/pdf")
        }

        # 发送请求
        res = requests.post(
            f"{BASE_URL}{CONTRACT_UPLOAD}",
            files=files,
            headers=self.headers,
            timeout=TIMEOUT
        )

        # 提取上传文件名称
        if res.status_code == 200 and res.json().get("code") == 200:
            self.upload_file_name = res.json().get("fileName")

        # 关闭文件流
        files["file"][1].close()
        return res

    # 2. 新增合同（需关联上传的文件）
    def add_contract(self, contract_data):
        self.headers["Content-Type"] = "application/json"
        res = requests.post(
            f"{BASE_URL}{CONTRACT_INCREASE}",
            json=contract_data,
            headers=self.headers,
            timeout=TIMEOUT
        )

        # 新增成功后，通过合同编号查询合同ID
        if res.status_code == 200 and res.json().get("code") == 200:
            self.contract_id = self._get_contract_id_by_no(contract_data["contractNo"])
        return res

    # 内部方法：通过合同编号查询合同ID
    def _get_contract_id_by_no(self, contract_no, max_retry=3):
        for _ in range(max_retry):
            res = self.get_contract_list(params={"contractNo": contract_no})
            if res.status_code == 200:
                rows = res.json().get("rows", [])
                if rows:
                    return rows[0]["id"]  # 返回第一个匹配的合同ID
            time.sleep(1)  # 延迟重试，避免数据同步延迟
        return None

    # 3. 查询合同列表
    def get_contract_list(self, params=None):
        return requests.get(
            f"{BASE_URL}{CONTRACT_INQUIRE}",
            params=params,
            headers=self.headers,
            timeout=TIMEOUT
        )

    # 4. 删除合同
    def delete_contract(self, contract_id=None):
        self.headers["Content-Type"] = "application/json"
        target_id = contract_id or self.contract_id
        if not target_id:
            raise Exception("未指定合同ID")

        res = requests.post(
            f"{BASE_URL}{CONTRACT_DELETE }",
            json={"id": target_id},
            headers=self.headers,
            timeout=TIMEOUT
        )
        return res

    # 获取当前合同ID
    def get_contract_id(self):
        return self.contract_id