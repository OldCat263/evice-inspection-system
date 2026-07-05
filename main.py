import alert_counter as ac
from config import print_config 
import device_generator as dg
import device_iterator as di
import device_model as dm
import inspection_manager as im
import operation_logger as ol
import utils as us
import random


if __name__ == "__main__":
    print_config()  
    manager = im.InspectionManager()
    for device in dg.generate_devices(5):
        manager.add_device(device)
        print(device)
        print('-' * 50)
    
    us.print_section("所有设备：")
    for d in di.DeviceIterator(manager.get_devices()):
        print(d)
        print('-' * 50)

    us.print_section("传感器设备：")
    for d in di.DeviceIterator(manager.get_devices(), device_filter_type="传感器"):
        print(d)
        print('-' * 50)

    us.print_section("异常设备：")
    for m in manager.filter_by_status('异常'):
        print(m)
        print('-' * 50)
    
    us.print_section("执行巡检操作：")
    for i in manager.get_devices()[:3]:
        status = random.choice(['正常', '异常', '已报废'])
        manager.perform_inspection(record_device_id=i.device_id, inspector='张三', inspection_date='2024-01-01',status=status, fault_desc='无')

    us.print_section("巡检记录：")
    for record in manager.records:
        print(record)
        print('-' * 50)

    us.print_section("设备统计信息：")
    manager_stats = manager.get_statistics()
    for key, value in manager_stats.items():
        print(f"{key}: {value}")

    us.plot_status_pie(manager_stats)
    us.plot_type_bar(manager_stats)