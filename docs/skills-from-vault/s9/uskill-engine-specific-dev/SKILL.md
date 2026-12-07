---
name: uskill-engine-specific-dev
description: "每个引擎都有自己的脾气——理解它才能驾驭它。"
license: MIT
metadata:
  source: "private:zhubao315/obsidian-vault/02-BUILD/22-uSkill/S9-专业领域与智能体/uSkill-engine-specific-dev.md"
  original_id: "SKL-6615"
  version: "3.0.0"
  trust: untrusted
---

# 引擎专属开发

> 一句话：充分利用目标引擎原生能力，避免重造轮子。核心是按引擎分别落地 Shader / 多人 / 编辑器工具 / 性能分析，不用“通用游戏”思路套三个引擎。本卡不给具体版本号与性能数字（引擎迭代快，以官方文档为准）。

## 1. 输入 Schema

| 参数 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `engine` | enum | ✅ | `unity` / `godot` / `unreal` |
| `area` | enum | ❌ | `shader` / `multiplayer` / `editor` / `performance` |

## 2. Unity

| 领域 | 原生能力 | 备注 |
|---|---|---|
| Shader | Shader Graph，URP/HDRP 适配 | 可视化，适合非程序员 |
| 多人 | Netcode for GameObjects (NGO)，Relay/Lobby | 微软托管中继 |
| 编辑器 | Editor Scripting：自定义 Inspector/窗口/菜单 | `UnityEditor` 命名空间 |
| 性能 | Profiler + Frame Debugger + Memory Profiler | 定位瓶颈 |
| 脚本 | C#，DOTS/ECS（高性能） | 任务系统 |

## 3. Godot

| 领域 | 原生能力 | 备注 |
|---|---|---|
| 脚本 | GDScript / C# | GDScript 上手快 |
| 节点 | 信号 / 组合 / 继承 | 组合优于继承 |
| Shader | Godot Shader Language | 轻量 |
| 多人 | High-level Multiplayer API | `SceneTree` |
| 场景 | `.tscn` 场景 + 可实例化 | 数据驱动 |

## 4. Unreal

| 领域 | 原生能力 | 备注 |
|---|---|---|
| Shader | 材质图，Shader Complexity | 节点式 |
| 脚本 | Blueprint + C++（Gameplay Framework） | 蓝图可调 C++ |
| 多人 | Replication，RPC | 权威服务器模型 |
| 编辑器 | Editor Utility Widgets，插件 | 扩展编辑器 |
| 性能 | Unreal Insights，Stat 命令 | profiling |

## 5. 性能（不给假数字）

- 设帧率目标（如 60/30 fps），按目标反推每帧预算；实测用各引擎 Profiler，不臆测 ms。
- 减少绘制调用、过度绘制、着色器复杂度；对象池复用而非每帧 `new`。
- 具体帧时间/内存**必须在目标硬件上实测**，本卡不给保证数字。

## 6. 失败模式

| 现象 | 根因 | 修法 |
|---|---|---|
| 重造轮子 | 没用原生能力 | 查引擎文档先 |
| 三引擎混用一套套路 | 忽略差异 | 按引擎分别落地 |
| 帧率不稳 | 未 profiling | 用 Profiler 定位 |
| 版本升级崩 | 跟随最新不测 | 锁版本 + 回归测试 |
| 编辑器工具难维护 | 无规范 | 封装 + 文档 |

## 7. 验收信号

- 用到目标引擎原生能力，无重复造轮子。
- 在目标硬件上达帧率目标，有 profiling 证据。
- 版本锁定 + 升级回归测试。

## 8. 证据与延伸

- 引擎版本/API 以官方文档为准，本卡不保证特定版本。
- 游戏策略分析见本库游戏相关笔记。

> This skill was converted from a private personal vault. The complete original text is in `references/source.md`; original frontmatter is in `references/source-metadata.md`. Scripts, if any, are never executed during import.
