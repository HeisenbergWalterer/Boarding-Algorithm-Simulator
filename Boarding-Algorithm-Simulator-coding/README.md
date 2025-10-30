# Boarding-Algorithm-Simulator
同济大学2025年春 软件工程本科毕业设计
航空登机排队算法的设计与实现

## 使用说明
本项目使用 **python3.9+** （兼容Python 3.9及以上版本）

### 环境准备 (macOS)

#### 方法一：使用系统默认Python
```bash
# 检查Python版本
python3 --version

# 创建虚拟环境
python3 -m venv venv

# 激活虚拟环境
source venv/bin/activate

# 升级pip
python -m pip install --upgrade pip

# 安装依赖
pip install -r requirements.txt
```

#### 方法二：使用Homebrew安装Python 3.9（推荐）
```bash
# 安装Homebrew（如果未安装）
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"

# 安装Python 3.9
brew install python@3.9

# 创建虚拟环境
python3.9 -m venv venv

# 激活虚拟环境
source venv/bin/activate

# 升级pip
python -m pip install --upgrade pip

# 安装依赖
pip install -r requirements.txt
```

#### 方法三：使用pyenv管理Python版本
```bash
# 安装pyenv
brew install pyenv

# 安装Python 3.9
pyenv install 3.9.19

# 设置项目使用Python 3.9
pyenv local 3.9.19

# 创建虚拟环境
python -m venv venv

# 激活虚拟环境
source venv/bin/activate

# 升级pip
python -m pip install --upgrade pip

# 安装依赖
pip install -r requirements.txt
```

**注意：每次运行项目前都需要激活虚拟环境：**
```bash
source venv/bin/activate
```

### 运行项目

确保虚拟环境已激活后，按以下步骤运行：

### 1. 生成乘客数据
运行乘客数据生成模块，并可视化分布：

```bash
python src/passengers/passenger_generator.py
```

默认生成 30 排、6 座布局飞机，比例为 85% 标准乘客、10% 优先乘客、5% 家庭乘客。

数据将保存在 `passengers.csv`，座位图保存在 `seat_map.png`。

### 2. 运行策略对比仿真
执行main函数开始模拟并记录数据：

```bash
python main.py
```

**main的可配置参数：**

- 登机策略（自动从 BoardingStrategyFactory 注册）
- 策略运行轮数（默认 100 轮）

**输出包括：**

- 登机效率对比结果和乘客满意度指标
- 自动绘制登机耗时分布图 `boarding_time_distribution.png`

### 故障排除

**如果遇到模块导入错误：**
```bash
# 设置PYTHONPATH环境变量
export PYTHONPATH="${PYTHONPATH}:/Users/lalala/Files/sitp/Boarding-Algorithm-Simulator/Boarding-Algorithm-Simulator"

# 或者在项目根目录下运行
cd /Users/lalala/Files/sitp/Boarding-Algorithm-Simulator/Boarding-Algorithm-Simulator
python -m src.passengers.passenger_generator
python main.py
```

**如果遇到matplotlib中文显示问题：**
```bash
# 安装中文字体支持
pip install matplotlib
# 在代码中已包含中文字体设置
```

**如果遇到权限问题：**
```bash
# 确保文件有执行权限
chmod +x src/passengers/passenger_generator.py
chmod +x main.py
```

### 项目结构说明

```
Boarding-Algorithm-Simulator/
├── main.py                    # 主程序入口
├── requirements.txt           # 项目依赖
├── README.md                 # 项目说明
├── src/
│   ├── algorithms/           # 登机策略算法
│   │   ├── boarding_strategy.py
│   │   ├── boarding_strategy_factory.py
│   │   ├── back_to_front_strategy.py
│   │   ├── front_to_back_strategy.py
│   │   ├── random_strategy.py
│   │   ├── window_middle_aisle_strategy.py
│   │   ├── zoned_two_stage_strategy.py
│   │   └── improved_zoned_two_stage_strategy.py
│   └── passengers/           # 乘客相关模块
│       ├── passenger.py
│       ├── passenger_factory.py
│       ├── passenger_generator.py
│       ├── passenger_loader.py
│       └── passenger_behavior_scorer.py
├── passengers.csv            # 生成的乘客数据
├── seat_map.png             # 座位分布图
└── boarding_time_distribution.png  # 登机时间分布图
```
