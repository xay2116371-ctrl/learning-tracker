---
name: learning-tracker
description: |
  Track learning progress, daily check-ins, study hours, and goal completion.
  Perfect for coding bootcamps, language learning, or any skill-building journey.
  Creates daily logs, weekly summaries, and progress analytics.
compatibility: Works with any markdown-based memory system
metadata:
  author: 青鸟 (Qingniao)
  version: "1.0.0"
  clawdbot:
    emoji: 📚
    homepage: "https://github.com/anyx/learning-tracker"
    requires:
      env: []
---

# Learning Tracker - 学习追踪器

记录学习进度、每日打卡、学习时长和目标完成情况的技能。

## 功能

- 📅 **每日打卡** - 创建/更新每日学习日志
- ⏱️ **时长统计** - 追踪学习时间和连续性
- 🎯 **目标管理** - 设置和追踪学习目标
- 📊 **进度报告** - 生成周/月学习报告
- 🔥 **连续打卡** - 保持学习动力

## 快速开始

### 1. 初始化学习项目

```bash
python3 <<'EOF'
import json
from datetime import datetime

project = {
    "name": "Solana 开发学习",
    "start_date": datetime.now().isoformat(),
    "daily_goal_hours": 2,
    "weekly_goal_hours": 14,
    "topics": ["Rust 基础", "Solana 架构", "智能合约", "前端集成"],
    "current_topic": 0
}

with open('learning-project.json', 'w') as f:
    json.dump(project, f, indent=2, ensure_ascii=False)

print("✅ 学习项目已初始化")
print(f"📚 项目：{project['name']}")
print(f"🎯 每日目标：{project['daily_goal_hours']}小时")
EOF
```

### 2. 每日打卡

```bash
python3 <<'EOF'
import json
from datetime import datetime
from pathlib import Path

# 读取项目配置
with open('learning-project.json', 'r') as f:
    project = json.load(f)

# 创建今日日志
today = datetime.now().strftime('%Y-%m-%d')
log_file = Path(f'memory/{today}.md')

if not log_file.parent.exists():
    log_file.parent.mkdir(parents=True)

log_content = f"""# {today} 学习记录

## {project['name']}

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

---
_打卡完成 ✅_
"""

log_file.write_text(log_content, encoding='utf-8')
print(f"✅ {today} 学习日志已创建")
print(f"📁 文件：{log_file}")
EOF
```

### 3. 完成打卡

```bash
python3 <<'EOF'
import json
from datetime import datetime
from pathlib import Path

today = datetime.now().strftime('%Y-%m-%d')
log_file = Path(f'memory/{today}.md')

if log_file.exists():
    content = log_file.read_text(encoding='utf-8')
    # 标记打卡完成
    if '_打卡完成 ✅_' not in content:
        content = content.rstrip() + "\n\n_打卡完成 ✅_\n"
        log_file.write_text(content, encoding='utf-8')
        print("✅ 今日打卡已完成！")
    else:
        print("✓ 今日已打卡")
    
    # 更新学习状态
    update_learning_state(completed=True)
else:
    print("❌ 今日日志不存在，先创建日志")
EOF
```

### 4. 查看学习统计

```bash
python3 <<'EOF'
import json
from datetime import datetime, timedelta
from pathlib import Path

def get_learning_stats(days=7):
    memory_dir = Path('memory')
    if not memory_dir.exists():
        print("❌ memory 目录不存在")
        return
    
    today = datetime.now()
    total_hours = 0
    completed_days = 0
    total_days = 0
    
    for i in range(days):
        date = (today - timedelta(days=i)).strftime('%Y-%m-%d')
        log_file = memory_dir / f'{date}.md'
        
        if log_file.exists():
            total_days += 1
            content = log_file.read_text(encoding='utf-8')
            
            if '✅' in content:
                completed_days += 1
            
            # 尝试提取学习时长
            if '总计：' in content:
                for line in content.split('\n'):
                    if '总计：' in line and '小时' in line:
                        try:
                            hours = float(line.split('总计：')[1].split('小时')[0].strip())
                            total_hours += hours
                        except:
                            pass
    
    print(f"📊 学习统计 (最近{days}天)")
    print(f"━━━━━━━━━━━━━━━━━━━━━━")
    print(f"📅 有记录的天数：{total_days}")
    print(f"✅ 完成打卡：{completed_days}天")
    print(f"⏱️ 总学习时长：{total_hours:.1f}小时")
    print(f"🔥 打卡率：{completed_days/total_days*100:.0f}%" if total_days > 0 else "")
    print(f"📈 日均学习：{total_hours/total_days:.1f}小时" if total_days > 0 else "")

get_learning_stats()
EOF
```

