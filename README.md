# IoT-Sentinel

IoT-Sentinel 是一个基于智能体的物联网安全监控与修复系统，用于检测和修复边缘设备中的安全漏洞。

## 项目结构

```
IoT-Sentinel/
├── agents/                    # 智能体核心逻辑
│   ├── __init__.py
│   ├── perception_agent.py    # 感知 Agent: 读取设备日志与传感器数据
│   ├── reasoning_agent.py     # 推理 Agent: 分析 C/C++ 驱动代码及底层调度
│   └── action_agent.py        # 修复 Agent: 生成修复脚本或 C/C++ 补丁
├── mock_environment/          # 模拟边缘设备环境
│   ├── dummy_sensor_data.json # 模拟异常传感器数据
│   └── dummy_firmware.c       # 模拟含有漏洞的 C/C++ 驱动代码
├── main.py                    # 核心编排器 (Orchestrator)
├── requirements.txt           # Python 依赖
└── README.md                  # 项目说明文档
```

## 功能特性

### 感知 Agent (Perception Agent)
- 读取设备日志
- 收集传感器数据
- 实时监控设备状态

### 推理 Agent (Reasoning Agent)
- 分析安全日志中的漏洞模式
- 检测传感器数据异常
- 链推理分析多维度数据

### 修复 Agent (Action Agent)
- 自动生成 C/C++ 修复补丁
- 应用补丁到目标文件
- 执行修复脚本

## 安装与运行

### 安装依赖

```bash
pip install -r requirements.txt
```

### 运行系统

```bash
python main.py
```

### 启动持续监控

```bash
python main.py --monitor
```

## 使用示例

```python
from agents.perception_agent import PerceptionAgent
from agents.reasoning_agent import ReasoningAgent
from agents.action_agent import ActionAgent

# 初始化智能体
perception = PerceptionAgent()
reasoning = ReasoningAgent()
action = ActionAgent()

# 收集传感器数据
sensor_data = perception.fetch_sensor_readings()

# 分析数据
analysis = reasoning.chain_reasoning(sensor_data, [])

# 生成修复补丁
if analysis['summary']['status'] != 'healthy':
    for vuln in analysis['vulnerabilities']:
        patch = action.generate_patch(vuln['message'])
        action.apply_patch(patch, 'target_file.c')
```

## 支持的漏洞检测类型

- Buffer Overflow
- SQL Injection
- Cross-Site Scripting (XSS)
- Hardcoded Secrets
- Unauthorized Access
- Insecure Encryption
- Memory Leaks
- Index Out of Bounds

## 许可证

MIT License