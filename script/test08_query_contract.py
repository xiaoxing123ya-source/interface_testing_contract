import os


class TestContractQuery:
    def test_query_contract_exist(self, contract_api, contract_data):
        """测试查询存在的合同（按合同编号）"""
        # 前置：上传文件+新增合同
        upload_data = contract_data["upload_success"]
        base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        file_path = os.path.join(base_dir, upload_data["file_path"])
        contract_api.upload_file(file_path)

        add_data = contract_data["add_success"]
        add_data["fileName"] = contract_api.upload_file_name
        contract_api.add_contract(add_data)

        # 执行查询
        query_data = contract_data["query_exist"]
        res = contract_api.get_contract_list(params=query_data["params"])
        res_json = res.json()

        # 打印响应信息
        print(f"\n【查询存在的合同】响应信息：")
        print(f"HTTP状态码：{res.status_code}")
        print(f"业务code：{res_json['code']}")
        print(f"响应消息：{res_json['msg']}")
        print(f"匹配合同总数：{res_json['total']}")

        # 核心断言
        assert res.status_code == 200
        assert res_json["code"] == query_data["expect_code"]
        assert query_data["expect_msg"] in res_json["msg"]
        assert res_json["total"] > query_data["expect_total_gt"]

    def test_query_contract_not_exist(self, contract_api, contract_data):
        """测试查询不存在的合同（按合同编号）"""
        query_data = contract_data["query_not_exist"]
        res = contract_api.get_contract_list(params=query_data["params"])
        res_json = res.json()

        # 打印响应信息
        print(f"\n【查询不存在的合同】响应信息：")
        print(f"HTTP状态码：{res.status_code}")
        print(f"业务code：{res_json['code']}")
        print(f"响应消息：{res_json['msg']}")
        print(f"匹配合同总数：{res_json['total']}")

        # 核心断言
        assert res.status_code == 200
        assert res_json["code"] == query_data["expect_code"]
        assert query_data["expect_msg"] in res_json["msg"]
        assert res_json["total"] == query_data["expect_total"]