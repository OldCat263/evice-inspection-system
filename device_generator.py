import random
from device_model import Device, Sensor, Camera

#设备名称列表
DEVICE_NAMES = ['温度传感器', '压力传感器', '流量计', '监控摄像头', '红外摄像头', '湿度传感器']
#安装位置列表
LOCATIONS = ['A车间-01', 'B车间-02', 'C车间-入口', 'D仓库-01', '办公楼-大厅', '配电房-01']
#巡检周期
INSPECTION_CYCLES = [7, 15, 30]
#Camera
#分辨率
RESOLUTIONS = ['720P', '1080P', '4K']
#存储内容
STORAGE_CAPACITIES = ['128GB', '256GB', '512GB']
#支持夜视
NIGHT_VISION = [True, False]

#Sensor
#测量参数
SENSOR_PARAMS = ['温度', '压力', '湿度', '流量', '液位']
#精度等级
PRECISION_LEVELS = ['A级', 'B级', 'C级']
#量程范围
MEASURE_RANGES = ['0-50', '0-100', '0-200', '0-500']



def _generate_common_attrs(device_index):
    """生成所有设备的公共属性，返回一个字典"""
    # 随机状态
    rand = random.random()
    if rand < 0.8:
        status = '正常'
    elif rand < 0.95:
        status = '异常'
    else:
        status = '已报废'

    return {
        'device_id': f"DEV{device_index:03d}",
        'device_name': random.choice(DEVICE_NAMES),
        'location': random.choice(LOCATIONS),
        'purchase_date': f"{random.randint(2022, 2026)}-{random.randint(1, 12):02d}-{random.randint(1, 28):02d}",
        'inspection_cycle': random.choice(INSPECTION_CYCLES),
        'status': status,
        'purchase_price': random.randint(1000, 10000)
    }


def generate_devices(count):
    for i in range(count):
        attrs = _generate_common_attrs(i + 1)
        #在这里生成一个随机设备
        if random.random() <0.5:
            yield Sensor(device_id=attrs['device_id'], 
                         device_name=attrs['device_name'], 
                         location=attrs['location'], 
                         device_type='传感器',
                        purchase_date=attrs['purchase_date'],
                        inspection_cycle=attrs['inspection_cycle'], 
                        status=attrs['status'], 
                        purchase_price=attrs['purchase_price'],
                        measure_param=random.choice(SENSOR_PARAMS), 
                        precision_level=random.choice(PRECISION_LEVELS), 
                        measure_range=random.choice(MEASURE_RANGES))
        else:
            yield Camera(device_id=attrs['device_id'], device_name=attrs['device_name'], location=attrs['location'], device_type='摄像头',
                                purchase_date=attrs['purchase_date'], inspection_cycle=attrs['inspection_cycle'], status=attrs['status'], purchase_price=attrs['purchase_price'],
                                resolution=random.choice(RESOLUTIONS), storage_capacity=random.choice(STORAGE_CAPACITIES), night_vision=random.choice(NIGHT_VISION))


if __name__ == '__main__':
    # 测试：生成5个设备并打印
    for device in generate_devices(5):
        print(device)
        print('-' * 50)