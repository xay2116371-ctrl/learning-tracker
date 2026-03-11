#!/usr/bin/env python3
"""
Learning Tracker - 学习追踪器
记录学习进度、每日打卡、学习时长和目标完成情况
"""

import json
import sys
from datetime import datetime, timedelta
from pathlib import Path

# 配置
MEMORY_DIR = Path.home() / '.openclaw' / 'workspace' / 'memory'
PROJECT_FILE = Path.home() / '.openclaw' / 'workspace' / 'learning-project.json'

def init_project(name="学习项目", daily_hours=2, weekly_hours=14, topics=None):
    """初始化学习项目"""
    if topics is None:
        topics = ["基础", "进阶", "实战", "项目"]
    
    project = {
        "name": name,
        "start_date": datetime.now().isoformat(),
        "daily_goal_hours": daily_hours,
        "weekly_goal_hours": weekly_hours,
        "topics": topics,
        "current_topic": 0,
        "total_hours": 0,
        "total_days": 0
    }
    
    with open(PROJECT_FILE, 'w', encoding='utf-8') as f:
        json.dump(project, f, indent=2, ensure_ascii=False)
    
    print(f"✅ 学习项目已初始化")
    print(f"📚 项目：{project['name']}")
    print(f"🎯 每日目标：{daily_hours}小时 | 每周目标：{weekly_hours}小时")
    print(f"📖 学习路径：{' → '.join(topics)}")
    return project

def create_daily_log(date=None):
    """创建每日学习日志"""
    if date is None:
        date = datetime.now()
    
    date_str = date.strftime('%Y-%m-%d')
    log_file = MEMORY_DIR / f'{date_str}.md'
    
    # 确保目录存在
    MEMORY_DIR.mkdir(parents=True, exist_ok=True)
    
    # 检查是否已存在
    if log_file.exists():
        content = log_file.read_text(encoding='utf-8')
        if '学习记录' in content:
            print(f"ℹ️  {date_str} 的日志已存在")
            return log_file
    
    # 读取项目配置
    project_name = "学习项目"
    if PROJECT_FILE.exists():
        with open(PROJECT_FILE, 'r', encoding='utf-8') as f:
            project = json.load(f)
            project_name = project.get('name', '学习项目')
    
    # 创建日志模板
    log_content = f"""# {date_str} 学习记录

## {project_name}

### 今日目标
- [ ] 

### 学习内容
- [ ] 

### 代码练习
- [ ] 

### 遇到的问题 & 解决
- 

### 学习时长
- 开始时间：
- 结束时间：
- 总计：____ 小时

### 明日计划
- 

### 心情/状态
- 

---
_打卡完成 ✅_
"""
    
    log_file.write_text(log_content, encoding='utf-8')
    print(f"✅ {date_str} 学习日志已创建")
    print(f"📁 文件：{log_file}")
    return log_file

def complete_checkin(date=None, hours=0):
    """完成打卡"""
    if date is None:
        date = datetime.now()
    
    date_str = date.strftime('%Y-%m-%d')
    log_file = MEMORY_DIR / f'{date_str}.md'
    
    if not log_file.exists():
        print(f"❌ {date_str} 的日志不存在，先创建日志")
        create_daily_log(date)
        return
    
    content = log_file.read_text(encoding='utf-8')
    
    # 更新学习时长
    if hours > 0:
        content = content.replace('总计：____ 小时', f'总计：{hours} 小时')
    
    # 标记完成
    if '_打卡完成 ✅_' not in content:
        content = content.rstrip() + "\n\n_打卡完成 ✅_\n"
    
    log_file.write_text(content, encoding='utf-8')
    
    # 更新项目统计
    if PROJECT_FILE.exists():
        with open(PROJECT_FILE, 'r', encoding='utf-8') as f:
            project = json.load(f)
        project['total_days'] = project.get('total_days', 0) + 1
        project['total_hours'] = project.get('total_hours', 0) + hours
        with open(PROJECT_FILE, 'w', encoding='utf-8') as f:
            json.dump(project, f, indent=2, ensure_ascii=False)
    
    print(f"✅ {date_str} 打卡完成！学习 {hours} 小时")
    
    # 检查连续性
    check_streak()

