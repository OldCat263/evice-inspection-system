import matplotlib.pyplot as plt


def print_section(title):
    print("\n" + "=" * 40)
    print(title)
    print("=" * 40 + "\n")

def plot_status_pie(stats):
    plt.rcParams['font.sans-serif'] = ['simhei']
    status_stats = {k: v for k, v in stats.items() if k in ['正常', '异常', '已报废']}
    plt.pie(status_stats.values(), labels=status_stats.keys(), autopct='%1.1f%%')
    plt.title('设备状态分布')
    plt.show()


def plot_type_bar(stats):
    plt.rcParams['font.sans-serif'] = ['simhei']
    type_stats = {k: v for k, v in stats.items() if k not in ['设备总数', '正常', '异常', '已报废']}
    plt.figure()
    plt.bar(type_stats.keys(), type_stats.values())
    plt.title('设备类型数量')
    plt.xlabel('类型')
    plt.ylabel('数\n量\n',rotation='horizontal')
    plt.show()