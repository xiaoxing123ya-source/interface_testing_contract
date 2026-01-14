import os
class TestContractUpload:
    def test_upload_file_success(self, contract_api, contract_data):
        """测试上传PDF文件成功"""
        data = contract_data["upload_success"]
        # 拼接文件绝对路径
        base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        file_path = os.path.join(base_dir, data["file_path"])

        # 执行上传
        res = contract_api.upload_file(file_path)
        res_json = res.json()

        # 打印响应信息
        print(f"\n【合同文件上传成功】响应信息：")
        print(f"HTTP状态码：{res.status_code}")
        print(f"业务code：{res_json['code']}")
        print(f"响应消息：{res_json['msg']}")
        print(f"上传文件名称：{res_json.get('fileName')}")

        # 核心断言
        assert res.status_code == 200
        assert res_json["code"] == data["expect_code"]
        assert data["expect_msg"] in res_json["msg"]
        assert contract_api.upload_file_name is not None

    def test_upload_file_fail_not_pdf(self, contract_api, contract_data):
        """测试上传非PDF文件失败"""
        data = contract_data["upload_fail_not_pdf"]
        base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        file_path = os.path.join(base_dir, data["file_path"])

        # 执行上传（预期抛出异常）
        try:
            res = contract_api.upload_file(file_path)
            res_json = res.json()

            print(f"\n【上传非PDF文件失败】响应信息：")
            print(f"HTTP状态码：{res.status_code}")
            print(f"业务code：{res_json['code']}")
            print(f"响应消息：{res_json['msg']}")

            assert res.status_code == 200
            assert res_json["code"] == data["expect_code"]
            assert data["expect_msg"] in res_json["msg"]
        except Exception as e:
            # 若接口直接抛出异常，断言异常信息
            assert "仅支持PDF格式" in str(e)