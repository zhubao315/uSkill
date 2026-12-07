---
name: uskill-creative-6d8cb4
description: "让长曝光变成可执行的行动，而非停留在想法。"
license: MIT
metadata:
  source: "private:zhubao315/obsidian-vault/02-BUILD/22-uSkill/S3-产品设计与创意/uSkill-creative-长曝光.md"
  original_id: "SKL-6999"
  version: "3.0.0"
  trust: untrusted
---

# 长曝光

> 一句话：长曝 = 「用时间换质感」——把流动的东西抹成雾、把移动的光拉成线。前提是三脚架、ND 滤镜和一次正确的曝光计算。

## 1. 快门效果对照

| 快门 | 效果 | 题材 |
|---|---|---|
| 1/2–1 s | 水流开始拉丝 | 溪流 |
| 2–8 s | 瀑布成绸缎 | 瀑布、海浪 |
| 8–30 s | 云流动、车轨成线 | 城市、海岸 |
| 30 s–5 min | 云层拉成条带 | 风光、建筑 |
| 10–60 min | 星轨成弧 | 星空 |

## 2. ND 档位计算

`新快门 = 原快门 × 2^档数`

| 场景 | 原快门 | ND | 结果 |
|---|---|---|---|
| 白天瀑布 | 1/125 | ND1000（10 档） | 8 s |
| 正午海岸 | 1/500 | ND1000 | 2 s |
| 日落云层 | 1/60 | ND64（6 档） | 1 s |
| 城市车轨 | 1/30 | ND8（3 档） | 1/4 s（不够，需等天黑） |

白天长曝必须 ND1000；ND64 只够黄昏。

## 3. 拍摄流程

1. 上脚架，关防抖，开 2s 延时/快门线。
2. 光圈 f/8–f/11（衍射前），ISO 100。
3. 先不装 ND，测光得到基础快门。
4. 装 ND，按 2^档数换算快门，或让相机自动测（部分机型支持）。
5. 拍一张看直方图，右端不溢出；不够长就加档。
6. 开长曝降噪（暗场），时间翻倍但热噪点少。

## 4. 超过 30 秒：B 门

- 相机快门上限通常 30s，更长用 B 门（Bulb）。
- 需要快门线/定时器；手动计时误差 ±0.5s。
- 堆栈替代：单张 30s × N 张，后期「变亮/平均值」合成，噪点更低。

## 5. 星轨

- 单张法：30s × 60–120 张，间隔 1s，后期堆栈「变亮」。
- 长曝法：单张 20–60 min，热噪点明显，需暗场。
- 总时长：15 min 出短弧，1 h 出明显弧线，3 h 出同心圆。
- 对焦无限远，光圈 f/2.8–f/4，ISO 800–1600。

## 6. 失败模式

| 现象 | 根因 | 修法 |
|---|---|---|
| 全白 | ND 不够 / 快门算错 | 按 2^档数重算 |
| 轻微糊 | 脚架不稳/未关防抖 | 挂重物，关防抖 |
| 云成块状 | 快门不够长 | 加到 60s 以上 |
| 星轨断线 | 间隔太长 | 间隔 ≤ 1s |
| 热噪点多 | 未开暗场 | 开长曝降噪或堆栈 |
| 边缘发暗 | ND 叠加暗角 | 单滤镜 + 收光圈 |

## 7. 验收信号

- 100% 放大：静止元素锐利，流动元素平滑无断裂。
- 直方图无溢出，暗部噪点可接受。
- 单场景 3 档快门（2s/8s/30s）各出 1 张可用。

## 8. 相关

- 稳定与滤镜：[[uSkill-creative-三脚架选择]]、[[uSkill-creative-滤镜系统]]
- 夜景与曝光：[[uSkill-creative-夜景摄影]]、[[uSkill-creative-曝光调整]]
- 风光流程：[[uSkill-creative-风光摄影]]

> This skill was converted from a private personal vault. The complete original text is in `references/source.md`; original frontmatter is in `references/source-metadata.md`. Scripts, if any, are never executed during import.
