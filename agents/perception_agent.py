import json
 
class PerceptionAgent:
    def __init__(self):
        self.name = "Perception-Agent"
 
    def monitor_environment(self, data_path, code_path):
        print(f"[{self.name}] 正在扫描边缘设备日志与驱动代码...")
        # 模拟读取异常数据和底层代码
        with open(data_path, 'r') as f:
            sensor_data = json.load(f)
        
        with open(code_path, 'r') as f:
            firmware_code = f.read()
 
        anomalies = []
        if sensor_data.get("latency_ms", 0) > 100:
            anomalies.append("检测到高延迟，可能存在系统调度阻塞或代码死锁。")
        
        if "buffer" in firmware_code and "strcpy" in firmware_code:
            anomalies.append("发现潜在的 C/C++ 缓冲区溢出风险 (strcpy使用不当)。")
 
        return anomalies, firmware_code