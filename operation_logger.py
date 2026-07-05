import datetime as dt
def log_operation(func):
    def wrapper(*args, **kwargs):
        # 1. 打印日志
        print(f"[{dt.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] 执行操作：{func.__name__}")
        # 2. 执行原函数
        result = func(*args, **kwargs)
        # 3. 返回原函数的结果
        return result
    return wrapper
