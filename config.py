import utils 

# 公司/工厂的固定信息：公司名称、工厂地址、联系电话、巡检时间范围
COMPANY_INFO = (
    "公司名称:YUS科技有限公司",
    "工厂地址:湖南省长沙市开福区",
    "联系电话:0731-000000",
    "巡检时间范围:08:00 - 18:00"
)


def print_config():
    """格式化打印公司/工厂信息"""
    utils.print_section("公司/工厂信息：")
    for info in COMPANY_INFO:
        print(info)
    utils.print_section("")


if __name__ == '__main__':
    print_config()