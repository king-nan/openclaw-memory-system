# 记忆系统 2.0 - 快速上手指南

_5 分钟了解如何使用新的分级记忆系统_

## 🎯 核心概念

OpenClaw 现在采用 **OpenViking 风格的分级记忆架构**：

```
L2 (长期) ←→ L1 (短期) ←→ L0 (即时)
  ↓           ↓           ↓
MEMORY.md   daily notes  当前会话
 curated     原始日志     对话上下文
```

## 📦 工具位置

```
workspace/
├── tools/memory_manager.py    # 记忆管理器
├── docs/MEMORY_ARCHITECTURE.md # 完整架构文档
└── docs/MEMORY_QUICKSTART.md  # 本文档
```

## 🚀 常用命令

### 1. 查看记忆系统状态

```bash
cd C:\Users\Administrator\.openclaw\workspace
python tools/memory_manager.py status
```

输出示例：
```json
{
  "L2_longterm": {"size_kb": 3.26},
  "L1_shortterm": {"daily_notes_count": 14, "recent_7_days": 6},
  "archive": {"archived_notes_count": 0}
}
```

### 2. 搜索记忆

```bash
# 搜索所有层级
python tools/memory_manager.py search "股票"

# 只搜索长期记忆
python tools/memory_manager.py search "邮箱" --level L2

# 只搜索日常记忆
python tools/memory_manager.py search "模型配置" --level L1
```

### 3. 加载会话上下文

```bash
# 只加载长期记忆（默认）
python tools/memory_manager.py load-context --level L2

# 加载长期 + 最近 7 天日常记忆
python tools/memory_manager.py load-context --level L1+L2 --days 7

# 只加载日常记忆
python tools/memory_manager.py load-context --level L1 --days 3
```

### 4. 压缩日常记忆

```bash
# 压缩指定日期的笔记
python tools/memory_manager.py compress --date 2026-03-05
```

### 5. 归档旧记忆

```bash
# 归档 30 天前的记忆
python tools/memory_manager.py archive --older-than 30

# 归档 60 天前的记忆
python tools/memory_manager.py archive --older-than 60
```

## 📝 Python API 调用

```python
from tools.memory_manager import MemoryManager

mm = MemoryManager()

# 获取状态
status = mm.get_status()
print(f"L2 大小：{status['L2_longterm']['size_kb']}KB")

# 搜索
results = mm.search_memory("股票分析")
for r in results:
    print(f"[{r['level']}] {r['source']}: {r['preview'][:100]}")

# 加载上下文（用于会话）
context = mm.load_context(levels=["L2", "L1"], days=7)

# 写入访问日志
mm.log_access("custom_action", note="手动记录")
```

## 🔄 自动化维护

### 心跳检查自动执行

每次心跳（30 分钟）会自动：
- ✅ 记录记忆访问轨迹
- ✅ 检查是否需要更新 daily note

### 每周维护（建议周日执行）

```bash
# 1. 归档旧记忆
python tools/memory_manager.py archive --older-than 30

# 2. 查看状态确认
python tools/memory_manager.py status
```

### 每月维护（建议每月 1 号）

- 审查 `MEMORY.md` 是否有冗余条目
- 检查 `memory/access_log.jsonl` 访问模式
- 清理过大的归档文件

## 💡 最佳实践

### ✅ 推荐做法

1. **会话开始**：加载 L2 长期记忆获取用户偏好
   ```bash
   python tools/memory_manager.py load-context --level L2
   ```

2. **复杂任务**：加载 L1+L2 获取完整上下文
   ```bash
   python tools/memory_manager.py load-context --level L1+L2 --days 7
   ```

3. **快速查找**：使用搜索而非浏览
   ```bash
   python tools/memory_manager.py search "关键词"
   ```

4. **定期归档**：保持 L1 精简
   ```bash
   python tools/memory_manager.py archive --older-than 30
   ```

### ❌ 避免做法

1. 不要一次性加载所有记忆（token 浪费）
2. 不要手动编辑 `access_log.jsonl`（影响轨迹分析）
3. 不要在 MEMORY.md 记录琐碎细节（保持 curated）
4. 不要删除原始 daily notes（至少保留 7 天）

## 📊 性能参考

| 操作 | 耗时 | Token 消耗 |
|------|------|-----------|
| 加载 L2 | <50ms | ~3KB |
| 加载 L1 (7 天) | <200ms | ~15KB |
| 搜索 | <100ms | 取决于结果 |
| 归档 (30 天) | <500ms | 0 |

## 🆘 故障排除

### 问题：搜索返回乱码
**解决**：设置 UTF-8 编码
```bash
$env:PYTHONUTF8=1
python tools/memory_manager.py search "关键词"
```

### 问题：找不到某天的记忆
**解决**：检查文件名格式
```bash
Get-ChildItem memory\*.md | Select-Object Name
```

### 问题：归档后想恢复
**解决**：从 `memory/archive/YYYY-MM/` 移回
```bash
Move-Item memory\archive\2026-02\2026-02-22.md memory\
```

## 📚 进阶阅读

- `docs/MEMORY_ARCHITECTURE.md` - 完整架构设计
- OpenViking 官方文档：https://github.com/volcengine/OpenViking

---

_版本：1.0 (2026-03-12)_
