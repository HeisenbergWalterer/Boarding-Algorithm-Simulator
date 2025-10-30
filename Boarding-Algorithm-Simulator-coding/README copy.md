# Boarding-Algorithm-Simulator
同济大学2025年春 软件工程本科毕业设计
航空登机排队算法的设计与实现

## 使用说明
本项目使用 **python3.9** 

下载项目后建议先创建虚拟环境  

然后执行下面代码安装依赖

```
pip install -r requirements.txt
```

如果 pip 需要升级，可以先执行

```
python.exe -m pip install --upgrade pip
```

### 1. 生成乘客数据
运行乘客数据生成模块，并可视化分布：

```
python src/passengers/passenger_generator.py
```

默认生成 30 排、6 座布局飞机，比例为 85% 标准乘客、10% 优先乘客、5% 家庭乘客。

数据将保存在 passengers.csv，座位图保存在 seat_map.png。

### 2. 运行策略对比仿真
执行main函数开始模拟并记录数据：

```
python main.py
```
**main的可配置参数：**

登机策略（自动从 BoardingStrategyFactory 注册）

策略运行轮数（默认 100 轮）

**输出包括：**

登机效率对比结果和乘客满意度指标

自动绘制登机耗时分布图 boarding_time_distribution.png。
