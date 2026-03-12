#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
记忆管理器 - OpenViking 风格增强
分级上下文加载、自动压缩、检索轨迹

用法:
    python tools/memory_manager.py status
    python tools/memory_manager.py compress --date 2026-03-05
    python tools/memory_manager.py archive --older-than 30
    python tools/memory_manager.py search "关键词"
    python tools/memory_manager.py load-context --level L1
"""

import os
import sys
import json
import argparse
from datetime import datetime, timedelta
from pathlib import Path
from typing import List, Dict, Optional, Any

# 工作区根目录
WORKSPACE = Path(r"C:\Users\Administrator\.openclaw\workspace")
MEMORY_DIR = WORKSPACE / "memory"
MEMORY_MD = WORKSPACE / "MEMORY.md"
ACCESS_LOG = MEMORY_DIR / "access_log.jsonl"
ARCHIVE_DIR = MEMORY_DIR / "archive"


class MemoryManager:
    """记忆管理器 - 分级加载、压缩、归档"""
    
    def __init__(self):
        self.workspace = WORKSPACE
        self.memory_dir = MEMORY_DIR
        self.memory_md = MEMORY_MD
        self.access_log = ACCESS_LOG
        self.archive_dir = ARCHIVE_DIR
        
        # 确保目录存在
        self.memory_dir.mkdir(exist_ok=True)
        self.archive_dir.mkdir(exist_ok=True)
    
    def log_access(self, action: str, **kwargs):
        """记录访问轨迹"""
        entry = {
            "timestamp": datetime.now().isoformat(),
            "action": action,
            **kwargs
        }
        with open(self.access_log, "a", encoding="utf-8") as f:
            f.write(json.dumps(entry, ensure_ascii=False) + "\n")
    
    def load_longterm_memory(self) -> str:
        """加载 L2 - 长期记忆 (MEMORY.md)"""
        self.log_access("load", level="L2", target="MEMORY.md")
        if self.memory_md.exists():
            return self.memory_md.read_text(encoding="utf-8")
        return ""
    
    def load_daily_notes(self, days: int = 7) -> List[Dict[str, Any]]:
        """加载 L1 - 短期记忆（最近 N 天的 daily notes）"""
        self.log_access("load", level="L1", days=days)
        notes = []
        today = datetime.now()
        
        for i in range(days):
            date = today - timedelta(days=i)
            date_str = date.strftime("%Y-%m-%d")
            note_path = self.memory_dir / f"{date_str}.md"
            
            if note_path.exists():
                try:
                    content = note_path.read_text(encoding="utf-8")
                except UnicodeDecodeError:
                    try:
                        content = note_path.read_text(encoding="gbk")
                    except:
                        continue
                notes.append({
                    "date": date_str,
                    "path": str(note_path),
                    "content": content,
                    "size": len(content)
                })
        
        return notes
    
    def load_project_context(self, project_name: str) -> Optional[str]:
        """加载项目上下文"""
        project_path = self.memory_dir / "projects" / f"{project_name}.md"
        if project_path.exists():
            self.log_access("load", level="L1", type="project", name=project_name)
            return project_path.read_text(encoding="utf-8")
        return None
    
    def search_memory(self, query: str, level: str = "all") -> List[Dict]:
        """搜索记忆（关键词匹配）"""
        self.log_access("search", query=query, level=level)
        results = []
        
        # 搜索 L2 - 长期记忆
        if level in ["all", "L2"]:
            content = self.load_longterm_memory()
            if query.lower() in content.lower():
                results.append({
                    "level": "L2",
                    "source": "MEMORY.md",
                    "preview": content[:200] + "..." if len(content) > 200 else content
                })
        
        # 搜索 L1 - 日常记忆
        if level in ["all", "L1"]:
            for note_file in self.memory_dir.glob("*.md"):
                if note_file.name.startswith("_") or note_file.name == "access_log.jsonl":
                    continue
                try:
                    content = note_file.read_text(encoding="utf-8")
                except UnicodeDecodeError:
                    try:
                        content = note_file.read_text(encoding="gbk")
                    except:
                        continue  # 跳过无法读取的文件
                if query.lower() in content.lower():
                    results.append({
                        "level": "L1",
                        "source": note_file.name,
                        "preview": content[:200] + "..." if len(content) > 200 else content
                    })
        
        return results
    
    def compress_daily_note(self, date_str: str) -> Dict:
        """压缩日常记忆，提取关键点"""
        note_path = self.memory_dir / f"{date_str}.md"
        if not note_path.exists():
            return {"error": f"Note not found: {date_str}"}
        
        content = note_path.read_text(encoding="utf-8")
        
        # 简单压缩：提取标题和关键点
        lines = content.split("\n")
        key_points = []
        for line in lines:
            line = line.strip()
            if line.startswith("#") or line.startswith("-") or line.startswith("*"):
                if len(line) < 200:  # 只保留简短的要点
                    key_points.append(line)
        
        compressed = {
            "date": date_str,
            "original_size": len(content),
            "compressed_size": len("\n".join(key_points)),
            "key_points": key_points
        }
        
        self.log_access("compress", source=date_str, ratio=compressed["compressed_size"]/compressed["original_size"])
        return compressed
    
    def archive_old_notes(self, older_than_days: int = 30) -> Dict:
        """归档旧记忆"""
        cutoff = datetime.now() - timedelta(days=older_than_days)
        archived = []
        
        for note_file in self.memory_dir.glob("*.md"):
            if note_file.name.startswith("_") or note_file.name == "access_log.jsonl":
                continue
            
            # 解析文件名中的日期
            try:
                date_str = note_file.stem  # YYYY-MM-DD
                note_date = datetime.strptime(date_str, "%Y-%m-%d")
                
                if note_date < cutoff:
                    # 移动到归档目录
                    month_dir = self.archive_dir / date_str[:7]  # YYYY-MM
                    month_dir.mkdir(exist_ok=True)
                    target_path = month_dir / note_file.name
                    note_file.rename(target_path)
                    archived.append(str(note_file.name))
            except ValueError:
                continue  # 跳过非日期格式的文件
        
        self.log_access("archive", count=len(archived), older_than=older_than_days)
        return {"archived": archived, "count": len(archived)}
    
    def get_status(self) -> Dict:
        """获取记忆系统状态"""
        daily_notes = list(self.memory_dir.glob("*.md"))
        daily_notes = [f for f in daily_notes if not f.name.startswith("_") and f.name != "access_log.jsonl"]
        
        archive_notes = list(self.archive_dir.rglob("*.md"))
        
        # 计算最近 7 天的笔记（处理带后缀的文件名如 2026-03-03-afternoon.md）
        def parse_date_from_filename(name: str) -> Optional[datetime]:
            stem = Path(name).stem
            # 尝试提取 YYYY-MM-DD 格式
            if len(stem) >= 10:
                try:
                    return datetime.strptime(stem[:10], "%Y-%m-%d")
                except ValueError:
                    pass
            return None
        
        recent_7 = sum(1 for f in daily_notes if parse_date_from_filename(f.name) and (datetime.now() - parse_date_from_filename(f.name)).days <= 7)
        
        return {
            "workspace": str(self.workspace),
            "L2_longterm": {
                "file": str(self.memory_md),
                "exists": self.memory_md.exists(),
                "size_kb": round(self.memory_md.stat().st_size / 1024, 2) if self.memory_md.exists() else 0
            },
            "L1_shortterm": {
                "daily_notes_count": len(daily_notes),
                "recent_7_days": recent_7
            },
            "archive": {
                "archived_notes_count": len(archive_notes)
            },
            "access_log": {
                "entries": sum(1 for _ in open(self.access_log, encoding="utf-8")) if self.access_log.exists() else 0
            }
        }
    
    def load_context(self, levels: List[str] = ["L2"], days: int = 7) -> str:
        """加载分级上下文（用于会话）"""
        context_parts = []
        
        if "L2" in levels:
            l2_content = self.load_longterm_memory()
            if l2_content:
                context_parts.append("## 长期记忆 (L2)\n" + l2_content)
        
        if "L1" in levels:
            notes = self.load_daily_notes(days)
            if notes:
                l1_content = "\n\n".join([f"### {note['date']}\n{note['content']}" for note in notes])
                context_parts.append(f"## 短期记忆 (L1, 最近{days}天)\n" + l1_content)
        
        self.log_access("load_context", levels=levels, days=days)
        return "\n\n---\n\n".join(context_parts)


def main():
    parser = argparse.ArgumentParser(description="记忆管理器 - OpenViking 风格")
    subparsers = parser.add_subparsers(dest="command", help="命令")
    
    # status
    subparsers.add_parser("status", help="查看记忆系统状态")
    
    # search
    search_parser = subparsers.add_parser("search", help="搜索记忆")
    search_parser.add_argument("query", help="搜索关键词")
    search_parser.add_argument("--level", choices=["L1", "L2", "all"], default="all")
    
    # compress
    compress_parser = subparsers.add_parser("compress", help="压缩日常记忆")
    compress_parser.add_argument("--date", required=True, help="日期 (YYYY-MM-DD)")
    
    # archive
    archive_parser = subparsers.add_parser("archive", help="归档旧记忆")
    archive_parser.add_argument("--older-than", type=int, default=30, help="归档 N 天前的记忆")
    
    # load-context
    context_parser = subparsers.add_parser("load-context", help="加载分级上下文")
    context_parser.add_argument("--level", choices=["L1", "L2", "L1+L2"], default="L2")
    context_parser.add_argument("--days", type=int, default=7, help="加载最近 N 天")
    
    args = parser.parse_args()
    mm = MemoryManager()
    
    if args.command == "status":
        status = mm.get_status()
        print(json.dumps(status, ensure_ascii=False, indent=2))
    
    elif args.command == "search":
        results = mm.search_memory(args.query, args.level)
        print(f"找到 {len(results)} 条结果:\n")
        for r in results:
            print(f"[{r['level']}] {r['source']}")
            print(f"  {r['preview']}\n")
    
    elif args.command == "compress":
        result = mm.compress_daily_note(args.date)
        print(json.dumps(result, ensure_ascii=False, indent=2))
    
    elif args.command == "archive":
        result = mm.archive_old_notes(args.older_than)
        print(f"归档完成：{result['count']} 个文件")
        if result['archived']:
            print("归档文件:", ", ".join(result['archived']))
    
    elif args.command == "load-context":
        levels = ["L2"] if args.level == "L2" else ["L2", "L1"] if args.level == "L1+L2" else ["L1"]
        context = mm.load_context(levels, args.days)
        print(context)
    
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
