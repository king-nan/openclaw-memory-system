# 记忆架构 2.0 - OpenViking 风格增强

_基于文件系统范式的分级上下文管理系统_

## 🎯 设计理念（借鉴 OpenViking）

1. **文件系统范式** - 像管理本地文件一样管理记忆
2. **分级上下文加载** - L0/L1/L2 三层结构，按需加载节省 token
3. **自动记忆压缩** - 定期提取长期记忆，保持系统精简
4. **可观测检索** - 记录记忆访问轨迹，便于优化

## 📐 架构设计

### 三层分级结构

```
┌─────────────────────────────────────────────────────────┐
│  L0 - 即时上下文 (Hot Context)                          │
│  - 当前会话消息                                         │
│  - 最近 5 条对话                                        │
│  - 临时工作区状态                                       │
│  Token 预算：~2000                                      │
└─────────────────────────────────────────────────────────┘
                          ↓ 需要时加载
┌─────────────────────────────────────────────────────────┐
│  L1 - 短期记忆 (Working Memory)                         │
│  - 最近 7 天的 daily notes                              │
│  - 当前活跃项目上下文                                   │
│  - 待办任务/进行中工作                                  │
│  Token 预算：~8000                                      │
└─────────────────────────────────────────────────────────┘
                          ↓ 需要时加载
┌─────────────────────────────────────────────────────────┐
│  L2 - 长期记忆 (Long-term Memory)                       │
│  - MEMORY.md (curated 重要记忆)                         │
│  - 用户画像/偏好/边界                                   │
│  - 历史决策/经验教训                                    │
│  Token 预算：~4000                                      │
└─────────────────────────────────────────────────────────┘
```

## 📁 文件系统布局

```
workspace/
├── MEMORY.md                      # L2 - 长期记忆（核心）
├── memory/
│   ├── YYYY-MM-DD.md              # L1 - 日常记忆（原始日志）
│   ├── projects/                  # 项目上下文
│   │   ├── stock-analysis.md
│   │   └── openclaw-config.md
│   └── archive/                   # 归档记忆（>30 天）
│       └── 2026-02/
├── docs/
│   └── MEMORY_ARCHITECTURE.md     # 本文档
└── tools/
    └── memory_manager.py          # 记忆管理工具
```

## 🔄 记忆流动

### 日常流程
```
会话进行中 → L0 (即时上下文)
    ↓ 会话结束
写入 daily note → L1 (短期记忆)
    ↓ 心跳检查（每 30 分钟）
提取重要事件 → L2 (长期记忆)
    ↓ 每周维护
压缩/归档旧记忆 → Archive
```

### 自动压缩规则

| 触发条件 | 动作 | 目标 |
|---------|------|------|
| daily note > 5KB | 提取关键点 | MEMORY.md |
| 项目完成 | 总结经验教训 | MEMORY.md + 项目归档 |
| 记忆 > 30 天 | 移动到 archive/ | 减少 L1 负载 |
| MEMORY.md > 50KB | 合并冗余条目 | 精简长期记忆 |

## 🛠️ 工具使用

### 记忆管理器（memory_manager.py）

```bash
# 查看记忆状态
python tools/memory_manager.py status

# 压缩指定日期的记忆
python tools/memory_manager.py compress --date 2026-03-05

# 归档 30 天前的记忆
python tools/memory_manager.py archive --older-than 30

# 检索记忆（关键词）
python tools/memory_manager.py search "股票分析"

# 生成分级上下文（用于会话）
python tools/memory_manager.py load-context --level L1
```

### API 调用（Python）

```python
from tools.memory_manager import MemoryManager

mm = MemoryManager()

# 加载分级上下文
context = mm.load_context(levels=['L2', 'L1'], days=7)

# 写入记忆
mm.write_daily_note(date='2026-03-12', content='...', tags=['项目', '决策'])

# 提取长期记忆
mm.extract_to_longterm(source='2026-03-12.md', importance='high')
```

## 📊 检索轨迹（简化版）

每次记忆访问记录到 `memory/access_log.jsonl`：

```jsonl
{"timestamp": "2026-03-12T07:30:00Z", "action": "load", "level": "L2", "reason": "session_start"}
{"timestamp": "2026-03-12T07:35:00Z", "action": "search", "query": "股票分析", "results": 3}
{"timestamp": "2026-03-12T07:40:00Z", "action": "write", "target": "memory/2026-03-12.md"}
```

每周分析访问模式，优化记忆组织。

## 🎯 最佳实践

### 写入记忆
- ✅ 记录决策原因，不只是结果
- ✅ 区分事实 vs 观点
- ✅ 添加标签便于检索
- ❌ 避免记录敏感信息（密码、密钥）

### 读取记忆
- ✅ 优先 L2（长期记忆）获取用户偏好
- ✅ 按需加载 L1（避免一次性加载所有）
- ✅ 使用搜索而非全量扫描

### 维护记忆
- ✅ 每周清理过期记忆
- ✅ 每月审查 MEMORY.md 冗余
- ✅ 保留原始日志至少 7 天

## 📈 性能指标

| 指标 | 目标 | 当前 |
|------|------|------|
| L2 加载时间 | <100ms | - |
| L1 (7 天) 加载时间 | <500ms | - |
| 记忆检索准确率 | >90% | - |
| Token 节省率 | >60% | - |

---

_版本：2.0 (2026-03-12) - OpenViking 风格增强版_
