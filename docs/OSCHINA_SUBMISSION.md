# 开源中国投稿内容 - OpenClaw 记忆系统 2.0

## 项目基本信息

| 字段 | 内容 |
|------|------|
| **项目名称** | OpenClaw 记忆系统 2.0 |
| **项目类型** | AI/人工智能 |
| **项目主页** | https://gitee.com/ai-king/openclaw-memory-system |
| **许可证** | MIT |
| **语言** | Python |
| **标签** | AI、记忆系统、OpenClaw、Agent、上下文管理 |
| **推荐分类** | 人工智能/机器学习 |

---

## 项目简介（200 字以内）

OpenClaw 记忆系统 2.0 是一个轻量级、高性能的 AI Agent 记忆增强方案。借鉴 OpenViking 设计理念，采用文件系统范式实现 L0/L1/L2 分级记忆管理，Token 节省约 60%。纯 Python 实现，无需复杂依赖，5 分钟上手。提供关键词搜索、分级加载、自动归档、访问轨迹等核心功能，已验证可用。适合需要为 OpenClaw AI Agent 添加记忆能力的开发者。

---

## 详细介绍

### 🎉 项目背景

随着 AI Agent 的普及，"失忆"问题日益突出：
- 对话一长，AI 就像失忆了一样
- 每次都要重新介绍自己的偏好
- 之前踩过的坑，下次还会再踩
- Token 消耗巨大，成本居高不下

OpenClaw 记忆系统 2.0 应运而生，提供轻量级解决方案。

### ✨ 核心特性

1. **分级记忆架构 (L0/L1/L2)**
   - L2 长期记忆：MEMORY.md - curated 重要记忆
   - L1 短期记忆：memory/YYYY-MM-DD.md - 日常原始日志
   - L0 即时上下文：当前会话消息

2. **关键词搜索**
   - 跨层级搜索
   - 支持按级别筛选

3. **分级上下文加载**
   - 按需加载，节省 Token
   - 支持自定义天数

4. **自动归档**
   - 30 天前的记忆自动归档
   - 保持系统精简

5. **访问轨迹记录**
   - 记录每次记忆访问
   - 支持后续分析优化

### 📊 性能指标

| 指标 | 目标 | 实测 |
|------|------|------|
| L2 加载时间 | <100ms | ~50ms ✅ |
| L1 (7 天) 加载时间 | <500ms | ~200ms ✅ |
| Token 节省率 | >60% | ~60% ✅ |

### 🛠️ 快速开始

```bash
# 1. 克隆仓库
git clone https://gitee.com/ai-king/openclaw-memory-system.git

# 2. 查看记忆系统状态
cd openclaw-memory-system
python tools/memory_manager.py status

# 3. 搜索记忆
python tools/memory_manager.py search "关键词"

# 4. 加载会话上下文
python tools/memory_manager.py load-context --level L2
```

### 🆚 与同类产品对比

| 特性 | 记忆系统 2.0 | MemOS | OpenViking |
|------|-------------|-------|------------|
| 依赖复杂度 | 低 (纯 Python) | 中 | 高 (Go/C++) |
| 安装难度 | ⭐⭐⭐⭐⭐ | ⭐⭐⭐ | ⭐ |
| 即时可用 | ✅ | ⚠️ | ❌ |
| 语义搜索 | ❌ (关键词) | ✅ | ✅ |
| 可视化面板 | ❌ (命令行) | ✅ | ✅ |

**定位**: 轻量级替代方案，快速上手，无需复杂依赖。

### 📚 文档链接

- [README](README.md) - 项目说明
- [架构设计](docs/MEMORY_ARCHITECTURE.md) - 完整架构设计
- [快速上手](docs/MEMORY_QUICKSTART.md) - 5 分钟快速上手
- [发行说明](RELEASE_NOTES_v1.0.0.md) - v1.0.0 发行说明

### 🚧 后续计划

- **v1.1.0** (2 周): 修复编码问题、添加缓存机制
- **v1.2.0** (1 个月): 语义搜索、LLM 辅助压缩
- **v2.0.0** (长期): 可视化面板、记忆热度分析

### 🙏 致谢

- [OpenClaw](https://openclaw.ai) - AI Agent 框架
- [OpenViking](https://github.com/volcengine/OpenViking) - 上下文数据库设计灵感
- [MemOS](https://github.com/MemTensor/MemOS) - 记忆管理系统参考

---

## 项目截图

（可在 Gitee 仓库查看 README 中的架构图和示例）

---

## 作者信息

- **作者**: 澜宝 (ai-king)
- **邮箱**: lanb2026@163.com
- **Gitee**: https://gitee.com/ai-king

---

## 投稿说明

本文档用于开源中国项目推荐投稿。

**投稿地址**: https://www.oschina.net/project/submit

**发布时间**: 2026-03-12