def check_streak():
    """检查连续打卡天数"""
    today = datetime.now().date()
    streak = 0
    
    for i in range(365):
        check_date = today - timedelta(days=i)
        log_file = MEMORY_DIR / f'{check_date.strftime("%Y-%m-%d")}.md'
        
        if log_file.exists():
            content = log_file.read_text(encoding='utf-8')
            if '✅' in content:
                streak += 1
            else:
                break
        else:
            # 允许今天还没有日志
            if i == 0:
                continue
            break
    
    print(f"🔥 当前连续打卡：{streak}天")
    if streak >= 7:
        print("🌟 坚持一周了！继续保持！")
    if streak >= 30:
        print("🏆 月度成就！太棒了！")
    if streak == 0:
        print("💪 今天记得打卡哦！")
    
    return streak

def get_stats(days=7):
    """获取学习统计"""
    if not MEMORY_DIR.exists():
        print("❌ memory 目录不存在")
        return
    
    today = datetime.now()
    total_hours = 0
    completed_days = 0
    total_days = 0
    daily_logs = []
    
    for i in range(days):
        date = today - timedelta(days=i)
        date_str = date.strftime('%Y-%m-%d')
        log_file = MEMORY_DIR / f'{date_str}.md'
        
        if log_file.exists():
            total_days += 1
            content = log_file.read_text(encoding='utf-8')
            
            is_completed = '✅' in content
            if is_completed:
                completed_days += 1
            
            # 提取学习时长
            hours = 0
            for line in content.split('\n'):
                if '总计：' in line and '小时' in line:
                    try:
                        hours = float(line.split('总计：')[1].split('小时')[0].strip())
                        total_hours += hours
                    except:
                        pass
            
            daily_logs.append({
                'date': date_str,
                'hours': hours,
                'completed': is_completed
            })
    
    # 打印统计
    print(f"\n📊 学习统计 (最近{days}天)")
    print(f"━━━━━━━━━━━━━━━━━━━━━━━━━━━━")
    
    for log in reversed(daily_logs):
        status = "✅" if log['completed'] else "⭕"
        hours = f"{log['hours']}h" if log['hours'] > 0 else "--"
        print(f"{status} {log['date']}  {hours}")
    
    print(f"━━━━━━━━━━━━━━━━━━━━━━━━━━━━")
    print(f"📅 有记录的天数：{total_days}")
    print(f"✅ 完成打卡：{completed_days}天")
    print(f"⏱️ 总学习时长：{total_hours:.1f}小时")
    if total_days > 0:
        print(f"🔥 打卡率：{completed_days/total_days*100:.0f}%")
        print(f"📈 日均学习：{total_hours/total_days:.1f}小时")
    
    # 读取项目总览
    if PROJECT_FILE.exists():
        with open(PROJECT_FILE, 'r', encoding='utf-8') as f:
            project = json.load(f)
        print(f"\n📚 项目：{project['name']}")
        print(f"🎯 总学习天数：{project.get('total_days', 0)}")
        print(f"⏱️ 总学习时长：{project.get('total_hours', 0):.1f}小时")
    
    return {
        'total_days': total_days,
        'completed_days': completed_days,
        'total_hours': total_hours
    }

