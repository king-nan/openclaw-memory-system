# TOOLS.md - Local Notes

Skills define _how_ tools work. This file is for _your_ specifics — the stuff that's unique to your setup.

## 模型策略（阿里云服务器 - 云端模型）

### 当前配置（2026-03-08 更新）
- **部署环境**: 阿里云服务器 (Windows Server 2025)
- **公网 IP**: 39.106.143.190
- **模型策略**: 纯云端模型 + 多模型策略
- **默认模型**: `dashscope-coding/qwen3.5-plus`
- **上下文窗口**: 1,000,000 tokens
- **优势**: 高性能、大上下文、免维护

### 多模型配置

| 场景 | 模型 | 上下文 | 说明 |
|------|------|--------|------|
| **默认/通用** | `qwen3.5-plus` | 1M | 日常任务、文档分析 |
| **代码编程** | `qwen3-coder-plus` | 1M | 代码编写、审查 |
| **多模态** | `kimi-k2.5` | 262k | 图片分析、OCR |
| **长文本生成** | `MiniMax-M2.5` | 204k | 报告、文章生成 |
| **最新旗舰** | `qwen3-max-2026-01-23` | 262k | 复杂推理任务 |

### 调用方式
- **工具调用**: 自动使用默认模型
- **手动切换**: 可通过指令切换模型
- **响应模式**: 流式响应
- **故障策略**: 自动重试

## 命令执行 (exec)

- **Shell**: PowerShell
- **工作目录**: `C:\Users\Administrator\.openclaw\workspace`
- **权限**: allowlist 模式（常用命令可执行）
- **超时**: 300 秒

## 记忆系统

- **长期记忆**: `MEMORY.md` - 重要事件、决定、偏好
- **日常记忆**: `memory/YYYY-MM-DD.md` - 每日日志
- **同步**: 自动同步到 QMD 后端

## 定期检查 (Heartbeat)

- **频率**: 每 30 分钟
- **活跃时间**: 08:00 - 23:00 (Asia/Shanghai)
- **任务**: 见 `HEARTBEAT.md`
- **保温程序**: ❌ 已移除（无需本地模型保温）

## 网络搜索

### Tavily Search（已配置）
- **API Key**: `tvly-dev-***` (已保存到环境变量)
- **工具**: `tools\tavily_search.py`
- **用法**: `python tools\tavily_search.py "搜索关键词"`
- **限制**: 开发环境 key，每月 1000 次搜索

### Web Fetch（无需 API）
- **工具**: `web_fetch` 工具
- **用法**: 抓取单个网页内容

---

## 股票数据更新工具（2026-03-11 更新）

### 问题背景
- **原始问题**: `update_stock_daily.py` 运行 10 分钟后崩溃
- **根本原因**: 部分 CSV 文件第一行数据损坏（日期列被写入其他字段值）
- **损坏模式**: 第一行日期 = 数值（如 `8.0`, `6-18`, `sz.000014`）而非日期格式

### 工具列表

#### 1. fix_corrupt_stocks.py（损坏修复）
```bash
# 检测并修复损坏的 CSV 文件
python tools\fix_corrupt_stocks.py

# 功能：
# - 扫描所有 CSV，检查第一行日期是否有效
# - 删除损坏的第一行，保留正常数据
# - 对严重损坏的文件重新下载完整数据
# - 日志：D:\StockAnalysis\fix_corrupt.log
```

#### 2. update_stocks_stable.py（稳定更新）
```bash
# 增量更新全部股票数据
python tools\update_stocks_stable.py

# 特点：
# - 增量更新（只更新需要的股票）
# - 进度保存（可中断恢复，状态文件：update_state.json）
# - 异常处理完善（超时重试 3 次）
# - 内存优化（每 100 只保存一次进度）
# - 日志：D:\StockAnalysis\update_stable.log
```

#### 3. update_stock_daily.py（原工具，需修复后使用）
```bash
# 每日盘后更新（已修复日期异常处理）
python tools\update_stock_daily.py
```

### 损坏文件识别方法
```python
# Python 检查 CSV 第一行日期是否有效
import pandas as pd
from datetime import datetime

def is_valid_date(date_str):
    if not isinstance(date_str, str) or len(date_str) != 10:
        return False
    try:
        datetime.strptime(date_str, '%Y-%m-%d')
        return True
    except:
        return False

df = pd.read_csv('000009.csv', encoding='utf-8-sig', nrows=1)
first_date = str(df.iloc[0]['日期'])
print(f"有效：{is_valid_date(first_date)}")
```

### 典型损坏案例
| 文件 | 损坏值 | 正常值应为 |
|------|--------|-----------|
| 000009.csv | `8` | `2026-03-11` |
| 000012.csv | `6-18` | `2026-03-10` |
| 000014.csv | `sz.000014` | `2026-03-11` |
| 000039.csv | `56495881.72` | `2026-03-11` |

### 更新流程（推荐）
1. **先修复**: `python tools\fix_corrupt_stocks.py`
2. **再更新**: `python tools\update_stocks_stable.py`
3. **最后选股**: `python tools\stock_selector.py`

---

Add whatever helps you do your job. This is your cheat sheet.
