```markdown
# 智能设备巡检管理系统

## 项目简介

独立开发的一套命令行版智能设备巡检管理系统，用于工厂/物业场景下的设备管理、巡检任务派发、故障告警和数据统计分析。

## 技术栈

- Python
- 面向对象编程（继承、多态、封装）
- 生成器（Generator）
- 迭代器（Iterator）
- 闭包（Closure）
- 装饰器（Decorator）
- 深浅拷贝（Deep Copy）
- 数据分析与可视化（Pandas、Matplotlib）

## 项目结构

| 文件 | 说明 |
|:---|:---|
| `config.py` | 系统配置模块 |
| `device_model.py` | 设备模型（Device基类 + Sensor/Camera子类 + InspectionRecord） |
| `device_generator.py` | 设备生成器（批量生成模拟设备） |
| `device_iterator.py` | 设备迭代器（支持按类型筛选遍历） |
| `alert_counter.py` | 告警计数器（闭包实现） |
| `operation_logger.py` | 操作日志（装饰器实现） |
| `inspection_manager.py` | 巡检管理器（核心管理类） |
| `utils.py` | 工具函数（格式化输出 + 数据可视化） |
| `main.py` | 主程序入口 |

## 快速开始

### 环境要求

- Python 3.8+
- matplotlib
- numpy

### 运行

```bash
python main.py
```

## 功能演示

运行后系统会自动完成以下流程：

1. 展示公司/工厂信息
2. 随机生成设备数据
3. 遍历所有设备
4. 按类型/状态筛选设备
5. 执行巡检操作
6. 打印巡检记录
7. 展示统计信息
8. 自动弹出饼状图和柱状图

## 项目特色

- **面向对象设计**：Device基类 + Sensor/Camera子类，可扩展
- **生成器惰性加载**：批量设备数据按需生成，节省内存
- **闭包保护数据**：告警计数器外部无法篡改
- **装饰器日志**：核心操作自动记录时间与行为
- **深拷贝导出**：设备清单导出后不影响原始数据
- **数据可视化**：自动生成设备状态饼状图和类型柱状图

## 项目状态

核心功能已完成，持续迭代中。

## 作者

[YUS]
```
