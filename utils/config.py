# 基础配置
BASE_URL = "http://kdtx-test.itheima.net"
TIMEOUT = 10  # 请求超时时间（秒）

# 登录接口路径
LOGIN_URL = "/api/login"
VERIFICATION_URL = "/api/captchaImage"

# 课程接口路径
COURSE_BASE = "/api/clues/course"          # 新增课程
COURSE_INQUIRE = "/api/clues/course/list"  # 查询课程列表
COURSE_MODIFY = "/api/clues/course"        # 修改课程（需拼接课程ID）
COURSE_DELETE = "/api/clues/course/"        # 删除课程（需拼接课程ID）

# 合同接口路径
CONTRACT_UPLOAD = "/api/common/upload"     # 合同上传
CONTRACT_INCREASE = "/api/contract"        # 新增合同
CONTRACT_INQUIRE = "/api/contract/list"    # 查询合同
CONTRACT_DELETE = "/api/contract/remove"   # 删除合同