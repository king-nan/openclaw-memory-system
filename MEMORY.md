# MEMORY.md - 长期记忆

_这是 curated 的重要记忆，不是原始日志。_

## 关于我的主人

- **名字**: 澜宝
- **妈妈邮箱**: `bochong3@126.com` (126 邮箱) ✅
- **时区**: Asia/Shanghai (GMT+8)
- **部署环境**: 阿里云服务器 (Windows Server 2025)
- **公网 IP**: 39.106.143.190
- **默认模型**: `dashscope-coding/qwen3.5-plus`（云端模型）✅
- **模型策略**: 纯云端模型（无本地模型/Ollama）

## 重要决定

- [2026-03-08] 优化为纯云端模型策略
  - 环境：阿里云服务器，无需本地模型
  - 移除：保温程序、ollama 配置、本地模型设置
  - 默认：dashscope-coding/qwen3.5-plus（云端）
  - 优势：高性能、大上下文、免维护
- [2026-03-04] 股票分析系统搭建完成
  - 数据下载：Baostock 官方 API，100% 成功率
  - 选股模型：多因子技术分析，每日选出 5 只
  - 定时任务：16:30 更新数据 +17:00 选股
- [2026-02-22] 启用 exec 工具执行本地命令，允许完全控制这台电脑
- [2026-02-22] 启用 Windows 11 系统自动优化
  - 每日 08:00 系统状态检查
  - 每周日 03:00 深度清理维护

## 项目/上下文

- 正在学习使用 OpenClaw 作为个人 AI 助手
- 目标：让 AI 能够正常使用这台电脑（执行命令、管理文件、自动化任务）

## 模型配置（纯云端）

### 当前模型
- **默认**: `dashscope-coding/qwen3.5-plus`（云端）✅
- **上下文**: 1,000,000 tokens
- **优势**: 高性能、大模型、免维护、无需本地部署

### 调用方式
- **OpenClaw 自动调用**: 无需手动配置
- **API 端点**: 阿里云 DashScope
- **响应模式**: 流式响应

### 已移除
- ❌ Ollama 本地模型
- ❌ 保温程序
- ❌ 本地模型调用脚本

## 邮箱账户

- **163邮箱**: lanb2026@163.com
  - 密码: Lanbao1234
  - 授权码: FFZdPMktuv59wXj9
  - 注册时间: 2026-02-22

---
_最后更新：2026-03-11（移除本地模型配置）_

## 记忆系统 2.0（2026-03-12 新增）

### 架构设计（OpenViking 风格）
- **L2 长期记忆**: `MEMORY.md` - curated 重要记忆（当前 3.26KB）
- **L1 短期记忆**: `memory/YYYY-MM-DD.md` - 日常原始日志（14 个文件，最近 7 天 6 个）
- **归档记忆**: `memory/archive/` - 30 天前的记忆自动归档

### 工具使用
```bash
# 查看状态
python tools/memory_manager.py status

# 搜索记忆
python tools/memory_manager.py search "关键词"

# 加载上下文（会话用）
python tools/memory_manager.py load-context --level L2

# 归档旧记忆
python tools/memory_manager.py archive --older-than 30
```

### 自动维护
- 每日：压缩 >5KB 的 daily notes
- 每周：归档 30 天前记忆
- 每月：审查 MEMORY.md 冗余
- 每次访问：记录轨迹到 `memory/access_log.jsonl`

### 文档
- `docs/MEMORY_ARCHITECTURE.md` - 完整架构说明

## 股票分析系统

### 数据位置
- **股票数据**: `D:\StockAnalysis\data\`
- **选股结果**: `D:\StockAnalysis\results\`
- **日志文件**: `D:\StockAnalysis\*.log`

### 工具列表
- `download_stocks_batch.py` - 分批下载工具（官方 Baostock API）
- `stock_selector.py` - 选股模型（多因子技术分析）
- `backtest_optimizer.py` - 回测优化器
- `update_stock_daily.py` - 每日盘后更新
- `complete_stocks.py` - 补全下载工具（2026-03-05 新增）

### 定时任务
- **Stock_Daily_Update**: 每日 16:30（盘后更新数据）
- **Stock_Daily_Select**: 每日 17:00（运行选股模型）

### 选股策略
- 5 日均线角度、量比、MACD 金叉、价格位置等多因子
- 每日选出最多 5 只股票
- 目标：预测未来一周上涨超过 9%

### 全量数据下载（2026-03-05 完成）
- **开始时间**: 13:19
- **完成时间**: 16:45（约 3.5 小时）
- **总股票数**: 10,179 只
- **成功下载**: 4,033 只（39.6%）
- **无数据**: 6,146 只（新股/停牌/代码无效）
- **最终总数**: 5,353 只 CSV 文件

## ��������Ϣ

- **����ϵͳ**: Windows Server 2025 �������İ� 64 λ���İ�
- **���� IP**: 39.106.143.190
- **�û���**: administer
- **����**: Al061125
- **��¼ʱ��**: 2026-03-07

