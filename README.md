# 📚 Learning Tracker - 学习追踪器

记录学习进度、每日打卡、学习时长和目标完成情况的工具。

## ✨ 功能

- 📅 **每日打卡** - 创建/更新每日学习日志
- ⏱️ **时长统计** - 追踪学习时间和连续性
- 🎯 **目标管理** - 设置和追踪学习目标
- 📊 **进度报告** - 生成周/月学习报告
- 🔥 **连续打卡** - 保持学习动力

## 🚀 快速开始

### 安装

```bash
# 克隆或复制 skill 到你的 skills 目录
cp -r learning-tracker ~/.openclaw/workspace/skills/
```

### 初始化项目

```bash
python3 ~/.openclaw/workspace/skills/learning-tracker/lib/tracker.py init "Solana 开发学习" 2
```

### 每日使用

```bash
# 创建今日日志
python3 ~/.openclaw/workspace/skills/learning-tracker/lib/tracker.py checkin

# 完成打卡（记录学习时长）
python3 ~/.openclaw/workspace/skills/learning-tracker/lib/tracker.py complete 3

# 查看统计
python3 ~/.openclaw/workspace/skills/learning-tracker/lib/tracker.py stats

# 检查连续性
python3 ~/.openclaw/workspace/skills/learning-tracker/lib/tracker.py streak

# 生成周报
python3 ~/.openclaw/workspace/skills/learning-tracker/lib/tracker.py weekly
```

## 📖 命令参考

| 命令 | 说明 | 示例 |
|------|------|------|
| `init [name] [hours]` | 初始化学习项目 | `init "Rust 学习" 2` |
| `checkin [date]` | 创建日志 | `checkin` 或 `checkin 2026-03-11` |
| `complete [hours]` | 完成打卡 | `complete 3` |
| `stats [days]` | 查看统计 | `stats 7` 或 `stats 30` |
| `streak` | 检查连续打卡 | `streak` |
| `weekly` | 生成周报 | `weekly` |
| `help` | 显示帮助 | `help` |

## 📁 文件结构

```
learning-tracker/
├── SKILL.md          # OpenClaw skill 定义
├── README.md         # 使用说明
├── lib/
│   └── tracker.py    # 主程序
└── references/       # 参考文档（可选）
```

## 🔧 配置

项目配置保存在 `~/.openclaw/workspace/learning-project.json`:

```json
{
  "name": "Solana 开发学习",
  "start_date": "2026-03-11",
  "daily_goal_hours": 2,
  "weekly_goal_hours": 14,
  "topics": ["Rust 基础", "Solana 架构", "智能合约", "前端集成"],
  "current_topic": 0,
  "total_hours": 0,
  "total_days": 0
}
```

## 📝 日志格式

每日日志保存在 `~/.openclaw/workspace/memory/YYYY-MM-DD.md`:

```markdown
# 2026-03-11 学习记录

## Solana 开发学习

### 今日目标
- [ ] 完成 Rust 基础章节

### 学习内容
- [ ] 阅读官方文档
- [ ] 观看教程视频

### 代码练习
- [ ] 完成练习题

### 遇到的问题 & 解决
- 

### 学习时长
- 开始时间：09:00
- 结束时间：12:00
- 总计：3 小时

### 明日计划
- 继续智能合约部分

---
_打卡完成 ✅_
```

## 💡 最佳实践

1. **固定时间学习** - 每天同一时间开始，养成习惯
2. **记录具体问题** - 遇到的问题详细记录，方便回顾
3. **代码自己敲** - 不要复制粘贴，手写加深记忆
4. **定期回顾** - 每周看周报，调整学习计划
5. **不要中断** - 连续性比单次时长更重要

## 🔗 集成

### OpenClaw Heartbeat

在 `HEARTBEAT.md` 中添加：
```markdown
- [ ] 检查今日学习打卡
- [ ] 学习时长是否达标（2-4 小时）
```

### 定时提醒

使用 cron 设置学习提醒：
```bash
# 每天早上 9 点提醒
0 9 * * * echo "🐦 青鸟提醒：该学习了！"
```

## 📊 示例输出

### 统计输出
```
📊 学习统计 (最近 7 天)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━
✅ 2026-03-05  2.5h
✅ 2026-03-06  3h
✅ 2026-03-07  2h
⭕ 2026-03-08  --
✅ 2026-03-09  4h
✅ 2026-03-10  2.5h
✅ 2026-03-11  3h
━━━━━━━━━━━━━━━━━━━━━━━━━━━━
📅 有记录的天数：7
✅ 完成打卡：6 天
⏱️ 总学习时长：17.0 小时
🔥 打卡率：86%
📈 日均学习：2.4 小时
```

### 连续性检查
```
🔥 当前连续打卡：5 天
🌟 坚持一周了！继续保持！
```

## 🤝 贡献

欢迎提交 Issue 和 Pull Request！

## 📄 许可证

MIT License

---

_Keep learning, keep growing! 🌱_
