#!/usr/bin/env python3
"""Dream Review - Gece yenik bak: son 24 saatte tekrarlanan işleri bul"""

import os
import sys
import json
from datetime import datetime, timedelta
import sqlite3

def get_hermes_db():
    """Connect to Hermes state database"""
    db_path = "/c/Users/EMRE/.hermes/state.db"
    if os.path.exists(db_path):
        return sqlite3.connect(db_path)
    return None

def get_sessions_last_24h():
    """Get sessions from last 24 hours"""
    conn = get_hermes_db()
    if not conn:
        return []
    
    cursor = conn.cursor()
    cutoff = (datetime.now() - timedelta(hours=24)).isoformat()
    
    try:
        cursor.execute("""
            SELECT session_id, created_at, messages 
            FROM sessions 
            WHERE created_at > ?
        """, (cutoff,))
        return cursor.fetchall()
    except:
        return []
    finally:
        conn.close()

def analyze_patterns(sessions):
    """Analyze repeated patterns in sessions"""
    patterns = {}
    
    for session_id, created_at, messages in sessions:
        if messages:
            try:
                data = json.loads(messages) if isinstance(messages, str) else messages
                for msg in data if isinstance(data, list) else [data]:
                    content = msg.get("content", "") if isinstance(msg, dict) else str(msg)
                    # Look for repeated phrases
                    if "youtube" in content.lower():
                        patterns["youtube"] = patterns.get("youtube", 0) + 1
                    if "test" in content.lower() or "çalıştır" in content.lower():
                        patterns["test"] = patterns.get("test", 0) + 1
                    if "push" in content.lower() or "commit" in content.lower():
                        patterns["push"] = patterns.get("push", 0) + 1
                    if "görüntü" in content.lower() or "video" in content.lower():
                        patterns["video"] = patterns.get("video", 0) + 1
            except:
                pass
    
    return patterns

def get_tool_usage():
    """Analyze tool usage patterns"""
    common_tools = {}
    conn = get_hermes_db()
    if conn:
        cursor = conn.cursor()
        try:
            cursor.execute("""
                SELECT tool_name, COUNT(*) as count 
                FROM tool_calls 
                WHERE created_at > ?
                GROUP BY tool_name
                ORDER BY count DESC
                LIMIT 10
            """, ((datetime.now() - timedelta(hours=24)).isoformat(),))
            return cursor.fetchall()
        except:
            pass
        finally:
            conn.close()
    return []

def check_memory_files():
    """Check for duplicate entries in memory files"""
    issues = []
    memory_path = "/c/Users/EMRE/.hermes/MEMORY.md"
    user_path = "/c/Users/EMRE/.hermes/USER.md"
    
    # Simple check for duplicate sections
    for path in [memory_path, user_path]:
        if os.path.exists(path):
            with open(path, 'r') as f:
                content = f.read()
                lines = content.split('\n')
                if len(lines) != len(set(lines)):
                    issues.append(f"Kendini andran satırlar var: {path}")
    
    return issues

def generate_report(date_str, patterns, tools, issues):
    """Generate the daily report"""
    report = []
    report.append(f"📅 {date_str} - Dream Review")
    report.append("")
    
    # Patterns
    if patterns:
        report.append("⚠️ Tekrarlanan istekler:")
        for pattern, count in patterns.items():
            if count >= 2:
                report.append(f"  - {pattern}: {count} kez")
    
    # Tool usage
    if tools:
        report.append("")
        report.append("🔧 En çok kullanılan araçlar:")
        for tool, count in tools[:3]:
            report.append(f"  - {tool}: {count} kez")
    
    # Issues
    if issues:
        report.append("")
        report.append("🧹 Temizlik gerektirenler:")
        for issue in issues:
            report.append(f"  - {issue}")
    
    # Recommendations
    report.append("")
    report.append("💡 Öneriler:")
    if patterns.get("youtube", 0) >= 3:
        report.append("  - youtube-scraper skill'ini otomatik çalıştır")
    if patterns.get("test", 0) >= 3:
        report.append("  - workflow.py içinde test sonuçlarını otomatik ekle")
    if patterns.get("push", 0) >= 3:
        report.append("  - Git push öncesi onay kontrolü ekle")
    if patterns.get("video", 0) >= 3:
        report.append("  - YouTube scraper skill'ini günlük cron'a ekle")
    
    report.append("")
    if not patterns:
        report.append("✅ Sessiz bir gün - her şey yolunda")
    
    return '\n'.join(report)

def main():
    today = datetime.now().strftime("%d %B %Y")
    
    # Get patterns
    sessions = get_sessions_last_24h()
    patterns = analyze_patterns(sessions)
    tools = get_tool_usage()
    issues = check_memory_files()
    
    # Generate report
    report = generate_report(today, patterns, tools, issues)
    
    # Save report
    cache_dir = "/c/Users/EMRE/.hermes/cache/dream"
    os.makedirs(cache_dir, exist_ok=True)
    
    report_path = os.path.join(cache_dir, f"DREAM-{datetime.now().strftime('%Y-%m-%d')}.txt")
    with open(report_path, 'w') as f:
        f.write(report)
    
    print(f"📊 Dream Review tamamlandı: {report_path}")
    print(report)
    
    return 0

if __name__ == "__main__":
    sys.exit(main())