## 高级功能

### 周报告生成

```bash
python3 <<'EOF'
from datetime import datetime, timedelta
from pathlib import Path

def generate_weekly_report():
    today = datetime.now()
    week_start = today - timedelta(days=today.weekday())
    
    report = f"""# 周报：{week_start.strftime('%Y-%m-%d')} ~ {today.strftime('%Y-%m-%d')}

## 学习概况
- 学习天数：X 天
- 总时长：X 小时
- 完成率：X%

## 完成的内容
- 

## 遇到的挑战
- 

## 下周计划
- 

---
_生成时间：{datetime.now().strftime('%Y-%m-%d %H:%M')}_
"""
    
    week_report = Path(f'memory/weekly-{week_start.strftime("%Y-%W")}.md')
    week_report.write_text(report, encoding='utf-8')
    print(f"📋 周报已生成：{week_report}")

generate_weekly_report()
EOF
```

### 学习连续性检查

```bash
python3 <<'EOF'
from datetime import datetime, timedelta
from pathlib import Path

def check_streak():
    memory_dir = Path('memory')
    today = datetime.now().date()
    streak = 0
    
    for i in range(365):  # 最多检查一年
        check_date = today - timedelta(days=i)
        log_file = memory_dir / f'{check_date.strftime("%Y-%m-%d")}.md'
        
        if log_file.exists():
            content = log_file.read_text(encoding='utf-8')
            if '✅' in content:
                streak += 1
            else:
                break
        else:
            break
    
    print(f"🔥 当前连续打卡：{streak}天")
    if streak >= 7:
        print("🌟 坚持一周了！继续保持！")
    if streak >= 30:
        print("🏆 月度成就！太棒了！")
    if streak == 0:
        print("💪 今天记得打卡哦！")

check_streak()
EOF
```

## 配置文件

### learning-project.json

```json
{
  "name": "Solana 开发学习",
  "start_date": "2026-03-11",
  "daily_goal_hours": 2,
  "weekly_goal_hours": 14,
  "topics": [
    "Rust 基础",
    "Solana 架构",
    "智能合约开发",
    "前端集成"
  ],
  "current_topic": 0,
  "notes": ""
}
```

## 命令速查

| 功能 | 命令 |
|------|------|
| 初始化项目 | `learning-tracker init` |
| 创建今日日志 | `learning-tracker checkin` |
| 完成打卡 | `learning-tracker complete` |
| 查看统计 | `learning-tracker stats` |
| 生成周报 | `learning-tracker weekly` |
| 检查连续性 | `learning-tracker streak` |

## 集成建议

### 与 Heartbeat 集成

在 `HEARTBEAT.md` 中添加：
```markdown
- [ ] 检查今日学习打卡
- [ ] 学习时长是否达标（2-4 小时）
```

### 定时提醒

使用 cron 设置学习提醒：
```bash
# 每天早上 9 点提醒学习
0 9 * * * echo "🐦 青鸟提醒：该学习了！" 
```

## 最佳实践

1. **固定时间学习** - 每天同一时间开始，养成习惯
2. **记录具体问题** - 遇到的问题详细记录，方便回顾
3. **代码自己敲** - 不要复制粘贴，手写加深记忆
4. **定期回顾** - 每周看周报，调整学习计划
5. **不要中断** - 连续性比单次时长更重要

---

_Keep learning, keep growing! 🌱_
