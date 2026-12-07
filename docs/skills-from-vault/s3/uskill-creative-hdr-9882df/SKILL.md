---
name: uskill-creative-hdr-9882df
description: "让HDR高动态范围变成可执行的行动，而非停留在想法。"
license: MIT
metadata:
  source: "private:zhubao315/obsidian-vault/02-BUILD/22-uSkill/S3-产品设计与创意/uSkill-creative-hdr高动态范围.md"
  original_id: "SKL-6966"
  version: "3.0.0"
  trust: untrusted
---

# HDR高动态范围

> 一句话：HDR 解决的是「光比超过传感器动态范围」——只在光比 > 8 档时才需要，否则单张 RAW 反而更自然。要分清「真 HDR」与「风格化 HDR」。

## 1. 动态范围是什么

- 动态范围 = 最亮可用细节 / 最暗可用细节，单位是档（EV）。
- 现代全画幅：13–14 档；APS-C：12–13 档；手机：10–11 档；印刷可打印：约 5 档。
- 真实世界：雪地日光 15 档；室内+窗外 12 档；夜景灯光 16 档。

光比 > 动态范围时，两头必然牺牲。

## 2. 何时需要 HDR

| 场景 | 光比 | 需要？ |
|---|---|---|
| 阴天风光 | 4–6 | 否 |
| 晴天风光（天+地） | 8–10 | 视情况 |
| 室内 + 窗外 | 10–14 | ✅ |
| 夜景 + 灯牌 | 12–16 | ✅ |
| 人像室内 | 6–8 | 否，用单灯补光 |

## 3. 包围曝光参数

| 张数 | 步进 | 覆盖 |
|---|---|---|
| 3 | ±2 EV | 4 档 |
| 5 | ±2 EV | 8 档细 |
| 7 | ±3 EV | 12 档 |

前提：三脚架 + 固定白平衡 + 连拍 + 静止场景。详见 [[uSkill-creative-包围曝光]]。

## 4. 合并的两种哲学

**真 HDR（输出 HDR 文件）**
- 输出格式：32-bit TIFF / Radiance HDR / EXR。
- 输出媒介必须支持 HDR：HDR 显示器、HDR 视频、HDR 打印。
- 保留更大光比，后续可做色调映射。

**色调映射（输出普通 JPEG/TIFF）**
- 把 14 档压到 5 档可打印，同时保留两端细节。
- 关键是「不出光晕、不出灰蒙」。

## 5. 色调映射参数（避免「HDR 味」）

| 现象 | 参数原因 | 调整 |
|---|---|---|
| 光晕（亮边/暗边） | 局部对比过强 | 降 local contrast / radius |
| 灰蒙 | 全局对比不足 | 提 contrast + saturation 少量 |
| 皮肤过橙 | 饱和过度 | 降 saturation，蒙版肤色 |
| 细节糊 | 过度降噪/锐化顺序 | 降噪 → 合并 → 锐化 |
| 白点发飘 | 白场未锁定 | 合并前锁白点 |

不超过 10 分钟调不出「不夸张」就直接放弃合并。

## 6. 替代方案：单张 + 打光

- 室内 + 窗外：开灯 / 闪光灯 / 柔光箱补暗部，光比压到 5 档以内。
- 单张 RAW 曝光保高光，暗部后期拉回 2–3 档。
- 视频里不要做 HDR 合成，改用 ND + 恒定打光。

## 7. 失败模式

| 现象 | 根因 | 修法 |
|---|---|---|
| 光晕 | 过度合并 | 降局部对比，用蒙版 |
| 灰蒙 | 多张不一致 | 固定白平衡 + ISO + 光圈 |
| 鬼影 | 场景有动 | 去鬼影，或单张 |
| 看起来像假的 | 风格化 HDR 过量 | 收敛到「刚好能看清」 |
| 人像怪 | 人像 HDR | 人像不做 HDR |
| 输出设备不支持 | 真 HDR 格式 | 色调映射输出 sRGB |

## 8. 验收信号

- 两端细节同时可见，无光晕、无灰蒙、无鬼影。
- 输出媒介与格式匹配（网页 sRGB 色调映射）。
- 判断标准：不专门说，看不出这是 HDR 合成。

## 9. 相关

- 包围与合并：[[uSkill-creative-包围曝光]]、[[uSkill-creative-锐化降噪]]
- 滤镜与光比：[[uSkill-creative-滤镜系统]]、[[uSkill-creative-长曝光]]
- 风光与夜景：[[uSkill-creative-风光摄影]]、[[uSkill-creative-夜景摄影]]

> This skill was converted from a private personal vault. The complete original text is in `references/source.md`; original frontmatter is in `references/source-metadata.md`. Scripts, if any, are never executed during import.
