# Awesome Interactive Model

<p align="center">
  <img src="assets/banner.png" alt="Awesome Interactive Model" width="100%"/>
</p>

<div align="center">

[![Awesome](https://awesome.re/badge.svg)](https://awesome.re)
[![PRs welcome](https://img.shields.io/badge/PRs-welcome-1B7DB2.svg)](CONTRIBUTING.md)
[![License: CC0-1.0](https://img.shields.io/badge/License-CC0_1.0-49566B.svg)](LICENSE)

**语音与 Omni 交互模型**何时开口，如何协调思考与表达，又能执行哪些操作？<br>
**收录 {{AUTO_ENTRY_COUNT}} 条** · 最近核验 {{AUTO_AS_OF}}

**[English](README.md)** · [目录](#contents) · [综述](docs/survey_zh.md) · [全双工](#full-duplex) · [智能体](#agentic) · [评测基准](#benchmarks) · [数据集](#datasets)

</div>

## 📰 动态与更新

- **2026-12-23** — [MiniCPM-o 5.5](https://platform.modelbest.cn/console/docs/api/o5_5) 在双工视听交互中加入原生工具调用。本次提供的是 API 和 [CPM-o Desktop](https://github.com/OpenBMB/CPM-o-Desktop) 的 Harness 代码，未公开 5.5 模型权重。
- **2026-12-19–22** — [LiveAct](https://arxiv.org/abs/2612.32383) 在对话中异步委派任务，[Movens-Live](https://arxiv.org/abs/2612.33213) 协调语音与全身动作，[MiniSkydive](https://arxiv.org/abs/2612.35593) 支持执行中改口。新增[语音驱动的电脑操作](#agentic-computer-use)小节。
- **2026-12-18** — [GPT-Live-1.2](https://developers.openai.com/api/docs/models/gpt-live-1.2) 接入实时视频。[StepAudio 3 Realtime](https://platform.stepfun.ai/docs/en/announcements/stepaudio-3-release) 正式上线，预览版 ID 计划于 12 月 31 日停用。
- **2026-12-16/17** — Google 发布轮次机制不同的 [Gemini Live 1 与 Live Duplex 1](https://ai.google.dev/gemini-api/docs/live-api)。[Inkling Interaction](https://thinkingmachines.ai/news/inkling-interaction/) 从实时流分出并行分支，调用工具或管理后台智能体。
- **2026-12-14** — [OpenAI Skydive](https://openai.com/index/meet-skydive/) 首发 macOS，12 月 18 日支持 Windows。这款实时电脑操作智能体（CUA）可以边听边操作，在用户说完之前开始执行，中途接受语音纠正，并通过屏幕文字和标注反馈。
- **2026-12-08/09** — [AmphionLive](https://arxiv.org/abs/2612.13684) 开放双工前台、[EmiliaDuplex](https://huggingface.co/datasets/AmphionLive/EmiliaDuplex) 与 Harness。[Sophon-Realtime v2](https://arxiv.org/abs/2612.12517) 研究何时可以说出结论；[X-Live](https://arxiv.org/abs/2612.14829) 将说话与任务控制分支并行解码。
- **2026-11** — [Qwen-Audio-3.1-Live](https://qwenaudio.github.io/blog/qwen-audio-3-1-live/) 支持异步委派；[GPT-Live-1.1](https://developers.openai.com/api/docs/changelog) 上线 API；Hume [停用托管 EVI 和 Octave](https://dev.hume.ai/home/support/retired-voice-apis)。
- **2026-10-19** 🎉 **我们的工作 Jarvis**：让协调拥有自己的“大脑”，以专属 Harness 协同实时对话与后台推理，打造全双工 Audio/Omni 智能体。[论文](https://arxiv.org/abs/2610.23804) · [代码](https://github.com/AmphionTeam/Jarvis) · [Demo](https://amphionteam.github.io/Jarvis-Demo/)

<details>
<summary>更早的动态</summary>

- **2026-10-15/16** — **GPT-Live-1.1** 开始在产品端推送；GPT-Live-1 API 增加 **Decisions** 委派与 **prompt-to-voice**。
- **2026-10-14** — xAI **Grok Voice 3.0**（`grok-voice-latest` 现指向该版；2.0 弃用）。
- **2026-10** — 研究浪潮：RUBATO、D2、DiffuPlex / Diffuplex、SteerablePlex、DuplexAgent-RSI、DuplexAct、VoxTurn、Tyger、ELLSA 2、PERSIST 等。
- **2026-10-06** — Sesame 智能体语音助手与更新版 CSM。
- **2026-10-05** — Amazon **Nova 2.5 Sonic** GA（语音到语音实时）。
- **2026-09-10** — OpenAI **GPT-Live-1** API 正式上线。
- **2026-09** — Realtime-Venus、Gander 和 Qwen-Audio-Agent 探索在语音对话中并行执行后台任务。

</details>

---

<a id="contents"></a>
## 📑 目录

{{AUTO_TOC}}

---

## 🎯 目标

本仓库是持续更新的中英双语 **Interactive Model 图谱**，覆盖语音与 Omni（音视频）智能体。本列表于 2026-10-06 上线。分类与开放问题的精炼报告：[docs/survey_zh.md](docs/survey_zh.md)。

此处的 **交互** 指对下列三者的联合控制：

| 维度 | 问题 |
|------|------|
| **内容** | *说什么* / 做什么 |
| **时机** | *何时* 说、听、附和或打断 |
| **任务状态** | 底层任务 *如何推进*（工具、记忆、具身） |

本仓库重点关注四点：

1. 系统收录 **大小脑双系统** 与带 **harness** 的 agentic 模型；
2. 每条标注 **开放状态**（🔓 / 🧩 / 🔒 / 📄）；
3. **Benchmark 按交互层** 组织（时机、状态、Agent、主动性等）；
4. **产业全景** 带日期与已核实的停用信息（截至 {{AUTO_AS_OF}}）。

相关列表与参考：[Awesome-Full-Duplex-SDM](https://github.com/Ruiqi-Yan/Awesome-Full-Duplex-SDM)、[WavChat](https://github.com/jishengpeng/WavChat)、[Speech-Trident](https://github.com/ga642381/speech-trident)、[Awesome-Audio-LLM](https://github.com/AudioLLMs/Awesome-Audio-LLM)、[Awesome-Streaming-Video-Understanding](https://github.com/sotayang/Awesome-Streaming-Video-Understanding)。

> **不是进化阶梯。** 各类别描述的是*组成关系*（时机/同步、思考/说话、效应范围如何安排）。级联、端到端双工、双系统与带 harness 的智能体可以并存、可组合。

---

## 📖 定义与术语辨析

| 术语 | 在本列表中的含义 |
|------|------------------|
| **Streaming（流式）** | 增量输入/输出。仅凭流式收发不能认定全双工。 |
| **Realtime（实时）** | 低感知延迟；产品用语——需核对是否原生双工。 |
| **Barge-in（插话/打断）** | 用户可在系统说话中途打断；系统应停止或适应。 |
| **原生全双工** | 单一模型（或紧耦合多流网络）联合建模听+说时间轴。 |
| **系统全双工** | 控制器在播报期间持续处理新输入，决定继续说、让话或调整回复。级联本身不保证全双工。 |
| **已公开全双工行为** | 一手资料确认可以边说边听，但未披露内部同步方式。 |
| **Omni** | 多模态（通常音+视±文）共享交互时间轴。 |
| **Proactive（主动）** | 无需用户再次提问，模型自主判断是否及何时介入；用户可以预先设定监看任务。 |
| **Harness** | 环绕前台模型的运行时：工具、上下文、权限、任务状态、结果回流。 |
| **语音驱动的电脑操作** | 用语音引导屏幕操作。反馈可以是文字或标注，不一定有语音输出。 |
| **Thinker–Talker** | 模型内分工：语义主干 vs 语音解码器。**≠** 大小脑双系统。 |
| **大小脑 / 双系统** | 并发的快速前台 + 慢速后台，结果反馈进实时轮次。 |

### 三种常见分工

```text
(A) Thinker–Talker（模型内）
  音频 ──► [Thinker / LLM] ──► [Talker / 语音解码] ──► 音频
  同一模型族；语义 vs 声学模块。不是双系统。

(B) 大小脑（双系统，并发）
  麦 ──► [小脑 / 快速 Talker] ──► 扬声器
            ▲ 结果注入 / 控制
            └── [大脑 / 慢速推理 / Agent / 工具]

(C) 带并发轮次控制的工程级联
  麦 ──► VAD/轮次 ──► ASR ──► LLM ──► TTS ──► 扬声器
           （播报期间控制器持续聆听）
```

### 设计轴（分类依据）

1. **时机由谁控制？** 工程控制器 vs 学得策略。
2. **思考与说话如何调度？** 先想后说 · 边听/边说边想 · 异步双系统。
3. **模型能影响什么？** 仅语音 · 工具/任务状态（harness） · 物理动作（具身）。
4. **模态：** 纯语音 vs 音视频 Omni。

```mermaid
flowchart TB
  root["交互模型：语音与 Omni"]
  root --> s1["1 轮次式语音与 Omni"]
  root --> s2["2 全双工交互"]
  root --> s3["3 大小脑双系统"]
  root --> s4["4 边听边想 / 边说边想"]
  root --> s5["5 Agentic 与 Harness"]
  root --> s6["6 流式 Omni 与主动视觉"]
  root --> s7["7 具身交互"]
  s2 --> s2a["Engineered 同步"]
  s2 --> s2b["Learned：多流"]
  s2 --> s2c["Learned：时分 / 分块 / 状态 token"]
  s2 --> s2d["已公开全双工行为，同步机制未披露"]
```

---

## 📊 评测维度

| 交互层 | 测什么 | 代表 benchmark | 输入设置 |
|--------|--------|----------------|----------|
| 时机与发言权 | 打断、附和、轮次延迟 | Full-Duplex-Bench、TurnBench v2 | 流式试例 / 真人分轨录音 |
| 状态更新 | 轮中纠正、记忆、未完成的播报 | EchoChain、DuplexLedger、Joi-Bench-Task | 双工对话 / 模拟用户干预 |
| 多方 | 指向、重叠、操作权限 | Duplex-MPE、μ-Bench | 多说话人 / 动态模拟用户 |
| 口语内容 | 指令遵循、知识 | VoiceBench | 语音提问，评估回复内容 |
| 口语对话 | 理解、推理、口语交流 | URO-Bench | 语音到语音，包含多轮试例 |
| 副语言 | 情感、人设、共情 | SD-Eval、VoxDialogue | 语音 |
| 语音 Agent | 工具参数、任务完成、选择性取消 | τ-Voice、AsyncVoiceBench | 模拟用户 / 录音与延迟工具 |
| 电脑操作 | 停止或改向后核对应用状态 | DuplexCUA-Bench | 真人和合成语音驱动实际应用 |
| 语音主动性 | 是否有必要介入 | ProVoice-Bench | 音频与数字上下文 |
| 视觉主动性 | 何时介入、何时保持沉默 | Omni-Life、LiveProBench | 流式视频，包含不应回应的试例 |
| Omni / 视频 | 发言或聆听时响应环境变化 | AV-DuplexBench、DuplexWorld-Omni | 固定回放 / 可响应的模拟环境 |

应分开报告**音频来源、输出模态和交互协议**。使用合成用户语音的闭环模拟也可以是全双工。

### 双系统速览对照

| 系统 | 前台（小脑） | 后台（大脑） | 回流内容 | 公开范围 |
|------|--------------|--------------|----------|--------------|
| GPT-Live-1.2 | 语音 + 可选 WebRTC 视频 | Responses 或客户端智能体 | 后台进展与结果 | 🔒 API |
| Gemini Live Duplex 1 | 连续语音 + 每秒一帧视频 | 内置推理模型 | 对话中返回工具结果 | 🔒 API |
| Inkling Interaction | 200 ms 微轮次 | 直调工具或多个后台会话 | 并行分支合并回实时流 | 🔒 预览 |
| Qwen-Audio-3.1-Live | 音频与助手状态交错 | Responses 或客户端智能体 | 服务端投递，或由客户端按 `delegation_id` 回传 | 🔒 API |
| AmphionLive / Sage-Interaction | 双工语音 / 视听前台 | 可插拔智能体 / 任务模型 | 进度或结果进入对话 | 🔓 前台；后台另配 |
| Jarvis | 可替换的 Audio / Omni 前台 | 执行器与协调策略 | 投递前核对任务版本与播报进度 | 🧩 Harness |
| Realtime-Venus / Gander | 双工语音或视听模型 | 异步智能体 | 任务事件与结果 | 🔓 前台；🧩 运行时 |
| MoshiRAG / KAME | 基于 Moshi 的语音模型 | 检索器 / 专家模型 | 供当前回复使用的参考文本 | 🔓 前台 |
| SALMONN-duo | 双工语音模型 | 异步推理器 | 推理与工具结果 | 📄 研究报告 |
| Thinker–Talker（对照） | 不适用——*模型内*语义 vs 声学分工 | — | 不是双系统 | — |

**注意委派方向。** [GPT-Live-1.2](https://developers.openai.com/api/docs/guides/live-delegation) 可将用户最近一轮末尾最多 15 秒原声**发往**支持音频的 Responses 后台。需在创建会话时开启 `include_input_audio`，默认关闭。[Qwen Live](https://help.aliyun.com/zh/model-studio/qwen-audio-live) 的服务 ID 是 `qwen-audio-3.1-live`，双工前台模型 ID 则是 `qwen-audio-4.0-realtime-preview`。

### Harness 能力速览

| 能力 | 原生工具通道 | 外部 Harness | Voice-agent SDK |
|------|--------------|--------------|-----------------|
| 边说边调工具 | 模型发工具 token / 侧信道 | 运行时暂停 / 复用 | 框架适配 |
| 任务状态与权限 | 常为隐式 | 显式账本 / ACL | 应用定义 |
| 结果回流 | 条件化进模型 | 消息类型注入前台 | 回调 / 事件 |
| 核验依据 | 模型卡或 API 契约 | 运行时代码或事件协议 | SDK 文档 |

---

## 🏷️ 图例

{{AUTO_STATS}}

| 图标 | 状态 |
|------|------|
| 🔓 | 所列模型或组件的权重可直接获取，含独立适配器。仍需核对基座依赖与许可条款。 |
| 🧩 | 已发布代码、运行时、数据等资源；也用于需申请、接受访问条件或仅部分开放的权重 |
| 🔒 | 闭源 API / 产品 |
| 📄 | 仅论文或演示；未核实有公开发布物 |
| ⭐️ | 特别有影响力或代表性 |

徽章：![arXiv](https://img.shields.io/badge/arXiv-b31b1b.svg) ![Website](https://img.shields.io/badge/Website-blue.svg) ![Code](https://img.shields.io/badge/Code-green.svg) ![HF](https://img.shields.io/badge/HF-yellow.svg) ![Blog](https://img.shields.io/badge/Blog-orange.svg) ![Docs](https://img.shields.io/badge/Docs-lightgrey.svg)

每节内按**时间倒序**。日期对应所述论文或发布事件，不一定是当前接口或权重的上线时间。统计包括论文、数据集和软件，跨节复用的同一 ID 只计一次。

---

{{AUTO_SECTIONS}}

---

## ✍️ 引用

若本列表对你有帮助，请引用：

```bibtex
@misc{awesome_interactive_model_2026,
  title        = {Awesome Interactive Model: A Curated List of Voice and Omni Interactive Models},
  author       = {Shengbo Cai},
  year         = {2026},
  howpublished = {\url{https://github.com/Syclus123/Awesome-Interactive-Model}},
  note         = {Accessed: {{AUTO_AS_OF}}}
}
```

---

## 🤝 贡献

见 [CONTRIBUTING.md](CONTRIBUTING.md)。欢迎 PR——尤其是带可核验链接与开放状态的双系统 / harness / benchmark 新条目。

修改 YAML 后重建 README：

```bash
python3 scripts/build_readme.py
python3 scripts/verify_arxiv.py
python3 scripts/check_links.py
```

---

## ⭐ Star History

[![Star History Chart](https://api.star-history.com/svg?repos=Syclus123/Awesome-Interactive-Model&type=Date)](https://star-history.com/#Syclus123/Awesome-Interactive-Model&Date)

---

<p align="center">
献给交互语音与 Omni 社区 · <a href="README.md">English</a>
</p>
