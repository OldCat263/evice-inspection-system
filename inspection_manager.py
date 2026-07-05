import device_model as dm
from operation_logger import log_operation
import copy as cp

class InspectionManager:
    def __init__(self):
        self.devices = []
        self.records = []
        self.device_types = set()
    @log_operation
    def add_device(self, device):
        """添加设备"""
        self.devices.append(device)
        self.device_types.add(device.device_type)
    @log_operation
    def remove_device(self, device_id):
        """根据设备ID移除设备"""
        self.devices = [d for d in self.devices if d.device_id != device_id]

    def get_devices(self, device_type=None):
        """获取设备列表，可按类型过滤"""
        if device_type:
            return [d for d in self.devices if d.device_type == device_type]
        return self.devices
    
    def filter_by_status(self,status):
        """按状态过滤设备"""
        return [d for d in self.devices if d.status == status]
    
    @log_operation
    def perform_inspection(self,record_device_id,status,inspector,inspection_date,fault_desc):
        """执行巡检操作，更新设备状态并记录"""
        for d in self.devices:
            if d.device_id == record_device_id:
                d.status = status
                record = dm.InspectionRecord(record_device_id=record_device_id,
                                             inspector=inspector, 
                                             inspection_date=inspection_date, 
                                             status=status,
                                             is_resolved=('正常' == status),
                                             fault_desc=fault_desc)
                self.records.append(record)
                return record
    
    def get_statistics(self):
        """获取设备统计信息"""
        all_devices = self.get_devices()
        status = {
            '设备总数':len(all_devices),
            '正常':len([d for d in all_devices if d.status == '正常']),
            '异常':len([d for d in all_devices if d.status == '异常']),
            '已报废':len([d for d in all_devices if d.status == '已报废'])
        }
        for device_type in self.device_types:
            status[device_type] = len([d for d in all_devices if d.device_type == device_type])
        return status
        
    def export_devices(self):
        """导出设备信息到文件"""
        return cp.deepcopy(self.devices)


if __name__ == "__main__":
    manager = InspectionManager()
    device2 = dm.Device(device_id="D002", 
                        device_name="摄像头B", 
                        location="车间2", 
                        device_type="摄像头",
                        purchase_date="2023-02-01", 
                        inspection_cycle=60, 
                        status="异常", 
                        purchase_price=2000)
    manager.add_device(device2)

    print("所有设备：")
    for d in manager.get_devices():
        print(d)
        print('-' * 50)

    print("异常设备：")
    for d in manager.filter_by_status('异常'):
        print(d)
        print('-' * 50)