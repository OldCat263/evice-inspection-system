from device_generator import generate_devices   

class DeviceIterator:
    def __init__(self, devices,device_filter_type=None):
        self.devices = devices
        self.device_filter_type = device_filter_type
        self.index = 0

    def __iter__(self):
        return self
    
    def __next__(self):
        while self.index < len(self.devices):
            self.device = self.devices[self.index]
            self.index += 1
            if self.device_filter_type is None or self.device.device_type == self.device_filter_type:
                return self.device
            else:
                continue

        raise StopIteration

if __name__ == "__main__":
    # 生成设备列表
    device = list(generate_devices(3))
    
    print("所有设备：")
    for device in DeviceIterator(device, device_filter_type="传感器"):
        print(device)
    
