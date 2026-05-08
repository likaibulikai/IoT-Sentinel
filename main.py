from agents.perception_agent import PerceptionAgent
from agents.reasoning_agent import ReasoningAgent
from agents.action_agent import ActionAgent
import os
import json

def create_mock_files():
    os.makedirs("mock_environment", exist_ok=True)
    with open("mock_environment/dummy_sensor_data.json", "w") as f:
        json.dump({"sensor_id": "STG-01", "latency_ms": 150, "status": "warning"}, f)
    with open("mock_environment/dummy_firmware.c", "w") as f:
        f.write('void update_buffer(char *dest, const char *src) {\n    strcpy(dest, src);\n}')

def main():
    print("=== 启动 IoT-Sentinel (物联网哨兵) 自动化运维系统 ===")
    create_mock_files()

    data_path = "mock_environment/dummy_sensor_data.json"
    code_path = "mock_environment/dummy_firmware.c"

    perception = PerceptionAgent()
    reasoning = ReasoningAgent()
    action = ActionAgent()

    anomalies, firmware_code = perception.monitor_environment(data_path, code_path)

    if anomalies:
        diagnosis = reasoning.diagnose(anomalies, firmware_code)

        fix_patch = action.generate_fix(diagnosis)

        print("\n=== 最终修复方案输出 ===")
        print(fix_patch)
        print("========================")
    else:
        print("监控未发现异常。")

if __name__ == "__main__":
    main()