import streamlit as st
import inspection_manager as im
import device_generator as dg
import matplotlib.pyplot as plt
plt.rcParams['font.sans-serif'] = ['simhei']  # 设置中文字体，防止中文乱码

device_type_options  = ["全部", "传感器", "摄像头"]
status_options = ["全部", "正常", "异常", "已报废"]

st.title("智能设备巡检管理系统")

if "manager" not in st.session_state:
    st.session_state["manager"] = im.InspectionManager()

manager = st.session_state["manager"]
if len(manager.get_devices()) == 0:
    for device in dg.generate_devices(10): 
        manager.add_device(device)
    st.success("已加载10台模拟设备")

with st.sidebar:
    selected_type = st.selectbox("设备类型",device_type_options)

    selected_status = st.selectbox("设备状态",status_options)

stats = manager.get_statistics()
col1,col2,col3,col4 = st.columns(4)
col1.metric("设备总数",stats.get("设备总数", 0))
col2.metric("异常",stats.get("异常", 0)) 
col3.metric("正常",stats.get("正常", 0))
col4.metric("已报废",stats.get("已报废", 0))

devices = manager.get_devices()
if selected_type != "全部":
    devices = [d for d in devices if d.device_type == selected_type]

if selected_status !="全部":
    devices = [d for d in devices if d.status == selected_status]

data = []

for d in devices:
    data.append({
        "设备编号": d.device_id,
        "设备名称": d.device_name,
        "安装位置": d.location,
        "设备类型": d.device_type,
        "状态": d.status,
        "巡检周期(天)": d.inspection_cycle
        })
st.dataframe(data) 

fig,ax = plt.subplots()
status_stats = {k: v for k, v in stats.items() if k in ['正常', '异常', '已报废']}
ax.pie(status_stats.values(), labels=status_stats.keys(),autopct='%1.1f%%')
ax.set_title('设备状态分布')
st.pyplot(fig)


fig2,ax2 = plt.subplots()
type_stats = {k: v for k, v in stats.items() if k not in ['设备总数', '正常', '异常', '已报废']}
ax2.bar(type_stats.keys(),type_stats.values() )
ax2.set_title('设备类型数量')
st.pyplot(fig2)