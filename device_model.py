class Device:
    """设备基类，包含所有设备的公共属性"""

    def __init__(self, device_id, device_name, location, device_type, 
                 purchase_date, inspection_cycle, status, purchase_price):
        """初始化设备基类"""
        self.device_id = device_id
        self.device_name = device_name
        self.location = location
        self.device_type = device_type
        self.purchase_date = purchase_date
        self.inspection_cycle = inspection_cycle
        self.status = status
        self.__purchase_price = purchase_price

    def get_info(self):
        """返回设备信息的字典格式"""
        return {
            "设备编号": self.device_id,
            "设备名称": self.device_name,
            "安装位置": self.location,
            "设备类型": self.device_type,
            "购买日期": self.purchase_date,
            "巡检周期(天)": self.inspection_cycle,
            "状态": self.status
        }

    def __str__(self):
        """设备的友好展示"""
        info = self.get_info()
        return (f"设备编号：{info['设备编号']} 设备名称：{info['设备名称']} "
                f"安装位置：{info['安装位置']} 设备类型：{info['设备类型']} "
                f"购买日期：{info['购买日期']} 巡检周期(天)：{info['巡检周期(天)']} "
                f"状态：{info['状态']}")


class Sensor(Device):
    """传感器子类，继承自Device"""

    def __init__(self, device_id, device_name, location, device_type,
                 purchase_date, inspection_cycle, status, purchase_price,
                 measure_param, precision_level, measure_range):
        super().__init__(device_id, device_name, location, device_type,
                         purchase_date, inspection_cycle, status, purchase_price)
        self.measure_param = measure_param
        self.precision_level = precision_level
        self.measure_range = measure_range

    def __str__(self):
        base_str = super().__str__()
        return (f"{base_str} 测量参数：{self.measure_param} "
                f"精度等级：{self.precision_level} "
                f"量程范围：{self.measure_range}")


class Camera(Device):
    """摄像头子类，继承自Device"""

    def __init__(self, device_id, device_name, location, device_type,
                 purchase_date, inspection_cycle, status, purchase_price,
                 resolution, storage_capacity, night_vision):
        super().__init__(device_id, device_name, location, device_type,
                         purchase_date, inspection_cycle, status, purchase_price)
        self.resolution = resolution
        self.storage_capacity = storage_capacity
        self.night_vision = night_vision

    def __str__(self):
        base_str = super().__str__()
        return (f"{base_str} 分辨率：{self.resolution} "
                f"存储容量：{self.storage_capacity} 支持夜视：{self.night_vision}")


class InspectionRecord:
    """巡检记录类"""

    def __init__(self, record_device_id, inspector, inspection_date,
                 status, is_resolved, fault_desc=None):
        self.record_device_id = record_device_id
        self.inspector = inspector
        self.inspection_date = inspection_date
        self.status = status
        self.fault_desc = fault_desc
        if is_resolved:
            self.is_resolved = '已处理'
        else:
            self.is_resolved = '未处理'

    def __str__(self):
        return (f"设备编号：{self.record_device_id} 巡检人：{self.inspector} "
                f"巡检日期：{self.inspection_date} 巡检结果：{self.status} "
                f"故障描述：{self.fault_desc} 是否已处理：{self.is_resolved}")


if __name__ == '__main__':
    # 测试代码
    device = Device("DEV001", "温度传感器", "A车间-01", "传感器",
                    "2024-01-15", 7, "正常", 1500)
    sensor = Sensor("DEV002", "压力传感器", "B车间-02", "传感器",
                    "2024-02-20", 7, "正常", 2000,
                    "压力", "A级", "0-100MPa")
    camera = Camera("DEV003", "监控摄像头", "C车间-入口", "摄像头",
                    "2024-03-10", 15, "正常", 5000,
                    "1080P", "256GB", True)
    record = InspectionRecord("DEV001", "张三", "2024-06-15", "异常", False, "温度偏高")

    print(device)
    print(sensor)
    print(camera)
    print(record)