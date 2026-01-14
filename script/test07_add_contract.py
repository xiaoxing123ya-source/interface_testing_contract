import os


class TestContractAdd:
    def test_add_contract_success(self, contract_api, contract_data):
        """测试新增合同成功（关联上传文件）"""
        # 第一步：上传文件
        upload_data = contract_data["upload_success"]
        base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        file_path = os.path.join(base_dir, upload_data["file_path"])
        contract_api.upload_file(file_path)

        # 第二步：新增合同（关联上传的文件名称）
        add_data = contract_data["add_success"]
        add_data["fileName"] = contract_api.upload_file_name  # 绑定文件
        res = contract_api.add_contract(add_data)
        res_json = res.json()

        # 打印响应信息
        print(f"\n【新增合同成功】响应信息：")
        print(f"HTTP状态码：{res.status_code}")
        print(f"业务code：{res_json['code']}")
        print(f"响应消息：{res_json['msg']}")
        print(f"合同ID：{contract_api.get_contract_id()}")

        # 核心断言
        assert res.status_code == 200
        assert res_json["code"] == add_data["expect_code"]
        assert add_data["expect_msg"] in res_json["msg"]
        assert contract_api.get_contract_id() is not None

    def test_add_contract_fail_missing_phone(self, contract_api, contract_data):
        """测试新增合同失败（缺少必填参数phone）"""
        fail_data = contract_data["add_fail_missing_phone"]
        res = contract_api.add_contract(fail_data)
        res_json = res.json()

        # 打印响应信息
        print(f"\n【新增合同失败-缺少phone】响应信息：")
        print(f"HTTP状态码：{res.status_code}")
        print(f"业务code：{res_json['code']}")
        print(f"响应消息：{res_json['msg']}")

        # 核心断言
        assert res.status_code == 200
        assert res_json["code"] == fail_data["expect_code"]
        assert fail_data["expect_msg"] in res_json["msg"]