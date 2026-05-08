class ActionAgent:
    def __init__(self):
        self.name = "Action-Agent"

    def generate_fix(self, diagnosis_report):
        print(f"[{self.name}] 正在根据诊断报告生成修复方案...")

        patch = """
// 修复后的驱动代码片段
#include <string.h>
void safe_update_buffer(char *dest, const char *src, size_t dest_size) {
    // 替换不安全的 strcpy 为 strncpy 以防止溢出
    strncpy(dest, src, dest_size - 1);
    dest[dest_size - 1] = '\0';
}
// 系统调度优化建议: 调整进程 nice 值或使用 cgroups 限制资源
"""
        return patch