def generate_weekly_report():
    """生成周报"""
    today = datetime.now()
    week_start = today - timedelta(days=today.weekday())
    
    # 收集本周数据
    total_hours = 0
    completed_days = 0
    daily_logs = []
    
    for i in range(7):
        date = week_start + timedelta(days=i)
        if date > today:
            break
        
        date_str = date.strftime('%Y-%m-%d')
        log_file = MEMORY_DIR / f'{date_str}.md'
        
        if log_file.exists():
            content = log_file.read_text(encoding='utf-8')
            hours = 0
            for line in content.split('\n'):
                if '总计：' in line and '小时' in line:
                    try:
                        hours = float(line.split('总计：')[1].split('小时')[0].strip())
                        total_hours += hours
                    except:
                        pass
            
            is_completed = '✅' in content
            if is_completed:
                completed_days += 1
            
            daily_logs.append({
                'date': date_str,
                'hours': hours,
                'completed': is_completed,
                'weekday': date.strftime('%A')
            })
    
    # 生成报告
    report = f"""# 周报：{week_start.strftime('%Y-%m-%d')} ~ {today.strftime('%Y-%m-%d')}

## 📊 学习概况
- 学习天数：{completed_days} / 7 天
- 总时长：{total_hours:.1f} 小时
- 日均：{total_hours/completed_days:.1f} 小时 (如有完成)
- 完成率：{completed_days/7*100:.0f}%

## 📅 每日详情
"""
    
    for log in daily_logs:
        status = "✅" if log['completed'] else "⭕"
        hours = f"{log['hours']}h" if log['hours'] > 0 else "--"
        report += f"- {log['date']} ({log['weekday']})  {status} {hours}\n"
    
    report += f"""
## 🎯 本周完成的内容
- 

## ⚠️ 遇到的挑战
- 

## 💡 收获与心得
- 

## 📋 下周计划
- 

---
_生成时间：{datetime.now().strftime('%Y-%m-%d %H:%M')}_
"""
    
    # 保存报告
    week_num = week_start.strftime('%Y-%W')
    report_file = MEMORY_DIR / f'weekly-{week_num}.md'
    report_file.write_text(report, encoding='utf-8')
    
    print(f"📋 周报已生成：{report_file}")
    print(f"\n本周学习 {completed_days} 天，总计 {total_hours:.1f} 小时")
    
    return report_file

def show_help():
    """显示帮助"""
    help_text = """
📚 Learning Tracker - 学习追踪器

用法：python learning_tracker.py <命令> [参数]

命令:
  init [name] [daily_hours]     初始化学习项目
  checkin [YYYY-MM-DD]          创建今日/指定日期日志
  complete [hours]              完成打卡 (可选：学习时长)
  stats [days]                  查看学习统计 (默认 7 天)
  streak                        检查连续打卡天数
  weekly                        生成周报
  help                          显示帮助

示例:
  python learning_tracker.py init "Solana 学习" 2
  python learning_tracker.py checkin
  python learning_tracker.py complete 3
  python learning_tracker.py stats 30
  python learning_tracker.py weekly

🌱 Keep learning, keep growing!
"""
    print(help_text)

def main():
    if len(sys.argv) < 2:
        show_help()
        return
    
    command = sys.argv[1]
    
    if command == 'init':
        name = sys.argv[2] if len(sys.argv) > 2 else "学习项目"
        daily_hours = int(sys.argv[3]) if len(sys.argv) > 3 else 2
        init_project(name, daily_hours)
    
    elif command == 'checkin':
        date_str = sys.argv[2] if len(sys.argv) > 2 else None
        if date_str:
            date = datetime.strptime(date_str, '%Y-%m-%d')
        else:
            date = datetime.now()
        create_daily_log(date)
    
    elif command == 'complete':
        hours = float(sys.argv[2]) if len(sys.argv) > 2 else 0
        complete_checkin(hours=hours)
    
    elif command == 'stats':
        days = int(sys.argv[2]) if len(sys.argv) > 2 else 7
        get_stats(days)
    
    elif command == 'streak':
        check_streak()
    
    elif command == 'weekly':
        generate_weekly_report()
    
    elif command == 'help':
        show_help()
    
    else:
        print(f"❌ 未知命令：{command}")
        show_help()

if __name__ == '__main__':
    main()
