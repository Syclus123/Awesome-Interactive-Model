# Awesome Interactive Model

<p align="center">
  <img src="assets/banner.png" alt="Awesome Interactive Model" width="100%"/>
</p>

<div align="center">

[![Awesome](https://awesome.re/badge.svg)](https://awesome.re)
[![PRs welcome](https://img.shields.io/badge/PRs-welcome-1B7DB2.svg)](CONTRIBUTING.md)
[![License: CC0-1.0](https://img.shields.io/badge/License-CC0_1.0-49566B.svg)](LICENSE)

**语音与 Omni 交互模型**何时开口，如何协调思考与表达，又能执行哪些操作？<br>
**收录 601 条** · 最近核验 2026-12-25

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

- 📚 [综述与立场文章](#surveys)
  - [口语与语音大模型综述](#surveys-spoken)
  - [全双工与轮次综述](#surveys-duplex)
  - [Omni、流式与主动智能体综述](#surveys-omni-stream)
  - [立场与观点文章](#positions)
  - [重要博客与发布公告](#blogs)
  - [教程与入门](#tutorials)
  - [相关 Awesome 列表](#related-lists)
- 🎙️ [1. 轮次式语音与 Omni 大模型](#turn-based)
  - [语音语言建模基础](#early-speech-lm)
  - [端到端口语对话模型](#e2e-speech-dialogue)
  - [带语音生成的 Omni 模型](#omni-generation)
- 🔄 [2. 全双工交互模型](#full-duplex)
  - [2.1 Engineered 同步（控制器 / 级联）](#duplex-engineered)
  - [2.2 Learned 同步：多流 / 双通道](#duplex-multistream)
  - [2.3 Learned 同步：时分复用 / 分块 / 状态 Token](#duplex-tdm)
  - [2.4 已公开全双工行为（同步机制未披露）](#duplex-documented)
- 🧠 [3. 大小脑双系统](#dual-system)
  - [3.1 概念与研究方案](#dual-concepts)
  - [3.2 已发布权重或代码的双系统](#dual-open)
  - [3.3 快慢级联与投机交接](#dual-cascade)
  - [3.4 闭源双系统产品](#dual-closed)
- 💭 [4. 边听边想 / 边说边想](#think-while)
- 🛠️ [5. Agentic 交互模型与 Harness](#agentic)
  - [5.1 原生工具 / RAG / 动作通道](#agentic-native)
  - [5.2 交互 Harness 与运行时](#agentic-harness)
  - [5.3 语音 Agent 框架与 SDK](#agentic-frameworks)
  - [5.4 交互智能体的记忆](#agentic-memory)
  - [5.5 语音驱动的电脑操作](#agentic-computer-use)
- 👁️ [6. 流式 Omni 与主动视觉交互](#streaming-omni)
  - [6.1 流式 / 双工 Omni 助手](#streaming-omni-assistants)
  - [6.2 视觉回应时机与主动解说](#when-to-speak)
  - [6.3 提问触发的流式视频问答](#streaming-video-qa)
- 🤖 [7. 具身交互](#embodied)
  - [7.1 全双工具身模型](#embodied-duplex)
  - [7.2 分层与快慢机器人控制](#embodied-dual-vla)
  - [7.3 执行中打断与语言纠正](#embodied-interjections)
  - [7.4 语音指令驱动的动作](#embodied-instruction)
- 🔬 [8. 横切技术主题](#cross-cutting)
  - [8.1 轮次、Backchannel 与打断](#turn-taking-methods)
  - [8.2 交互对齐与强化学习](#duplex-alignment)
  - [8.3 表达、共情与人设控制](#expressive)
  - [8.4 同声传译（流式 S2ST）](#simul-s2st)
  - [8.5 多方交互](#multiparty)
  - [8.6 低延迟解码与系统](#low-latency)
- 🏢 [产业全景](#industry)
  - [OpenAI](#industry-openai)
  - [Google DeepMind](#industry-google)
  - [阿里 / 通义千问](#industry-alibaba)
  - [字节跳动 / Seed](#industry-bytedance)
  - [其他厂商](#industry-others)
- 📊 [评测基准](#benchmarks)
  - [时机与发言权](#bench-timing)
  - [状态更新与恢复](#bench-state)
  - [多方](#bench-multiparty)
  - [口语内容质量](#bench-content)
  - [副语言、共情与角色扮演](#bench-paraling)
  - [语音 Agent 与工具调用](#bench-agent)
  - [主动性](#bench-proactive)
  - [Omni 与流式视频](#bench-omni)
  - [Arena 与排行榜](#bench-leaderboards)
  - [评测方法论](#bench-method)
- 💾 [数据集](#datasets)
  - [真实语音与对话语料](#data-real)
  - [合成双工与 S2S 数据](#data-synthetic)
  - [数据处理管线](#data-pipelines)
- 🧱 [底层组件（边界区）](#building-blocks)
  - [语音 Tokenizer 与 Codec](#bb-codec)
  - [流式 TTS](#bb-tts)
  - [流式 ASR](#bb-asr)
  - [VAD 与轮次检测](#bb-vad)
  - [回声消除与说话人分离](#bb-aec)
  - [推理服务与传输](#bb-serving)
  - [音频理解（语音→文本）](#bb-audio-understanding)
  - [托管 Voice Agent 平台](#bb-platforms)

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
4. **产业全景** 带日期与已核实的停用信息（截至 2026-12-25）。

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

<strong>收录 601 条</strong>（🔓 开放权重：174，🧩 代码 / 数据 / 受限开放：203，🔒 闭源 API / 产品：89，📄 仅论文 / 演示：135）。最近一次资料核验：2026-12-25。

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

[im-web]: https://img.shields.io/badge/Website--Link-blue.svg
[im-code]: https://img.shields.io/badge/Code--GitHub-green.svg
[im-source]: https://img.shields.io/badge/Code--Link-green.svg
[im-hf]: https://img.shields.io/badge/HF--Model-yellow.svg
[im-dataset]: https://img.shields.io/badge/HF--Dataset-yellow.svg
[im-blog]: https://img.shields.io/badge/Blog--Link-orange.svg
[im-docs]: https://img.shields.io/badge/Docs--Link-lightgrey.svg
[im-data]: https://img.shields.io/badge/Data--Link-9b59b6.svg

<a id="surveys"></a>
## 📚 综述与立场文章

覆盖口语对话、全双工语音语言模型、Omni 模型、流式视频与交互式智能体的综述、分类与立场文章。

<a id="surveys-spoken"></a>
### 口语与语音大模型综述

- **[2026-11]** **Auditory Agency** - Voice Agents: From Auditory Intelligence to Auditory Agency. [![arXiv-2611.29465](https://img.shields.io/badge/arXiv--2611.29465-b31b1b.svg)](https://arxiv.org/abs/2611.29465) 📄
  - _从流式语音和发言权控制延伸到记忆、工具执行与具身交互，讨论智能体何时可以采取行动、出错后如何恢复。_
- **[2026-05]** **AudioReasoning** - A Survey of Audio Reasoning in Multimodal Foundation Models. [![arXiv-2605.21008](https://img.shields.io/badge/arXiv--2605.21008-b31b1b.svg)](https://arxiv.org/abs/2605.21008) 📄
  - _超越纯转写问答的音频推理综述。_
- **[2025-04] [TMLR 2025]** **SLM Landscape** - On The Landscape of Spoken Language Models: A Comprehensive Survey. [![arXiv-2504.08528](https://img.shields.io/badge/arXiv--2504.08528-b31b1b.svg)](https://arxiv.org/abs/2504.08528) [![Website-Link][im-web]](https://openreview.net/forum?id=BvxaP3sVbA) 📄
  - _对比纯语音语言模型、语音与文本联合模型，以及接入语音编码器的文本语言模型。_
- **[2025-02]** **LLM-Meets-Speech** - When Large Language Models Meet Speech: A Survey on Integration Approaches. [![arXiv-2502.19548](https://img.shields.io/badge/arXiv--2502.19548-b31b1b.svg)](https://arxiv.org/abs/2502.19548) 📄
  - _综述大模型与语音理解/生成的融合路径。_
- [⭐️] **[2024-11]** **WavChat** - WavChat: A Survey of Spoken Dialogue Models. [![arXiv-2411.13577](https://img.shields.io/badge/arXiv--2411.13577-b31b1b.svg)](https://arxiv.org/abs/2411.13577) [![Code-GitHub][im-code]](https://github.com/jishengpeng/WavChat) 🧩
  - _对比级联与端到端口语对话模型，涵盖流式处理、双工交互、训练数据与评测。_
- **[2024-10] [ACL 2025]** **SpeechLM Survey** - Recent Advances in Speech Language Models: A Survey. [![arXiv-2410.03751](https://img.shields.io/badge/arXiv--2410.03751-b31b1b.svg)](https://arxiv.org/abs/2410.03751) [![Website-Link][im-web]](https://aclanthology.org/2025.acl-long.682/) [![Code-GitHub][im-code]](https://github.com/dreamtheater123/Awesome-SpeechLM-Survey) 🧩
  - _综述语音分词器、语言模型和声码器，以及端到端语音交互系统的训练与评测。_
- **[2024-10] [IEEE Journal of Selected Topics in Signal Processing]** **SpeechLLM Survey** - A Survey on Speech Large Language Models for Understanding. [![arXiv-2410.18908](https://img.shields.io/badge/arXiv--2410.18908-b31b1b.svg)](https://arxiv.org/abs/2410.18908) [![Website-Link][im-web]](https://doi.org/10.1109/JSTSP.2025.3640535) 📄
  - _从特征提取、跨模态信息融合和大模型推理三个阶段梳理语音理解方法。_
- **[2024-02]** **AudioLM-Survey** - Towards audio language modeling -- an overview. [![arXiv-2402.13236](https://img.shields.io/badge/arXiv--2402.13236-b31b1b.svg)](https://arxiv.org/abs/2402.13236) 📄
  - _AudioLM 时代早期综述，可作历史背景。_
- **[2023-08]** **Sparks-LAM** - Sparks of Large Audio Models: A Survey and Outlook. [![arXiv-2308.12792](https://img.shields.io/badge/arXiv--2308.12792-b31b1b.svg)](https://arxiv.org/abs/2308.12792) 📄
  - _AudioLM 之后早期的大音频模型综述与展望。_

<a id="surveys-duplex"></a>
### 全双工与轮次综述

- **[2026-11]** **Auditory Agency** - Voice Agents: From Auditory Intelligence to Auditory Agency. [![arXiv-2611.29465](https://img.shields.io/badge/arXiv--2611.29465-b31b1b.svg)](https://arxiv.org/abs/2611.29465) 📄
  - _从流式语音和发言权控制延伸到记忆、工具执行与具身交互，讨论智能体何时可以采取行动、出错后如何恢复。_
- **[2026-09]** **RTVA-Eval** - Evaluating Real-Time Voice Agents: A Survey from Component Quality to Grounded Outcomes. [![arXiv-2609.30798](https://img.shields.io/badge/arXiv--2609.30798-b31b1b.svg)](https://arxiv.org/abs/2609.30798) [![Code-GitHub][im-code]](https://github.com/shivamnegi92/voice-agent-eval-corpus) [![Data-Link][im-data]](https://github.com/shivamnegi92/voice-agent-eval-corpus/releases/tag/v1.2.0) 🧩
  - _覆盖时机、恢复、多方行为及可验证的任务结果。11 月发布的 v1.2.0 包含标注文献库、报告模板与校验器。_
- **[2026-06] [EMNLP 2026 (Main)]** **DuplexSurvey** - A Survey of Full-Duplex Spoken Dialogue Systems: Architectural Hierarchy, Interaction Ontology, and Decision State Machine. [![arXiv-2606.19453](https://img.shields.io/badge/arXiv--2606.19453-b31b1b.svg)](https://arxiv.org/abs/2606.19453) [![Website-Link][im-web]](https://aclanthology.org/2026.emnlp-main.1126/) [![Code-GitHub][im-code]](https://github.com/MM-Speech/DuplexSurvey) 🧩
  - _区分架构能力与实测双工行为。EMNLP 发表版题为《Speaking While Listening: A Survey and Empirical Audit of Full-Duplex Spoken Dialogue Systems》，与预印本题名不同。_
- **[2026-04]** **HumDial-FDBench** - Full-Duplex Interaction in Spoken Dialogue Systems: A Comprehensive Study from the ICASSP 2026 HumDial Challenge. [![arXiv-2604.21406](https://img.shields.io/badge/arXiv--2604.21406-b31b1b.svg)](https://arxiv.org/abs/2604.21406) [![Data-Link][im-data]](https://huggingface.co/datasets/ASLP-lab/HumDial-FDBench) 🧩
  - _ICASSP 2026 HumDial 全双工赛道采用真人双通道录音，在八种场景下评测打断与拒识。_
- **[2026-01] [ICASSP 2026]** **HumDial** - The ICASSP 2026 HumDial Challenge: Benchmarking Human-like Spoken Dialogue Systems in the LLM Era. [![arXiv-2601.05564](https://img.shields.io/badge/arXiv--2601.05564-b31b1b.svg)](https://arxiv.org/abs/2601.05564) [![Website-Link][im-web]](https://aslp-lab.github.io/HumDial-Challenge/) [![Code-GitHub][im-code]](https://github.com/ASLP-lab/Hum-Dial) 🧩
  - _介绍情感智能与全双工交互两个赛道的任务、数据与比赛结果。_
- [⭐️] **[2025-09]** **FD-SLM Survey** - From Turn-Taking to Synchronous Dialogue: A Survey of Full-Duplex Spoken Language Models. [![arXiv-2509.14515](https://img.shields.io/badge/arXiv--2509.14515-b31b1b.svg)](https://arxiv.org/abs/2509.14515) [![Code-GitHub][im-code]](https://github.com/elpsykongloo/FD-SLMs) 🧩
  - _对比显式设计与端到端学习的同步机制，配套仓库收录全双工模型、数据集与评测基准。_
- **[2025-05] [IWSDS 2025]** **TurnTaking-Survey** - A Survey of Recent Advances on Turn-taking Modeling in Spoken Dialogue Systems. [![Website-Link][im-web]](https://aclanthology.org/2025.iwsds-1.27/) 📄
  - _梳理话轮转换建模方法及语料库，指出系统间缺乏统一的对比基准。_
- **[2021-05] [Computer Speech & Language]** **Skantze Review** - Turn-taking in conversational systems and human-robot interaction: a review. [![Website-Link][im-web]](https://doi.org/10.1016/j.csl.2020.101178) 📄
  - _Computer Speech & Language 经典轮次综述，覆盖线索、EOT、打断与 HRI。_

<a id="surveys-omni-stream"></a>
### Omni、流式与主动智能体综述

- **[2026-06]** **Online Interactors / Awesome-Streaming-Video-Understanding** - Towards Online Interactors: A Comprehensive Survey on Streaming Video Understanding. [![Website-Link][im-web]](https://sotayang.github.io/Streaming_Video_Understanding_Survey.pdf) [![Code-GitHub][im-code]](https://github.com/sotayang/Awesome-Streaming-Video-Understanding) 🧩
  - _预印本综述对比两类流式视频模型：主动判断何时回应，以及在长视频流中按需回答问题。_
- **[2026-03] [Findings of ACL 2026]** **Streaming-LLM** - From Static Inference to Dynamic Interaction: A Survey of Streaming Large Language Models. [![arXiv-2603.04592](https://img.shields.io/badge/arXiv--2603.04592-b31b1b.svg)](https://arxiv.org/abs/2603.04592) [![Website-Link][im-web]](https://aclanthology.org/2026.findings-acl.498/) [![Code-GitHub][im-code]](https://github.com/EIT-NLP/Awesome-Streaming-LLMs) 🧩
  - _按仅流式输出、顺序流式处理、并发输入输出三种方式，梳理文本、语音和视频大模型。_
- **[2025-05]** **UMM Survey** - Unified Multimodal Understanding and Generation Models: Advances, Challenges, and Opportunities. [![arXiv-2505.02567](https://img.shields.io/badge/arXiv--2505.02567-b31b1b.svg)](https://arxiv.org/abs/2505.02567) 📄
  - _统一多模态模型架构与训练方案综述。_
- **[2025-05] [EMNLP 2025]** **LALM-Eval** - Towards Holistic Evaluation of Large Audio-Language Models: A Comprehensive Survey. [![arXiv-2505.15957](https://img.shields.io/badge/arXiv--2505.15957-b31b1b.svg)](https://arxiv.org/abs/2505.15957) [![Website-Link][im-web]](https://aclanthology.org/2025.emnlp-main.514/) [![Code-GitHub][im-code]](https://github.com/ckyang1124/LALM-Evaluation-Survey) 🧩
  - _从听觉感知与处理、知识与推理、对话能力，以及公平性、安全性与可信度四个方面梳理音频语言模型评测。_
- **[2025-03] [ACM TOIS]** **ProactiveConvAI** - Proactive Conversational AI: A Comprehensive Survey of Advancements and Opportunities. [![Website-Link][im-web]](https://doi.org/10.1145/3715097) 📄
  - _TOIS 主动对话综述：何时/说什么由系统发起。_
- **[2025-03]** **Agentic-LLM** - Agentic Large Language Models, a survey. [![arXiv-2503.23037](https://img.shields.io/badge/arXiv--2503.23037-b31b1b.svg)](https://arxiv.org/abs/2503.23037) 📄
  - _更广的 Agentic LLM 综述，对带工具的语音 Agent 有参考价值。_
- **[2025-02]** **SpeechTokens** - Recent Advances in Discrete Speech Tokens: A Review. [![arXiv-2502.06490](https://img.shields.io/badge/arXiv--2502.06490-b31b1b.svg)](https://arxiv.org/abs/2502.06490) 📄
  - _面向生成式语音大模型的离散语音 token / codec 综述。_
- **[2024-12]** **Omni-MLLM** - From Specific-MLLMs to Omni-MLLMs: A Survey on MLLMs Aligned with Multi-modalities. [![arXiv-2412.11694](https://img.shields.io/badge/arXiv--2412.11694-b31b1b.svg)](https://arxiv.org/abs/2412.11694) 📄
  - _覆盖音/视/文任意到任意的 Omni 多模态大模型综述。_
- **[2023-12]** **VidLLM Survey** - Video Understanding with Large Language Models: A Survey. [![arXiv-2312.17432](https://img.shields.io/badge/arXiv--2312.17432-b31b1b.svg)](https://arxiv.org/abs/2312.17432) 📄
  - _流式/主动交互兴起前的视频大模型基础综述。_

<a id="positions"></a>
### 立场与观点文章

- **[2026-07] [ICML 2026]** **Speech-First** - Position: The Text-Centric Bias in Foundation Models Must Be Revisited for a Speech-First Future. [![Website-Link][im-web]](https://proceedings.mlr.press/v306/piskala26a.html) 📄
  - _主张从预训练阶段就将语音作为基础模态，而不是在文本预训练模型上追加语音能力。_
- **[2026-07]** **Model-in-the-Middle** - The Model in the Middle: Toward AI-Native Real-Time Communication. [![arXiv-2607.25792](https://img.shields.io/badge/arXiv--2607.25792-b31b1b.svg)](https://arxiv.org/abs/2607.25792) 📄
  - _主张用户与模型之间的运行时/harness 应作为一等设计对象。_
- **[2026-05]** **TML-Interaction-Small** - Interaction Models: A Scalable Approach to Human-AI Collaboration. [![Blog-Link][im-blog]](https://thinkingmachines.ai/blog/interaction-models/) 🔒
  - _5 月 11 日的研究预览介绍了时间对齐的微轮次和后台推理模型。区别于 12 月的 Inkling Interaction。_
- **[2025-02]** **Thoughtful-AI** - Interacting with Thoughtful AI. [![arXiv-2502.18676](https://img.shields.io/badge/arXiv--2502.18676-b31b1b.svg)](https://arxiv.org/abs/2502.18676) 📄
  - _主张深思熟虑式交互，而非反射式即时回复的立场文章。_
- [⭐️] **[2024-10] [NeurIPS'24 Workshop]** **Talker-Reasoner** - Agents Thinking Fast and Slow: A Talker-Reasoner Architecture. [![arXiv-2410.08328](https://img.shields.io/badge/arXiv--2410.08328-b31b1b.svg)](https://arxiv.org/abs/2410.08328) [![Website-Link][im-web]](https://openreview.net/forum?id=xPhcP6rbI4) 📄
  - _经典快 Talker + 慢 Reasoner 双系统对话智能体架构。_
- **[2024-04]** **HC-ProactiveAgents** - Towards Human-centered Proactive Conversational Agents. [![arXiv-2404.12670](https://img.shields.io/badge/arXiv--2404.12670-b31b1b.svg)](https://arxiv.org/abs/2404.12670) 📄
  - _以人为中心讨论智能体何时应主动发起行为或发言。_

<a id="blogs"></a>
### 重要博客与发布公告

- **[2026-09]** **Gemini 3.8 Live** - Introducing Gemini 3.8 Live and 3.8 Live Extended Thinking. [![Blog-Link][im-blog]](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-3-8-live-gemini-3-8-live-extended-thinking/) [![Docs-Link][im-docs]](https://ai.google.dev/gemini-api/docs/models/gemini-3.8-live) 🔒
  - _两款模型同时正式发布，均支持异步工具调用；其中 Extended Thinking 版可配置推理强度。_
- **[2026-08]** **TurnBench** - TurnBench: A Multi-Domain Benchmark for Turn-Taking Dynamics in Spoken Dialogue. [![arXiv-2608.25218](https://img.shields.io/badge/arXiv--2608.25218-b31b1b.svg)](https://arxiv.org/abs/2608.25218) [![Website-Link][im-web]](https://turnbench.sesame.com/#scoring-notice) [![Code-GitHub][im-code]](https://github.com/SesameAILabs/turnbench) [![HF-Dataset][im-dataset]](https://huggingface.co/datasets/mundo-ai/turn-benchmark-test) [![Blog-Link][im-blog]](https://www.sesame.com/journal/turnbench) [![Data-Link][im-data]](https://huggingface.co/datasets/mundo-ai/turn-benchmark-dev) 🧩
  - _约 30 小时棚录双通道对话，下载需接受访问条件。12 月的 v2 在说话人停下或听者开口后 200 ms 的隐藏决策点按 AUC 排名，不可直接对比 v1 的事件召回率。_
- [⭐️] **[2026-07]** **GPT-Live-1** - GPT-Live 1: Native Full-Duplex Voice with Backend Delegation. [![Website-Link][im-web]](https://developers.openai.com/api/docs/deprecations) [![Blog-Link][im-blog]](https://developers.openai.com/api/docs/changelog) [![Docs-Link][im-docs]](https://developers.openai.com/api/docs/models/gpt-live-1) 🔒
  - _音频 / 文本前台，支持 Responses 或客户端委派。API 于 2026-09-10 正式可用；`gpt-live-1` 于 2026-12-01 宣布弃用，计划 2027-06-01 停服。_
- **[2026-05]** **TML-Interaction-Small** - Interaction Models: A Scalable Approach to Human-AI Collaboration. [![Blog-Link][im-blog]](https://thinkingmachines.ai/blog/interaction-models/) 🔒
  - _5 月 11 日的研究预览介绍了时间对齐的微轮次和后台推理模型。区别于 12 月的 Inkling Interaction。_
- **[2026-05]** **GPT-Realtime-2** - GPT Realtime 2 series update. [![Website-Link][im-web]](https://developers.openai.com/api/docs/deprecations) [![Docs-Link][im-docs]](https://developers.openai.com/api/docs/models/gpt-realtime-2) 🔒
  - _支持可配置推理的语音到语音模型。`gpt-realtime-2` 于 2026-12-01 宣布弃用，计划 2027-06-01 停服，建议迁移至 `gpt-realtime-2.1`。_
- [⭐️] **[2026-04]** **Seeduplex** - Doubao Seeduplex: Native Full-Duplex Speech Interaction Model. [![Blog-Link][im-blog]](https://research.doubao.com/en/seeduplex) 🔒
  - _字节原生全双工语音模型，支持连续双向对话。_
- **[2026-04]** **Qwen3.5-Omni** - Qwen3.5-Omni Technical Report. [![arXiv-2604.15804](https://img.shields.io/badge/arXiv--2604.15804-b31b1b.svg)](https://arxiv.org/abs/2604.15804) [![Docs-Link][im-docs]](https://www.alibabacloud.com/help/en/model-studio/qwen3-5-omni-plus-realtime) 🔒
  - _阿里云文档列出 Plus Realtime 托管 API 的函数调用、联网搜索和语义打断能力；这些功能不足以证明模型采用全双工架构。_
- **[2026-03]** **Gemini 3.1 Flash Live** - Build real-time conversational agents with Gemini 3.1 Flash Live. [![Blog-Link][im-blog]](https://blog.google/innovation-and-ai/technology/developers-tools/build-with-gemini-3-1-flash-live/) [![Docs-Link][im-docs]](https://ai.google.dev/gemini-api/docs/models/gemini-3.1-flash-live-preview) 🔒
  - _谷歌发布面向实时语音与视觉智能体的 `gemini-3.1-flash-live-preview`。该预览版仅支持同步函数调用。_
- [⭐️] **[2026-02]** **PersonaPlex** - PersonaPlex: Voice and Role Control for Full Duplex Conversational Speech Models. [![arXiv-2602.06053](https://img.shields.io/badge/arXiv--2602.06053-b31b1b.svg)](https://arxiv.org/abs/2602.06053) [![Website-Link][im-web]](https://research.nvidia.com/labs/adlr/personaplex/) [![Code-GitHub][im-code]](https://github.com/NVIDIA/personaplex) [![HF-Model][im-hf]](https://huggingface.co/nvidia/personaplex-7b-v1) 🧩
  - _Moshi 式双通道对话，文本提示控制角色，音频提示指定音色。代码公开，获取 Hugging Face 权重需登录并接受 NVIDIA Open Model License。_
- [⭐️] **[2025-09]** **Qwen3-Omni** - Qwen3-Omni Technical Report. [![arXiv-2509.17765](https://img.shields.io/badge/arXiv--2509.17765-b31b1b.svg)](https://arxiv.org/abs/2509.17765) [![Code-GitHub][im-code]](https://github.com/QwenLM/Qwen3-Omni) [![HF-Model][im-hf]](https://huggingface.co/Qwen/Qwen3-Omni-30B-A3B-Instruct) [![Docs-Link][im-docs]](https://github.com/QwenLM/Qwen3-Omni/blob/main/cookbooks/audio_function_call.ipynb) 🔓
  - _Instruct 模型流式生成文本和语音。语音函数调用示例输出结构化调用请求，由应用执行。_
- **[2025-09]** **FireRedChat** - FireRedChat: A Pluggable, Full-Duplex Voice Interaction System with Cascaded and Semi-Cascaded Implementations. [![arXiv-2509.06502](https://img.shields.io/badge/arXiv--2509.06502-b31b1b.svg)](https://arxiv.org/abs/2509.06502) [![Website-Link][im-web]](https://fireredteam.github.io/demos/firered_chat/) [![Code-GitHub][im-code]](https://github.com/FireRedTeam/FireRedChat) 🧩
  - _级联/半级联双工，含轮次控制、工具与 LiveKit 部署。_
- **[2025-08]** **gpt-realtime** - gpt-realtime GA / model family notes. [![Website-Link][im-web]](https://developers.openai.com/api/docs/deprecations) [![Docs-Link][im-docs]](https://developers.openai.com/api/docs/models/gpt-realtime) 🔒
  - _`gpt-realtime` 与 `gpt-realtime-mini` 于 2026-07-20 宣布弃用，计划 2027-01-20 停服。官方建议迁移至对应的 2.1 型号。_
- **[2025-05]** **Gemini 2.5 Flash Native Audio** - Gemini 2.5 Flash Native Audio in the Live API. [![Website-Link][im-web]](https://ai.google.dev/gemini-api/docs/deprecations) [![Blog-Link][im-blog]](https://developers.googleblog.com/en/google-io-2025-developer-keynote-recap/) [![Docs-Link][im-docs]](https://ai.google.dev/gemini-api/docs/changelog) 🔒
  - _首个原生音频预览版于 2025-05-20 发布。Google 列出的 `gemini-2.5-flash-native-audio-preview-12-2025` 最早停服日期为 2027-03-31，建议迁移至 `gemini-live-1`；这不是确定的停服日。_
- **[2025-05]** **Unmute** - Kyutai Unmute: Low-Latency Modular Speech Interaction Stack. [![Website-Link][im-web]](https://kyutai.org/unmute/) [![Code-GitHub][im-code]](https://github.com/kyutai-labs/unmute) [![Blog-Link][im-blog]](https://kyutai.org/blog/2025-07-03-tts-unmute-open-source/) 🧩
  - _流式语音识别判断用户何时交出话轮，文本大模型尚未生成完回复时即可开始语音合成。2025 年 5 月 22 日公布，7 月 3 日开放代码。_
- **[2025-04]** **Nova Sonic** - Introducing Amazon Nova Sonic: Human-like voice conversations for generative AI applications. [![Website-Link][im-web]](https://docs.aws.amazon.com/bedrock/latest/userguide/model-lifecycle-legacy.html) [![Blog-Link][im-blog]](https://aws.amazon.com/blogs/aws/introducing-amazon-nova-sonic-human-like-voice-conversations-for-generative-ai-applications/) 🔒
  - _初代 `amazon.nova-sonic-v1:0` 已于 2026-09-14 退役。该日期不适用于 Nova 2 或 2.5 Sonic。_
- **[2025-03]** **Sesame CSM** - Sesame Conversational Speech Model. [![Code-GitHub][im-code]](https://github.com/SesameAILabs/csm) [![HF-Model][im-hf]](https://huggingface.co/sesame/csm-1b) [![Blog-Link][im-blog]](https://www.sesame.com/journal/crossing-the-uncanny-valley-of-voice) 🧩
  - _CSM-1B 于 2025 年 3 月 13 日发布。代码公开；权重需登录 Hugging Face 并同意共享账户信息后方可自动获准下载。_
- **[2025-03]** **Qwen2.5-Omni** - Qwen2.5-Omni Technical Report. [![arXiv-2503.20215](https://img.shields.io/badge/arXiv--2503.20215-b31b1b.svg)](https://arxiv.org/abs/2503.20215) [![Code-GitHub][im-code]](https://github.com/QwenLM/Qwen2.5-Omni) [![HF-Model][im-hf]](https://huggingface.co/Qwen/Qwen2.5-Omni-7B) [![Blog-Link][im-blog]](https://qwenlm.github.io/blog/qwen2.5-omni/) 🔓
  - _Talker 根据 Thinker 的文本和隐状态流式生成语音 token。两者是同一模型的组成部分，并非两个独立的对话智能体。_
- [⭐️] **[2025-02]** **Hibiki** - High-Fidelity Simultaneous Speech-To-Speech Translation. [![arXiv-2502.03382](https://img.shields.io/badge/arXiv--2502.03382-b31b1b.svg)](https://arxiv.org/abs/2502.03382) [![Code-GitHub][im-code]](https://github.com/kyutai-labs/hibiki) [![HF-Model][im-hf]](https://huggingface.co/kyutai/hibiki-2b-pytorch-bf16) [![Blog-Link][im-blog]](https://kyutai.org/blog/2025-02-10-hibiki/) 🔓
  - _在接收法语语音的同时，通过并行的输出流生成英语语音和对应文本。_
- **[2025-01]** **Doubao Realtime Voice** - Doubao Realtime Voice Model launch in the Doubao app. [![Website-Link][im-web]](https://seed.bytedance.com/en/realtime_voice/) [![Blog-Link][im-blog]](https://seed.bytedance.com/en/blog/doubao-realtime-voice-model-is-available-upon-release-high-eq-and-iq) 🔒
  - _豆包 App 首发的实时语音模型将语音理解与生成整合到同一模型中，支持用户打断。_
- **[2025-01]** **MiniCPM-o 2.6** - MiniCPM-o 2.6 Release. [![Code-GitHub][im-code]](https://github.com/OpenBMB/MiniCPM-o) [![HF-Model][im-hf]](https://huggingface.co/openbmb/MiniCPM-o-2_6) [![Docs-Link][im-docs]](https://openbmb.cn/docs/en/changelog) 🔓
  - _支持流式音视频输入与语音回复，不应将 4.5 的原生同时听说能力追溯到 2.6。_
- **[2024-12]** **Gemini Live API** - The next chapter of the Gemini era for developers. [![Blog-Link][im-blog]](https://developers.googleblog.com/en/the-next-chapter-of-the-gemini-era-for-developers/) [![Docs-Link][im-docs]](https://ai.google.dev/gemini-api/docs/live) 🔒
  - _谷歌随 Gemini 2.0 Flash 实验版推出实验性 Multimodal Live API，支持双向流式传输和用户打断。_
- **[2024-12]** **LiveKit Turn Detector** - LiveKit Turn Detector: Semantic Turn-Taking Model. [![Code-GitHub][im-code]](https://github.com/livekit/agents/tree/main/livekit-plugins/livekit-plugins-turn-detector) [![HF-Model][im-hf]](https://huggingface.co/livekit/turn-detector) [![Blog-Link][im-blog]](https://livekit.com/blog/using-a-transformer-to-improve-end-of-turn-detection) [![Docs-Link][im-docs]](https://docs.livekit.io/agents/logic/turns/turn-detector/) 🔓
  - _公开权重根据转写文本判断话轮是否结束。LiveKit 已弃用该插件，改用另一款直接处理音频的检测器。_
- **[2024-10]** **Realtime API** - OpenAI Realtime API announcement. [![Blog-Link][im-blog]](https://openai.com/index/introducing-the-realtime-api/) [![Docs-Link][im-docs]](https://platform.openai.com/docs/guides/realtime) 🔒
  - _推出面向语音 Agent 的低延迟 WebSocket 语音到语音 Realtime API。_
- **[2024-09]** **Advanced Voice Mode** - ChatGPT Advanced Voice Mode with GPT-4o. [![Blog-Link][im-blog]](https://openai.com/index/introducing-gpt-live/) [![Docs-Link][im-docs]](https://help.openai.com/en/articles/9624314-model-release-notes) 🔒
  - _高级语音模式使用 GPT-4o 原生音频能力，仍按话轮交互。它不同于早期的三模型级联语音系统，也不同于 2026 年推出的全双工 GPT-Live。_
- [⭐️] **[2024-09] [ICLR'25]** **Moshi** - Moshi: a speech-text foundation model for real-time dialogue. [![arXiv-2410.00037](https://img.shields.io/badge/arXiv--2410.00037-b31b1b.svg)](https://arxiv.org/abs/2410.00037) [![Website-Link][im-web]](https://moshi-chat.kyutai.org/) [![Code-GitHub][im-code]](https://github.com/kyutai-labs/moshi) [![HF-Model][im-hf]](https://huggingface.co/kyutai/moshiko-pytorch-bf16) [![Blog-Link][im-blog]](https://kyutai.org/blog/2024-09-18-moshi-release/) 🔓
  - _分层 RQ-Transformer 并行用户/系统音频流，原生全双工；以 Moshiko（男声）与 Moshika（女声）两个权重发布。_
- **[2024-05]** **Project Astra** - Project Astra at Google I/O 2024. [![Website-Link][im-web]](https://deepmind.google/models/project-astra/) [![Blog-Link][im-blog]](https://blog.google/innovation-and-ai/products/google-gemini-update-flash-ai-assistant-io-2024/) 🔒
  - _原型系统将视频帧和语音整合到同一条时间线上，在对话时可以回忆之前发生的事件。_
- **[2024-05]** **GPT-4o** - Hello GPT-4o — omni multimodal announcement. [![Blog-Link][im-blog]](https://openai.com/index/hello-gpt-4o/) 🔒
  - _OpenAI GPT-4o 发布博文，推动现代语音/Omni 交互研究。_

<a id="tutorials"></a>
### 教程与入门

- **[2026-09] [Interspeech 2026]** **IS26 SLM Tutorial** - On the Landscape of Spoken Language Models. [![Website-Link][im-web]](https://interspeech2026slm.github.io/) [![Docs-Link][im-docs]](https://interspeech2026slm.github.io/assets/slides/interspeech-2026-slm-tutorial.pdf) 📄
  - _基于 TMLR 综述的教程，涵盖语音表征、训练、全双工模型和评测，并包含实践环节。_
- **[2026-09]** **GPT-Live Guide** - OpenAI GPT-Live developer guide. [![Website-Link][im-web]](https://developers.openai.com/api/docs/guides/live-migration) [![Docs-Link][im-docs]](https://developers.openai.com/api/docs/guides/live) 🔒
  - _会话初始化、任务委派及从 Realtime 或语音级联迁移的官方指南，含 Live 1.2 的视频接入与原声转发。_
- **[2026-03]** **RTVoiceAgent Tutorial** - Building Enterprise Realtime Voice Agents from Scratch: A Technical Tutorial. [![arXiv-2603.05413](https://img.shields.io/badge/arXiv--2603.05413-b31b1b.svg)](https://arxiv.org/abs/2603.05413) 📄
  - _逐步讲解流式 STT–LLM–TTS 级联流水线，包括打断处理、函数调用与延迟测量。_
- **[2025-11] [EMNLP 2025]** **EMNLP25 SCA** - Spoken Conversational Agents with Large Language Models. [![Website-Link][im-web]](https://aclanthology.org/2025.emnlp-tutorials.3/) [![Docs-Link][im-docs]](https://2025.emnlp.org/program/tutorials/) 📄
  - _教程 3 对比级联与端到端口语对话智能体，涵盖流式处理、语音与文本联合训练，以及不同口音下的评测。_
- **[2025-02]** **Voice AI Primer** - Voice AI & Voice Agents: An Illustrated Primer. [![Website-Link][im-web]](https://voiceaiandvoiceagents.com/) 🧩
  - _面向实践者的 Voice AI 入门：VAD、轮次、STT/TTS 与实时栈。_
- **[2024-09] [Interspeech 2024]** **IS24 SLM Tutorial** - Recent Advances in Speech Language Models. [![Website-Link][im-web]](https://interspeech2024.org/tutorials/) [![Docs-Link][im-docs]](https://interspeech2024.org/program-at-a-glance/) 📄
  - _教程 6 介绍不依赖文本转写的语音单元学习、语音语言模型组件、应用与评测。_
- **[2024-05]** **Pipecat** - Pipecat: Composable Realtime Voice & Multimodal Agent Framework. [![Code-GitHub][im-code]](https://github.com/pipecat-ai/pipecat) [![Docs-Link][im-docs]](https://docs.pipecat.ai/overview/introduction) 🧩
  - _可组合实时语音与多模态智能体流水线框架。_
- **[2024-01]** **LiveKit Agents** - LiveKit Agents: Realtime Voice Agent Framework. [![Code-GitHub][im-code]](https://github.com/livekit/agents) [![Docs-Link][im-docs]](https://docs.livekit.io/agents/) 🧩
  - _语音智能体框架与教程，覆盖轮次检测、打断、工具执行和实时模型接入。实际双工能力取决于所选模型和会话配置。_

<a id="related-lists"></a>
### 相关 Awesome 列表

- **[2026-06]** **Online Interactors / Awesome-Streaming-Video-Understanding** - Towards Online Interactors: A Comprehensive Survey on Streaming Video Understanding. [![Website-Link][im-web]](https://sotayang.github.io/Streaming_Video_Understanding_Survey.pdf) [![Code-GitHub][im-code]](https://github.com/sotayang/Awesome-Streaming-Video-Understanding) 🧩
  - _预印本综述对比两类流式视频模型：主动判断何时回应，以及在长视频流中按需回答问题。_
- **[2026-06] [EMNLP 2026 (Main)]** **DuplexSurvey** - A Survey of Full-Duplex Spoken Dialogue Systems: Architectural Hierarchy, Interaction Ontology, and Decision State Machine. [![arXiv-2606.19453](https://img.shields.io/badge/arXiv--2606.19453-b31b1b.svg)](https://arxiv.org/abs/2606.19453) [![Website-Link][im-web]](https://aclanthology.org/2026.emnlp-main.1126/) [![Code-GitHub][im-code]](https://github.com/MM-Speech/DuplexSurvey) 🧩
  - _区分架构能力与实测双工行为。EMNLP 发表版题为《Speaking While Listening: A Survey and Empirical Audit of Full-Duplex Spoken Dialogue Systems》，与预印本题名不同。_
- **[2026-03] [Findings of ACL 2026]** **Streaming-LLM** - From Static Inference to Dynamic Interaction: A Survey of Streaming Large Language Models. [![arXiv-2603.04592](https://img.shields.io/badge/arXiv--2603.04592-b31b1b.svg)](https://arxiv.org/abs/2603.04592) [![Website-Link][im-web]](https://aclanthology.org/2026.findings-acl.498/) [![Code-GitHub][im-code]](https://github.com/EIT-NLP/Awesome-Streaming-LLMs) 🧩
  - _按仅流式输出、顺序流式处理、并发输入输出三种方式，梳理文本、语音和视频大模型。_
- **[2026-03]** **Spoken-Dialogue-Model-Survey** - Comparison table of spoken dialogue models with speech input and output. [![Code-GitHub][im-code]](https://github.com/ga642381/Spoken-Dialogue-Model-Survey) 🧩
  - _对比各模型的中间表示、语音 token，以及顺序、并行或交错生成方式。_
- **[2025-11]** **awesome-voice-agents** - Curated voice agent frameworks, VAD, turn detection, STT/TTS. [![Code-GitHub][im-code]](https://github.com/whobot-ai/awesome-voice-agents) 🧩
  - _面向开发者的语音 Agent 框架与组件列表。_
- [⭐️] **[2025-09]** **FD-SLM Survey** - From Turn-Taking to Synchronous Dialogue: A Survey of Full-Duplex Spoken Language Models. [![arXiv-2509.14515](https://img.shields.io/badge/arXiv--2509.14515-b31b1b.svg)](https://arxiv.org/abs/2509.14515) [![Code-GitHub][im-code]](https://github.com/elpsykongloo/FD-SLMs) 🧩
  - _对比显式设计与端到端学习的同步机制，配套仓库收录全双工模型、数据集与评测基准。_
- **[2025-07]** **Awesome-Full-Duplex-SDM** - Curated list of full-duplex spoken dialogue models & benchmarks. [![Code-GitHub][im-code]](https://github.com/Ruiqi-Yan/Awesome-Full-Duplex-SDM) 🧩
  - _持续维护的全双工口语对话模型、数据与基准列表。_
- **[2025-05]** **Awesome-Unified-Multimodal-Models** - Awesome list of unified multimodal / omni models. [![Code-GitHub][im-code]](https://github.com/ATH-MaaS/Awesome-Unified-Multimodal-Models) 🧩
  - _统一多模态/Omni 模型论文与发布导航列表。_
- [⭐️] **[2024-11]** **WavChat** - WavChat: A Survey of Spoken Dialogue Models. [![arXiv-2411.13577](https://img.shields.io/badge/arXiv--2411.13577-b31b1b.svg)](https://arxiv.org/abs/2411.13577) [![Code-GitHub][im-code]](https://github.com/jishengpeng/WavChat) 🧩
  - _对比级联与端到端口语对话模型，涵盖流式处理、双工交互、训练数据与评测。_
- **[2024-10] [ACL 2025]** **SpeechLM Survey** - Recent Advances in Speech Language Models: A Survey. [![arXiv-2410.03751](https://img.shields.io/badge/arXiv--2410.03751-b31b1b.svg)](https://arxiv.org/abs/2410.03751) [![Website-Link][im-web]](https://aclanthology.org/2025.acl-long.682/) [![Code-GitHub][im-code]](https://github.com/dreamtheater123/Awesome-SpeechLM-Survey) 🧩
  - _综述语音分词器、语言模型和声码器，以及端到端语音交互系统的训练与评测。_
- **[2024-06]** **audio-ai-hub** - audio-ai-hub: a curated hub for audio AI research. [![Website-Link][im-web]](https://binwang28.github.io/audio-ai-hub/) [![Code-GitHub][im-code]](https://github.com/BinWang28/audio-ai-hub) 🧩
  - _覆盖论文、数据与评测的音频大模型资源汇集。_
- **[2024-04]** **Speech-Trident** - Awesome speech/audio LLMs, codecs, and representation learning. [![Code-GitHub][im-code]](https://github.com/ga642381/speech-trident) 🧩
  - _三叉戟资源列表：表征、codec 与语音语言模型。_
- **[2023-03]** **Large-Audio-Models** - Curated large audio models paper list. [![Code-GitHub][im-code]](https://github.com/liusongxiang/Large-Audio-Models) 🧩
  - _收录口语语言模型、提示驱动的音频合成和音频自监督学习工作。_

<a id="turn-based"></a>
## 🎙️ 1. 轮次式语音与 Omni 大模型

涵盖语音建模基础与轮次式对话模型。语音续写、流式输出或并行生成文本与音频，本身都不能证明模型能边说边听。

<a id="early-speech-lm"></a>
### 语音语言建模基础

- **[2025-09]** **Llama-Mimi** - Llama-Mimi: Exploring the Limits of Flattened Speech Language Modeling. [![arXiv-2509.14882](https://img.shields.io/badge/arXiv--2509.14882-b31b1b.svg)](https://arxiv.org/abs/2509.14882) [![Website-Link][im-web]](https://speed1313.github.io/llama-mimi/) [![Code-GitHub][im-code]](https://github.com/llm-jp/llama-mimi) [![HF-Model][im-hf]](https://huggingface.co/llm-jp/Llama-Mimi-8B) 🔓
  - _将 Mimi 多级量化编码展平为单序列，用于语音续写。量化层级不是用户与助手的两路对话通道。_
- **[2024-02] [TACL'25]** **SpiritLM** - Spirit LM: Interleaved Spoken and Written Language Model. [![arXiv-2402.05755](https://img.shields.io/badge/arXiv--2402.05755-b31b1b.svg)](https://arxiv.org/abs/2402.05755) [![Website-Link][im-web]](https://ai.meta.com/resources/models-and-libraries/spirit-lm-downloads/) [![Code-GitHub][im-code]](https://github.com/facebookresearch/spiritlm) [![Docs-Link][im-docs]](https://github.com/facebookresearch/spiritlm/blob/main/checkpoints/README.md) 🧩
  - _交错建模语音与文本 token。推理代码已公开，Base 和 Expressive 权重均需向 Meta 申请并获批。_
- **[2024-02]** **AnyGPT** - AnyGPT: Unified Multimodal LLM with Discrete Sequence Modeling. [![arXiv-2402.12226](https://img.shields.io/badge/arXiv--2402.12226-b31b1b.svg)](https://arxiv.org/abs/2402.12226) [![Code-GitHub][im-code]](https://github.com/OpenMOSS/AnyGPT) [![HF-Model][im-hf]](https://huggingface.co/OpenMOSS-Team/AnyGPT-chat) 🔓
  - _将语音、文本、图像和音乐表示为离散 token 序列进行建模。_
- **[2023-09]** **NExT-GPT** - NExT-GPT: Any-to-Any Multimodal LLM. [![arXiv-2309.05519](https://img.shields.io/badge/arXiv--2309.05519-b31b1b.svg)](https://arxiv.org/abs/2309.05519) [![Code-GitHub][im-code]](https://github.com/NExT-GPT/NExT-GPT) [![HF-Model][im-hf]](https://huggingface.co/ChocoWu/nextgpt_7b_tiva_v0) [![Docs-Link][im-docs]](https://github.com/NExT-GPT/NExT-GPT/tree/main/NExT-GPT-Lagacy) 🧩
  - _通过 AudioLDM 生成音频。v0 公开了代码和增量权重，需另行准备 Vicuna、ImageBind 和扩散解码器。_
- **[2023-06]** **AudioPaLM** - AudioPaLM: A Large Language Model That Can Speak and Listen. [![arXiv-2306.12925](https://img.shields.io/badge/arXiv--2306.12925-b31b1b.svg)](https://arxiv.org/abs/2306.12925) [![Website-Link][im-web]](https://google-research.github.io/seanet/audiopalm/examples/) 📄
  - _在 PaLM 中加入音频 token，用于语音识别和翻译。作者展示的是整句示例，未展示边听边说。_
- **[2023-05]** **SpeechGPT** - SpeechGPT: Empowering Large Language Models with Intrinsic Cross-Modal Conversational Abilities. [![arXiv-2305.11000](https://img.shields.io/badge/arXiv--2305.11000-b31b1b.svg)](https://arxiv.org/abs/2305.11000) [![Website-Link][im-web]](https://huggingface.co/OpenMOSS-Team/SpeechGPT-7B-com) [![Code-GitHub][im-code]](https://github.com/0nutation/SpeechGPT/tree/main/speechgpt) [![HF-Model][im-hf]](https://huggingface.co/OpenMOSS-Team/SpeechGPT-7B-cm) 🔓
  - _口语对话需将 7B-cm 语音文本模型与 7B-com LoRA 适配器搭配使用。_
- [⭐️] **[2022-03]** **dGSLM** - Generative Spoken Dialogue Language Modeling. [![arXiv-2203.16502](https://img.shields.io/badge/arXiv--2203.16502-b31b1b.svg)](https://arxiv.org/abs/2203.16502) [![Website-Link][im-web]](https://dl.fbaipublicfiles.com/textless_nlp/dgslm/checkpoints/speech_dlm/speech_dlm_base.pt) [![Code-GitHub][im-code]](https://github.com/facebookresearch/fairseq/tree/main/examples/textless_nlp/dgslm) 🔓
  - _两个 Transformer 塔通过交叉注意力并行生成双方的语音单元流，可生成重叠发言和笑声。_

<a id="e2e-speech-dialogue"></a>
### 端到端口语对话模型

- **[2026-12]** **Muse Realtime Voice** - Meta Muse Realtime Voice with Client or Server Delegation. [![Blog-Link][im-blog]](https://dev.meta.ai/resources/blog/introducing-muse-realtime-voice) [![Docs-Link][im-docs]](https://dev.meta.ai/docs/muse-realtime-voice) 🔒
  - _`muse-realtime-voice-1.0` 使用离散语音轮次。开启委派后，客户端智能体或服务端 Muse 模型可在后台执行任务，前台对话继续。_
- **[2026-03]** **TiCo / TiCo-Bench** - TiCo: Time-Controllable Spoken Dialogue Model. [![arXiv-2603.22267](https://img.shields.io/badge/arXiv--2603.22267-b31b1b.svg)](https://arxiv.org/abs/2603.22267) [![HF-Model][im-hf]](https://huggingface.co/TiCo-sdm/TiCo-Qwen3-Omni-30B) [![Data-Link][im-data]](https://huggingface.co/datasets/WeiChihChen/TiCo-Bench) 🔓
  - _用不播报的时间标记控制回答长度，TiCo-Bench 评测时长指令遵循而非接话时机。所附适配器基于 Qwen3-Omni-30B，原论文实验基于 Qwen2.5-Omni-7B。_
- **[2026-03]** **Covo-Audio-Chat** - Covo-Audio-Chat: Tencent End-to-End Speech Chat. [![Code-GitHub][im-code]](https://github.com/Tencent/Covo-Audio) [![HF-Model][im-hf]](https://huggingface.co/tencent/Covo-Audio-Chat) 🔓
  - _已发布的 Chat 权重用于轮次式语音应答。腾讯所述的原生全双工能力属于另一版本 Covo-Audio-Chat-FD。_
- **[2025-12]** **Fun-Audio-Chat** - Fun-Audio-Chat Technical Report. [![arXiv-2512.20156](https://img.shields.io/badge/arXiv--2512.20156-b31b1b.svg)](https://arxiv.org/abs/2512.20156) [![Code-GitHub][im-code]](https://github.com/QwenAudio/Fun-Audio-Chat) [![HF-Model][im-hf]](https://huggingface.co/FunAudioLLM/Fun-Audio-Chat-8B) 🔓
  - _结合 5 Hz 主干和 25 Hz 语音输出头。给定工具定义后，可根据语音请求生成函数调用。_
- **[2025-09]** **MiMo-Audio** - MiMo-Audio: Audio Language Models are Few-Shot Learners. [![arXiv-2512.23808](https://img.shields.io/badge/arXiv--2512.23808-b31b1b.svg)](https://arxiv.org/abs/2512.23808) [![Website-Link][im-web]](https://huggingface.co/XiaomiMiMo/MiMo-Audio-7B-Base) [![Code-GitHub][im-code]](https://github.com/XiaomiMiMo/MiMo-Audio) [![HF-Model][im-hf]](https://huggingface.co/XiaomiMiMo/MiMo-Audio-7B-Instruct) 🔓
  - _Base 模型通过上下文示例学习音频任务；Instruct 面向口语对话、音频理解和指令引导的语音合成。_
- **[2025-08]** **Step-Audio 2 mini** - Step-Audio 2 mini: Compact Speech Understanding and Streaming Generation. [![Code-GitHub][im-code]](https://github.com/stepfun-ai/Step-Audio2) [![HF-Model][im-hf]](https://huggingface.co/stepfun-ai/Step-Audio-2-mini) [![Docs-Link][im-docs]](https://github.com/stepfun-ai/Step-Audio2/blob/main/examples.py) 🔓
  - _mini 示例根据语音请求生成搜索调用，再读入预先保存的搜索结果并生成语音回复。_
- **[2025-08]** **OSUM-EChat** - OSUM-EChat: Enhancing End-to-End Empathetic Spoken Chatbot via Understanding-Driven Spoken Dialogue. [![arXiv-2508.09600](https://img.shields.io/badge/arXiv--2508.09600-b31b1b.svg)](https://arxiv.org/abs/2508.09600) [![Code-GitHub][im-code]](https://github.com/ASLP-lab/OSUM/tree/main/OSUM-EChat) [![HF-Model][im-hf]](https://huggingface.co/ASLP-lab/OSUM-EChat) 🔓
  - _根据副语言线索生成共情回复，已发布的版本分别用自然语言或标签表示这些线索。_
- **[2025-07]** **OpenS2S** - OpenS2S: Advancing Fully Open-Source End-to-End Empathetic Large Speech Language Model. [![arXiv-2507.05177](https://img.shields.io/badge/arXiv--2507.05177-b31b1b.svg)](https://arxiv.org/abs/2507.05177) [![Code-GitHub][im-code]](https://github.com/CASIA-LM/OpenS2S) [![HF-Model][im-hf]](https://huggingface.co/CASIA-LM/OpenS2S) [![Data-Link][im-data]](https://huggingface.co/datasets/CASIA-LM/OpenS2S_Datasets) 🔓
  - _流式解码器根据语言模型的隐状态预测语音 token，再用单独发布的 GLM-4-Voice 解码器合成波形。_
- **[2025-06]** **DrVoice** - DrVoice: Parallel Speech-Text Voice Conversation Model via Dual-Resolution Speech Representations. [![arXiv-2506.09349](https://img.shields.io/badge/arXiv--2506.09349-b31b1b.svg)](https://arxiv.org/abs/2506.09349) 📄
  - _用双分辨率语音表示并行生成语音和文本。作者将生成时持续接收用户语音的全双工交互列为未来工作。_
- **[2025-05]** **VITA-Audio** - VITA-Audio: Fast Interleaved Cross-Modal Token Generation for Efficient Large Speech-Language Model. [![arXiv-2505.03739](https://img.shields.io/badge/arXiv--2505.03739-b31b1b.svg)](https://arxiv.org/abs/2505.03739) [![Code-GitHub][im-code]](https://github.com/VITA-MLLM/VITA-Audio) [![HF-Model][im-hf]](https://huggingface.co/VITA-MLLM/VITA-Audio-Boost) 🔓
  - _交错跨模态 token，加速流式语音应答。_
- **[2025-04] [EMNLP'25]** **VocalNet** - VocalNet: Speech LLM with Multi-Token Prediction for Faster and High-Quality Generation. [![arXiv-2504.04060](https://img.shields.io/badge/arXiv--2504.04060-b31b1b.svg)](https://arxiv.org/abs/2504.04060) [![Code-GitHub][im-code]](https://github.com/SJTU-OmniAgent/VocalNet) [![HF-Model][im-hf]](https://huggingface.co/VocalNet/VocalNet-8B) 🔓
  - _语音解码器在每个推理步骤预测多个语音 token，加快回复生成。_
- **[2025-04] [ACL'25]** **LLaMA-Omni2** - LLaMA-Omni2: LLM-based Real-time Spoken Chatbot with Autoregressive Streaming Speech Synthesis. [![arXiv-2505.02625](https://img.shields.io/badge/arXiv--2505.02625-b31b1b.svg)](https://arxiv.org/abs/2505.02625) [![Code-GitHub][im-code]](https://github.com/ictnlp/LLaMA-Omni2) [![HF-Model][im-hf]](https://huggingface.co/ICTNLP/LLaMA-Omni2-7B-Bilingual) 🔓
  - _将 Qwen2.5-Instruct（0.5B–32B）与自回归流式语音解码器结合。权重仅供非商业学术研究使用。_
- **[2025-04]** **Kimi-Audio** - Kimi-Audio: Audio Foundation Models for Understanding and Generation. [![Code-GitHub][im-code]](https://github.com/MoonshotAI/Kimi-Audio) [![HF-Model][im-hf]](https://huggingface.co/moonshotai/Kimi-Audio-7B-Instruct) 🔓
  - _面向语音理解与生成的音频基础模型。_
- **[2025-02]** **Step-Audio** - Step-Audio: Unified Understanding and Generation in Intelligent Speech Interaction. [![arXiv-2502.11946](https://img.shields.io/badge/arXiv--2502.11946-b31b1b.svg)](https://arxiv.org/abs/2502.11946) [![Code-GitHub][im-code]](https://github.com/stepfun-ai/Step-Audio) [![HF-Model][im-hf]](https://huggingface.co/stepfun-ai/Step-Audio-Chat) 🔓
  - _报告中的系统在停顿时预生成回复，在话轮结束时确认回复，并行处理工具调用与语音合成。所链接的 Chat 权重对应其中的语言模型。_
- **[2025-02]** **Baichuan-Audio** - Baichuan-Audio: A Unified Framework for End-to-End Speech Interaction. [![arXiv-2502.17239](https://img.shields.io/badge/arXiv--2502.17239-b31b1b.svg)](https://arxiv.org/abs/2502.17239) [![Code-GitHub][im-code]](https://github.com/baichuan-inc/Baichuan-Audio) [![HF-Model][im-hf]](https://huggingface.co/baichuan-inc/Baichuan-Audio-Instruct) 🔓
  - _交错生成对齐的文本与音频 token，采用独立的音频预测头和流匹配解码器。_
- **[2025-01]** **LUCY** - LUCY: Linguistic Understanding and Control Yielding Early Stage of Her. [![arXiv-2501.16327](https://img.shields.io/badge/arXiv--2501.16327-b31b1b.svg)](https://arxiv.org/abs/2501.16327) [![Code-GitHub][im-code]](https://github.com/VITA-MLLM/LUCY) [![HF-Model][im-hf]](https://huggingface.co/VITA-MLLM/LUCY-Audio-Encoder-110kh) [![Data-Link][im-data]](https://huggingface.co/datasets/VITA-MLLM/Emotion_NaturalConv_FunctionCall) 🧩
  - _论文评测情感控制和函数调用。作者提供代码、训练数据和已对齐的音频编码器，未确认完整对话权重已发布。_
- **[2024-10]** **IntrinsicVoice** - IntrinsicVoice: Empowering LLMs with Intrinsic Real-time Voice Interaction Abilities. [![arXiv-2410.08035](https://img.shields.io/badge/arXiv--2410.08035-b31b1b.svg)](https://arxiv.org/abs/2410.08035) 📄
  - _GroupFormer 分组预测语音单元以缩短解码时间。延迟从用户说完后起算，并非同时听说的评测。_
- **[2024-10]** **GLM-4-Voice** - GLM-4-Voice: Towards Intelligent and Human-Like End-to-End Spoken Chatbot. [![arXiv-2412.02612](https://img.shields.io/badge/arXiv--2412.02612-b31b1b.svg)](https://arxiv.org/abs/2412.02612) [![Code-GitHub][im-code]](https://github.com/zai-org/GLM-4-Voice) [![HF-Model][im-hf]](https://huggingface.co/zai-org/glm-4-voice-9b) 🔓
  - _9B 对话模型交错生成回复的文本和语音 token，再由独立的流式解码器合成音频。_
- **[2024-09]** **Advanced Voice Mode** - ChatGPT Advanced Voice Mode with GPT-4o. [![Blog-Link][im-blog]](https://openai.com/index/introducing-gpt-live/) [![Docs-Link][im-docs]](https://help.openai.com/en/articles/9624314-model-release-notes) 🔒
  - _高级语音模式使用 GPT-4o 原生音频能力，仍按话轮交互。它不同于早期的三模型级联语音系统，也不同于 2026 年推出的全双工 GPT-Live。_
- **[2024-09]** **LLaMA-Omni** - LLaMA-Omni: Seamless Speech Interaction with Large Language Models. [![arXiv-2409.06666](https://img.shields.io/badge/arXiv--2409.06666-b31b1b.svg)](https://arxiv.org/abs/2409.06666) [![Code-GitHub][im-code]](https://github.com/ictnlp/LLaMA-Omni) [![HF-Model][im-hf]](https://huggingface.co/ICTNLP/Llama-3.1-8B-Omni) 🔓
  - _根据语音指令并行生成文本和语音回复。公开权重仅供非商业学术研究使用。_
- **[2024-08]** **Mini-Omni** - Mini-Omni: Language Models Can Hear, Talk While Thinking in Streaming. [![arXiv-2408.16725](https://img.shields.io/badge/arXiv--2408.16725-b31b1b.svg)](https://arxiv.org/abs/2408.16725) [![Code-GitHub][im-code]](https://github.com/gpt-omni/mini-omni) [![HF-Model][im-hf]](https://huggingface.co/gpt-omni/mini-omni) 🔓
  - _同步生成文本和音频，流式播报回复。“边想边说”指并行输出，并非边听边说。_

<a id="omni-generation"></a>
### 带语音生成的 Omni 模型

- **[2026-04]** **Qwen3.5-Omni** - Qwen3.5-Omni Technical Report. [![arXiv-2604.15804](https://img.shields.io/badge/arXiv--2604.15804-b31b1b.svg)](https://arxiv.org/abs/2604.15804) [![Docs-Link][im-docs]](https://www.alibabacloud.com/help/en/model-studio/qwen3-5-omni-plus-realtime) 🔒
  - _阿里云文档列出 Plus Realtime 托管 API 的函数调用、联网搜索和语义打断能力；这些功能不足以证明模型采用全双工架构。_
- **[2026-03]** **LongCat-Next** - LongCat-Next: Lexicalizing Modalities as Discrete Tokens. [![arXiv-2603.27538](https://img.shields.io/badge/arXiv--2603.27538-b31b1b.svg)](https://arxiv.org/abs/2603.27538) [![Code-GitHub][im-code]](https://github.com/meituan-longcat/LongCat-Next) [![HF-Model][im-hf]](https://huggingface.co/meituan-longcat/LongCat-Next) 🔓
  - _将文本、视觉和音频 token 纳入同一自回归建模目标。_
- **[2026-03]** **Covo-Audio-Chat** - Covo-Audio-Chat: Tencent End-to-End Speech Chat. [![Code-GitHub][im-code]](https://github.com/Tencent/Covo-Audio) [![HF-Model][im-hf]](https://huggingface.co/tencent/Covo-Audio-Chat) 🔓
  - _已发布的 Chat 权重用于轮次式语音应答。腾讯所述的原生全双工能力属于另一版本 Covo-Audio-Chat-FD。_
- **[2025-12]** **Fun-Audio-Chat** - Fun-Audio-Chat Technical Report. [![arXiv-2512.20156](https://img.shields.io/badge/arXiv--2512.20156-b31b1b.svg)](https://arxiv.org/abs/2512.20156) [![Code-GitHub][im-code]](https://github.com/QwenAudio/Fun-Audio-Chat) [![HF-Model][im-hf]](https://huggingface.co/FunAudioLLM/Fun-Audio-Chat-8B) 🔓
  - _结合 5 Hz 主干和 25 Hz 语音输出头。给定工具定义后，可根据语音请求生成函数调用。_
- **[2025-11]** **Uni-MoE-2.0-Omni** - Uni-MoE-2.0-Omni: Scaling Language-Centric Omnimodal Large Model with Advanced MoE, Training and Data. [![arXiv-2511.12609](https://img.shields.io/badge/arXiv--2511.12609-b31b1b.svg)](https://arxiv.org/abs/2511.12609) [![Code-GitHub][im-code]](https://github.com/HITsz-TMG/Uni-MoE/tree/master/Uni-MoE-2) [![HF-Model][im-hf]](https://huggingface.co/HIT-TMG/Uni-MoE-2.0-Omni) 🔓
  - _Omni 版本在多模态混合专家模型的基础上加入音频和图像生成能力。_
- **[2025-10] [ICLR'26]** **NExT-OMNI** - NExT-OMNI: Towards Any-to-Any Omnimodal Foundation Models with Discrete Flow Matching. [![arXiv-2510.13721](https://img.shields.io/badge/arXiv--2510.13721-b31b1b.svg)](https://arxiv.org/abs/2510.13721) [![Website-Link][im-web]](https://iclr.cc/virtual/2026/poster/10007394) 📄
  - _通过离散流匹配支持多模态生成和多轮口语问答。论文未展示在生成语音时持续聆听。_
- **[2025-10]** **Ming-flash-omni** - Ming-Flash-Omni: Large MoE Omni Generation Models. [![Code-GitHub][im-code]](https://github.com/inclusionAI/Ming) [![HF-Model][im-hf]](https://huggingface.co/inclusionAI/Ming-flash-omni-2.0) 🔓
  - _2025 年 10 月发布预览版；所链接的 2.0 权重于 2026 年 2 月发布，使用同一通道生成语音、音效和音乐。_
- **[2025-10]** **LongCat-Flash-Omni** - LongCat-Flash-Omni Technical Report. [![arXiv-2511.00279](https://img.shields.io/badge/arXiv--2511.00279-b31b1b.svg)](https://arxiv.org/abs/2511.00279) [![Code-GitHub][im-code]](https://github.com/meituan-longcat/LongCat-Flash-Omni) [![HF-Model][im-hf]](https://huggingface.co/meituan-longcat/LongCat-Flash-Omni) 🔓
  - _按块交错处理音视频特征，并流式生成语音。_
- **[2025-10]** **InteractiveOmni** - InteractiveOmni: A Unified Omni-modal Model for Audio-Visual Multi-turn Dialogue. [![arXiv-2510.13747](https://img.shields.io/badge/arXiv--2510.13747-b31b1b.svg)](https://arxiv.org/abs/2510.13747) [![Code-GitHub][im-code]](https://github.com/OpenSenseNova/InteractiveOmni) [![HF-Model][im-hf]](https://huggingface.co/sensenova/InteractiveOmni-8B) 🔓
  - _公开的对话接口按轮接收多模态输入，返回文本并可选生成语音。多轮上下文不等于边听边说。_
- [⭐️] **[2025-09]** **Qwen3-Omni** - Qwen3-Omni Technical Report. [![arXiv-2509.17765](https://img.shields.io/badge/arXiv--2509.17765-b31b1b.svg)](https://arxiv.org/abs/2509.17765) [![Code-GitHub][im-code]](https://github.com/QwenLM/Qwen3-Omni) [![HF-Model][im-hf]](https://huggingface.co/Qwen/Qwen3-Omni-30B-A3B-Instruct) [![Docs-Link][im-docs]](https://github.com/QwenLM/Qwen3-Omni/blob/main/cookbooks/audio_function_call.ipynb) 🔓
  - _Instruct 模型流式生成文本和语音。语音函数调用示例输出结构化调用请求，由应用执行。_
- **[2025-09]** **MiMo-Audio** - MiMo-Audio: Audio Language Models are Few-Shot Learners. [![arXiv-2512.23808](https://img.shields.io/badge/arXiv--2512.23808-b31b1b.svg)](https://arxiv.org/abs/2512.23808) [![Website-Link][im-web]](https://huggingface.co/XiaomiMiMo/MiMo-Audio-7B-Base) [![Code-GitHub][im-code]](https://github.com/XiaomiMiMo/MiMo-Audio) [![HF-Model][im-hf]](https://huggingface.co/XiaomiMiMo/MiMo-Audio-7B-Instruct) 🔓
  - _Base 模型通过上下文示例学习音频任务；Instruct 面向口语对话、音频理解和指令引导的语音合成。_
- **[2025-06]** **Stream-Omni** - Stream-Omni: Simultaneous Multimodal Interactions with Large Language-Vision-Speech Model. [![arXiv-2506.13642](https://img.shields.io/badge/arXiv--2506.13642-b31b1b.svg)](https://arxiv.org/abs/2506.13642) [![Code-GitHub][im-code]](https://github.com/ictnlp/Stream-Omni) [![HF-Model][im-hf]](https://huggingface.co/ICTNLP/stream-omni-8b) 🔓
  - _在语音交互中显示输入转写和回复文本。展示这些中间结果与边听边说是不同的能力。_
- **[2025-05]** **VITA-Audio** - VITA-Audio: Fast Interleaved Cross-Modal Token Generation for Efficient Large Speech-Language Model. [![arXiv-2505.03739](https://img.shields.io/badge/arXiv--2505.03739-b31b1b.svg)](https://arxiv.org/abs/2505.03739) [![Code-GitHub][im-code]](https://github.com/VITA-MLLM/VITA-Audio) [![HF-Model][im-hf]](https://huggingface.co/VITA-MLLM/VITA-Audio-Boost) 🔓
  - _交错跨模态 token，加速流式语音应答。_
- **[2025-05]** **Ming-Lite-Omni** - Ming-Lite-Omni / v1.5: Sparse Omni Generation. [![Code-GitHub][im-code]](https://github.com/inclusionAI/Ming) [![HF-Model][im-hf]](https://huggingface.co/inclusionAI/Ming-Lite-Omni) 🔓
  - _Ming 系列稀疏 Omni 生成模型。_
- **[2025-04] [ACL'25]** **LLaMA-Omni2** - LLaMA-Omni2: LLM-based Real-time Spoken Chatbot with Autoregressive Streaming Speech Synthesis. [![arXiv-2505.02625](https://img.shields.io/badge/arXiv--2505.02625-b31b1b.svg)](https://arxiv.org/abs/2505.02625) [![Code-GitHub][im-code]](https://github.com/ictnlp/LLaMA-Omni2) [![HF-Model][im-hf]](https://huggingface.co/ICTNLP/LLaMA-Omni2-7B-Bilingual) 🔓
  - _将 Qwen2.5-Instruct（0.5B–32B）与自回归流式语音解码器结合。权重仅供非商业学术研究使用。_
- **[2025-04]** **Kimi-Audio** - Kimi-Audio: Audio Foundation Models for Understanding and Generation. [![Code-GitHub][im-code]](https://github.com/MoonshotAI/Kimi-Audio) [![HF-Model][im-hf]](https://huggingface.co/moonshotai/Kimi-Audio-7B-Instruct) 🔓
  - _面向语音理解与生成的音频基础模型。_
- **[2025-03]** **Qwen2.5-Omni** - Qwen2.5-Omni Technical Report. [![arXiv-2503.20215](https://img.shields.io/badge/arXiv--2503.20215-b31b1b.svg)](https://arxiv.org/abs/2503.20215) [![Code-GitHub][im-code]](https://github.com/QwenLM/Qwen2.5-Omni) [![HF-Model][im-hf]](https://huggingface.co/Qwen/Qwen2.5-Omni-7B) [![Blog-Link][im-blog]](https://qwenlm.github.io/blog/qwen2.5-omni/) 🔓
  - _Talker 根据 Thinker 的文本和隐状态流式生成语音 token。两者是同一模型的组成部分，并非两个独立的对话智能体。_
- **[2025-02]** **Baichuan-Audio** - Baichuan-Audio: A Unified Framework for End-to-End Speech Interaction. [![arXiv-2502.17239](https://img.shields.io/badge/arXiv--2502.17239-b31b1b.svg)](https://arxiv.org/abs/2502.17239) [![Code-GitHub][im-code]](https://github.com/baichuan-inc/Baichuan-Audio) [![HF-Model][im-hf]](https://huggingface.co/baichuan-inc/Baichuan-Audio-Instruct) 🔓
  - _交错生成对齐的文本与音频 token，采用独立的音频预测头和流匹配解码器。_
- **[2025-01]** **VITA-1.5** - VITA-1.5: Towards GPT-4o Level Real-Time Vision and Speech Interaction. [![arXiv-2501.01957](https://img.shields.io/badge/arXiv--2501.01957-b31b1b.svg)](https://arxiv.org/abs/2501.01957) [![Code-GitHub][im-code]](https://github.com/VITA-MLLM/VITA) [![HF-Model][im-hf]](https://huggingface.co/VITA-MLLM/VITA-1.5) 🔓
  - _升级双模型 Omni 交互，支持流式语音与视觉。_
- **[2025-01] [NeurIPS'25]** **OpenOmni** - OpenOmni: Advancing Open-Source Omnimodal Large Language Models with Progressive Multimodal Alignment and Real-Time Self-Aware Emotional Speech Synthesis. [![arXiv-2501.04561](https://img.shields.io/badge/arXiv--2501.04561-b31b1b.svg)](https://arxiv.org/abs/2501.04561) [![Code-GitHub][im-code]](https://github.com/RainBowLuoCS/OpenOmni) [![HF-Model][im-hf]](https://huggingface.co/Tongyi-ConvAI/OpenOmni) 🔓
  - _将图像与语音输入对齐到文本模型，合成带情感的语音。公开权重含 Qwen2、模态投影层与自回归语音生成器。_
- **[2025-01]** **MiniCPM-o 2.6** - MiniCPM-o 2.6 Release. [![Code-GitHub][im-code]](https://github.com/OpenBMB/MiniCPM-o) [![HF-Model][im-hf]](https://huggingface.co/openbmb/MiniCPM-o-2_6) [![Docs-Link][im-docs]](https://openbmb.cn/docs/en/changelog) 🔓
  - _支持流式音视频输入与语音回复，不应将 4.5 的原生同时听说能力追溯到 2.6。_
- **[2025-01]** **Baichuan-Omni-1.5** - Baichuan-Omni-1.5: Multimodal Omni Models with Speech Generation. [![Code-GitHub][im-code]](https://github.com/baichuan-inc/Baichuan-Omni-1.5) [![HF-Model][im-hf]](https://huggingface.co/baichuan-inc/Baichuan-Omni-1d5) 🔓
  - _Omni 多模态模型，支持语音生成与流式输出。_
- **[2024-12] [ICCV'25]** **Lyra** - Lyra: An Efficient and Speech-Centric Framework for Omni-Cognition. [![arXiv-2412.09501](https://img.shields.io/badge/arXiv--2412.09501-b31b1b.svg)](https://arxiv.org/abs/2412.09501) [![Website-Link][im-web]](https://huggingface.co/zszhong/Lyra_Mini_3B) [![Code-GitHub][im-code]](https://github.com/JIA-Lab-research/Lyra) [![HF-Model][im-hf]](https://huggingface.co/zszhong/Lyra_Base_9B) 🔓
  - _Mini（3B）和 Base（9B）可同步流式生成文本与语音，这不等同于在说话时持续听取用户输入。_
- **[2024-10]** **Mini-Omni2** - Mini-Omni2: Towards Open-source GPT-4o with Vision, Speech and Duplex Capabilities. [![arXiv-2410.11190](https://img.shields.io/badge/arXiv--2410.11190-b31b1b.svg)](https://arxiv.org/abs/2410.11190) [![Code-GitHub][im-code]](https://github.com/gpt-omni/mini-omni2) [![HF-Model][im-hf]](https://huggingface.co/gpt-omni/mini-omni2) 🔓
  - _演示通过特定口头停止指令打断播报，不等同于在自然重叠语音中自主判断轮次。_
- **[2024-10]** **GLM-4-Voice** - GLM-4-Voice: Towards Intelligent and Human-Like End-to-End Spoken Chatbot. [![arXiv-2412.02612](https://img.shields.io/badge/arXiv--2412.02612-b31b1b.svg)](https://arxiv.org/abs/2412.02612) [![Code-GitHub][im-code]](https://github.com/zai-org/GLM-4-Voice) [![HF-Model][im-hf]](https://huggingface.co/zai-org/glm-4-voice-9b) 🔓
  - _9B 对话模型交错生成回复的文本和语音 token，再由独立的流式解码器合成音频。_
- **[2024-09]** **MIO** - MIO: A Foundation Model on Multimodal Tokens. [![arXiv-2409.17692](https://img.shields.io/badge/arXiv--2409.17692-b31b1b.svg)](https://arxiv.org/abs/2409.17692) [![Code-GitHub][im-code]](https://github.com/MIO-Team/MIO) [![HF-Model][im-hf]](https://huggingface.co/m-a-p/MIO-7B-Instruct) 🔓
  - _交错多模态 token 基础模型，含语音。_
- **[2024-09]** **LLaMA-Omni** - LLaMA-Omni: Seamless Speech Interaction with Large Language Models. [![arXiv-2409.06666](https://img.shields.io/badge/arXiv--2409.06666-b31b1b.svg)](https://arxiv.org/abs/2409.06666) [![Code-GitHub][im-code]](https://github.com/ictnlp/LLaMA-Omni) [![HF-Model][im-hf]](https://huggingface.co/ICTNLP/Llama-3.1-8B-Omni) 🔓
  - _根据语音指令并行生成文本和语音回复。公开权重仅供非商业学术研究使用。_
- **[2024-09]** **EMOVA** - EMOVA: Empowering Language Models to See, Hear and Speak with Vivid Emotions. [![arXiv-2409.18042](https://img.shields.io/badge/arXiv--2409.18042-b31b1b.svg)](https://arxiv.org/abs/2409.18042) [![Website-Link][im-web]](https://huggingface.co/Emova-ollm/emova_speech_tokenizer_hf) [![Code-GitHub][im-code]](https://github.com/emova-ollm/EMOVA) [![HF-Model][im-hf]](https://huggingface.co/Emova-ollm/emova-qwen-2-5-7b-hf) 🔓
  - _使用独立的语音分词器，支持在中英文语音回复中控制说话人、音高和情感。_
- **[2024-02] [TACL'25]** **SpiritLM** - Spirit LM: Interleaved Spoken and Written Language Model. [![arXiv-2402.05755](https://img.shields.io/badge/arXiv--2402.05755-b31b1b.svg)](https://arxiv.org/abs/2402.05755) [![Website-Link][im-web]](https://ai.meta.com/resources/models-and-libraries/spirit-lm-downloads/) [![Code-GitHub][im-code]](https://github.com/facebookresearch/spiritlm) [![Docs-Link][im-docs]](https://github.com/facebookresearch/spiritlm/blob/main/checkpoints/README.md) 🧩
  - _交错建模语音与文本 token。推理代码已公开，Base 和 Expressive 权重均需向 Meta 申请并获批。_
- **[2024-02]** **AnyGPT** - AnyGPT: Unified Multimodal LLM with Discrete Sequence Modeling. [![arXiv-2402.12226](https://img.shields.io/badge/arXiv--2402.12226-b31b1b.svg)](https://arxiv.org/abs/2402.12226) [![Code-GitHub][im-code]](https://github.com/OpenMOSS/AnyGPT) [![HF-Model][im-hf]](https://huggingface.co/OpenMOSS-Team/AnyGPT-chat) 🔓
  - _将语音、文本、图像和音乐表示为离散 token 序列进行建模。_

<a id="full-duplex"></a>
## 🔄 2. 全双工交互模型

覆盖能边说边听的系统，以及在对齐通道上建模重叠对话的方法。2.1–2.3 区分外部协调与模型学到的同步机制；仅文本或离线建模的限制见条目。2.4 只记录已披露的同时听说行为，不推测实现。流式输出或支持打断本身并不足以证明全双工。

<a id="duplex-engineered"></a>
### 2.1 Engineered 同步（控制器 / 级联）

- **[2026-12]** **X-Live Dual** - X-Live: Concurrent Speaking and Acting in Real-Time Voice Agents. [![arXiv-2612.14829](https://img.shields.io/badge/arXiv--2612.14829-b31b1b.svg)](https://arxiv.org/abs/2612.14829) [![Website-Link][im-web]](https://hengtaowu.github.io/xlive/) [![Code-GitHub][im-code]](https://github.com/HengtaoWu/xlive) [![HF-Model][im-hf]](https://huggingface.co/HengtaoWu/X-Live-Dual) 🧩
  - _级联语音前台的对话分支与门控工具分支共享预填充，可边说边委派、修改、查看或取消任务。Dual 权重需接受访问条件，Base 可直接获取。_
- **[2026-12]** **RWKV-Duplex** - RWKV-7 Duplex Chinese Voice Assistant with Five-State Turn Control. [![Code-GitHub][im-code]](https://github.com/w1c2j3/RWKV-Duplex) [![HF-Model][im-hf]](https://huggingface.co/RWKV-Agent-Lab/RWKV-Duplex-OpenSource) 🔓
  - _控制与内容两条路径直接读取 SenseVoice 连续特征，无需 ASR 转写。五状态控制器协调 1.5B RWKV 和流式 Qwen3-TTS。_
- **[2026-12]** **L3Voice-4B** - Mid-Layer Speech Alignment: From 2.4-Second Closed-Form Ridge to Local Full-Duplex Tool-Using Voice Agents. [![arXiv-2612.14970](https://img.shields.io/badge/arXiv--2612.14970-b31b1b.svg)](https://arxiv.org/abs/2612.14970) [![Code-GitHub][im-code]](https://github.com/aswincsekar/l3-voice) [![HF-Model][im-hf]](https://huggingface.co/aswincsekar/L3Voice-4B) 🔓
  - _开放的桥接层将 Whisper 编码特征注入冻结的 Qwen3.5-4B 第三层。本地 MLX 运行时配合系统回声消除处理打断和异步工具调用。_
- **[2026-12]** **Fish Audio Realtime1-Mini** - Realtime1-Mini Audio Reasoning and Tool Calling with Streaming Turn Detection. [![Code-GitHub][im-code]](https://github.com/fishaudio/fish-realtime) [![HF-Model][im-hf]](https://huggingface.co/fishaudio/realtime1-mini-thinker) [![Blog-Link][im-blog]](https://fish.audio/blog/fish-audio-realtime1-mini/) 🔓
  - _开放的 Thinker 直接读取音频，输出文本或工具调用。自部署需配合 ATD 和流式 TTS，托管语音系统则使用独立的 Live 3 模型。_
- **[2026-12]** **Bandera** - Bandera: A Cascaded Multimodal Full-Duplex System with Audio-Visual Turn-Taking. [![arXiv-2612.37717](https://img.shields.io/badge/arXiv--2612.37717-b31b1b.svg)](https://arxiv.org/abs/2612.37717) 📄
  - _VLM 指定要监看的事件，独立视听轮次模型持续决定开口、等待或打断，语音识别和合成由外部模块完成。_
- **[2026-12]** **ALICE / Project Alicization** - Project Alicization Technical Report: Building ALICE, a Modular Full-Duplex AI Companion with Long-Term Memory and Expressive Speech. [![arXiv-2612.28911](https://img.shields.io/badge/arXiv--2612.28911-b31b1b.svg)](https://arxiv.org/abs/2612.28911) [![Code-GitHub][im-code]](https://github.com/kkcc-1/Alicization) [![HF-Model][im-hf]](https://huggingface.co/kkcc-x/Alice-Live) 🧩
  - _可提前起草回复，但等用户交出发言权后才执行外部写操作，长任务通过 ACP 委派。所附权重为 TTS 适配器与风格分类器，并非整个智能体。_
- **[2026-11]** **Resia Fullplex-1 / 1.1** - Resia Fullplex Voice Sessions with Asynchronous Delegation. [![Blog-Link][im-blog]](https://www.resia.ai/blog/fullplex-1) [![Docs-Link][im-docs]](https://docs.resia.ai/concepts/fullplex) 🔒
  - _Fullplex-1 于 11 月 19 日发布。两版均可委派给客户端代码或后台助手。1.1 通过独立 Jev 模型读取近期转写并决定轮次，必要时回退到 v1 控制器。_
- **[2026-10]** **Tyger** - Tyger: Open-Weight Streaming ASR with Full-Duplex Turn Control. [![Website-Link][im-web]](https://www.nineninesix.ai/) [![Code-GitHub][im-code]](https://github.com/nineninesix-ai/tyger-s2s) [![HF-Model][im-hf]](https://huggingface.co/nineninesix/tyger) 🔓
  - _Nemotron 流式 ASR 加 14M 因果 GRU，每 80 ms 判定句末/打断/附和；tyger-s2s 为配套本地语音智能体栈。_
- **[2026-10]** **Eleven Realtime v1 Mini / Max** - ElevenLabs Realtime Speech-to-Speech Models. [![Blog-Link][im-blog]](https://elevenlabs.io/blog/realtime) [![Docs-Link][im-docs]](https://elevenlabs.io/docs/changelog/2026/11/2) 🔒
  - _一个模型 ID 封装调优后的 ASR、轮次控制、LLM 和 TTS 级联。11 月 2 日向所有工作区开放，可用 ElevenAgents 或兼容 Realtime 的 WebSocket。_
- **[2026-10]** **Deepgram Think-Live** - Deepgram Voice Agent with Parallel Conversation and Reasoning Models. [![Blog-Link][im-blog]](https://deepgram.com/blog/voice-agents-that-keep-the-thread) [![Docs-Link][im-docs]](https://developers.deepgram.com/docs/voice-agent-think-live) 🔒
  - _在 STT–LLM–TTS 级联中，`think_live` 负责附和、静默处理与等待时的短句，`think` 同时负责推理与函数调用。_
- [⭐️] **[2026-09]** **Qwen-Audio-3.1-Realtime** - Qwen-Audio-3.1-Realtime: Towards Reliable Agentic Voice Interaction. [![arXiv-2609.25176](https://img.shields.io/badge/arXiv--2609.25176-b31b1b.svg)](https://arxiv.org/abs/2609.25176) [![Website-Link][im-web]](https://qwenaudio.github.io/qwen-audio-3.1-realtime/) [![Blog-Link][im-blog]](https://qwenaudio.github.io/blog/qwen-audio-3-1-realtime/) [![Docs-Link][im-docs]](https://www.alibabacloud.com/help/en/model-studio/qwen-audio-3-1-realtime-flash) 🔒
  - _Plus 与 2026-10-27 新增的 Flash 将轮次控制与回复生成分开。报告中的持续任务 Harness 原型使用 3.0 前台；内置委派见 3.1 Live。_
- **[2026-08]** **LPS-TC** - Enabling Proactive Spoken Turns via a Generalized Style-Aware Full-Duplex Framework. [![arXiv-2608.28630](https://img.shields.io/badge/arXiv--2608.28630-b31b1b.svg)](https://arxiv.org/abs/2608.28630) 📄
  - _风格感知轮次控制器，支持主动发言与立体声数据。_
- **[2026-03]** **DuplexCascade** - DuplexCascade: Full-Duplex Speech-to-Speech Dialogue with VAD-Free Cascaded ASR-LLM-TTS Pipeline and Micro-Turn Optimization. [![arXiv-2603.09180](https://img.shields.io/badge/arXiv--2603.09180-b31b1b.svg)](https://arxiv.org/abs/2603.09180) [![Code-GitHub][im-code]](https://github.com/sbintuitions/DuplexCascade) 🧩
  - _无 VAD 级联双工系统，采用微轮次控制策略。_
- **[2025-12]** **XTalk** - X-Talk: On the Underestimated Potential of Modular Speech-to-Speech Dialogue System. [![arXiv-2512.18706](https://img.shields.io/badge/arXiv--2512.18706-b31b1b.svg)](https://arxiv.org/abs/2512.18706) [![Code-GitHub][im-code]](https://github.com/xcc-zach/xtalk) 🧩
  - _系统级全双工语音交互，工程化同步层。_
- **[2025-09]** **FireRedChat** - FireRedChat: A Pluggable, Full-Duplex Voice Interaction System with Cascaded and Semi-Cascaded Implementations. [![arXiv-2509.06502](https://img.shields.io/badge/arXiv--2509.06502-b31b1b.svg)](https://arxiv.org/abs/2509.06502) [![Website-Link][im-web]](https://fireredteam.github.io/demos/firered_chat/) [![Code-GitHub][im-code]](https://github.com/FireRedTeam/FireRedChat) 🧩
  - _级联/半级联双工，含轮次控制、工具与 LiveKit 部署。_
- **[2025-06]** **CleanS2S** - CleanS2S: Single-file Framework for Proactive Speech-to-Speech Interaction. [![arXiv-2506.01268](https://img.shields.io/badge/arXiv--2506.01268-b31b1b.svg)](https://arxiv.org/abs/2506.01268) [![Code-GitHub][im-code]](https://github.com/opendilab/CleanS2S) 🧩
  - _开放主动/实时语音对话流水线，含双工控制模块。_
- **[2025-05]** **Unmute** - Kyutai Unmute: Low-Latency Modular Speech Interaction Stack. [![Website-Link][im-web]](https://kyutai.org/unmute/) [![Code-GitHub][im-code]](https://github.com/kyutai-labs/unmute) [![Blog-Link][im-blog]](https://kyutai.org/blog/2025-07-03-tts-unmute-open-source/) 🧩
  - _流式语音识别判断用户何时交出话轮，文本大模型尚未生成完回复时即可开始语音合成。2025 年 5 月 22 日公布，7 月 3 日开放代码。_
- **[2025-05]** **NeMo SpeechLM2 Duplex** - NeMo SpeechLM2: SALM, DuplexS2S, DuplexSTT and EAR TTS Recipes. [![Code-GitHub][im-code]](https://github.com/NVIDIA/NeMo) [![Docs-Link][im-docs]](https://docs.nvidia.com/nemo/speech/nightly/speechlm2/models.html) 🧩
  - _NeMo 双工 S2S/STT 流水线与语音语言智能体配方。_
- **[2025-02]** **LLM-DM** - LLM-Enhanced Dialogue Management for Full-Duplex Spoken Dialogue Systems. [![arXiv-2502.14145](https://img.shields.io/badge/arXiv--2502.14145-b31b1b.svg)](https://arxiv.org/abs/2502.14145) 📄
  - _0.5B 对话管理器预测说/听 token，区分有意打断。_
- **[2025-02]** **FlexDuo** - FlexDuo: A Pluggable System for Enabling Full-Duplex Capabilities in Speech Dialogue Systems. [![arXiv-2502.13472](https://img.shields.io/badge/arXiv--2502.13472-b31b1b.svg)](https://arxiv.org/abs/2502.13472) 📄
  - _可插拔双工控制器，与底层对话模型解耦。_
- **[2025-01]** **VITA-1.5** - VITA-1.5: Towards GPT-4o Level Real-Time Vision and Speech Interaction. [![arXiv-2501.01957](https://img.shields.io/badge/arXiv--2501.01957-b31b1b.svg)](https://arxiv.org/abs/2501.01957) [![Code-GitHub][im-code]](https://github.com/VITA-MLLM/VITA) [![HF-Model][im-hf]](https://huggingface.co/VITA-MLLM/VITA-1.5) 🔓
  - _升级双模型 Omni 交互，支持流式语音与视觉。_
- **[2025-01]** **Interrupt Handling** - Interruption Handling for Conversational Robots. [![arXiv-2501.01568](https://img.shields.io/badge/arXiv--2501.01568-b31b1b.svg)](https://arxiv.org/abs/2501.01568) 📄
  - _面向工程化双工机器人对话的LLM打断分类器。_
- **[2024-11]** **Freeze-Omni** - Freeze-Omni: A Smart and Low Latency Speech-to-speech Dialogue Model with Frozen LLM. [![arXiv-2411.00774](https://img.shields.io/badge/arXiv--2411.00774-b31b1b.svg)](https://arxiv.org/abs/2411.00774) [![Code-GitHub][im-code]](https://github.com/VITA-MLLM/Freeze-Omni) [![HF-Model][im-hf]](https://huggingface.co/VITA-MLLM/Freeze-Omni) 🔓
  - _结合外部语音起点检测与学得的三状态分块分类器。公开语音模块需另配 Qwen2-7B-Instruct 主干。_
- **[2024-08]** **VITA** - VITA: Towards Open-Source Interactive Omni Multimodal LLM. [![arXiv-2408.05211](https://img.shields.io/badge/arXiv--2408.05211-b31b1b.svg)](https://arxiv.org/abs/2408.05211) [![Code-GitHub][im-code]](https://github.com/VITA-MLLM/VITA) [![HF-Model][im-hf]](https://huggingface.co/VITA-MLLM/VITA) 🔓
  - _两个实例交替承担监听与生成。初代 VITA 输出文本，通过外部 TTS 合成口语回复。_
- **[2024-05] [NeurIPS'24]** **Neural-FSM** - A Full-duplex Speech Dialogue Scheme Based On Large Language Models. [![arXiv-2405.19487](https://img.shields.io/badge/arXiv--2405.19487-b31b1b.svg)](https://arxiv.org/abs/2405.19487) 📄
  - _神经有限状态机控制器协调级联模块的说/听状态。_
- **[2022-05] [KDD'22]** **Duplex Conversation** - Duplex Conversation: Towards Human-like Interaction in Spoken Dialogue Systems. [![arXiv-2205.15060](https://img.shields.io/badge/arXiv--2205.15060-b31b1b.svg)](https://arxiv.org/abs/2205.15060) 📄
  - _早期工业双工对话系统，工程化打断与附和。_

<a id="duplex-multistream"></a>
### 2.2 Learned 同步：多流 / 双通道

- **[2026-12]** **Skydive Duo** - Skydive Duo: Bridge, Don't Swallow -- Differentiable Latent Bridging for Drift-Free Multimodality and Full-Duplex Speech. [![arXiv-2612.27098](https://img.shields.io/badge/arXiv--2612.27098-b31b1b.svg)](https://arxiv.org/abs/2612.27098) [![Website-Link][im-web]](https://skywalker-yqz.github.io/SkydiveDuo/) [![Code-GitHub][im-code]](https://github.com/Skywalker-yqz/SkydiveDuo) [![HF-Model][im-hf]](https://huggingface.co/Skywalker0410/SkydiveDuo) 🔓
  - _四路同步流分别维护历史，通过逐层隐表示桥接共享冻结 LLM 和语音塔。公开权重不含已撤回的 15B 版本。_
- **[2026-12]** **Manushya-7B / SAIL** - Manushya-7B: Full-Duplex Spoken Dialogue in Hindi. [![arXiv-2612.40799](https://img.shields.io/badge/arXiv--2612.40799-b31b1b.svg)](https://arxiv.org/abs/2612.40799) [![HF-Model][im-hf]](https://huggingface.co/LingoIITGN/Manushya-7B) [![Data-Link][im-data]](https://huggingface.co/datasets/LingoIITGN/SAIL) 🔓
  - _Moshi 式印地语对话模型。SAIL 公开了 16,503 小时训练语料中的 1,000 小时；来自真实网络对话的说话人分离，并非独立麦克风分轨录制。_
- **[2026-12]** **Haru-4B / Haru-122B-A10B Preview** - Haru Multilingual Full-Duplex Continuous Spoken Dialogue Models. [![Website-Link][im-web]](https://huggingface.co/higurashi-ai/Haru-4B) [![Code-GitHub][im-code]](https://github.com/higurashi-ai/Haru) [![HF-Model][im-hf]](https://huggingface.co/higurashi-ai/Haru-122B-A10B-Preview) 🔓
  - _11 月的 4B 基座与 12 月的 MoE 预览版均以 7.5 Hz 融合用户语音、模型语音与文本；MeanFlow 头预测连续音频隐变量，而非离散 codec token。_
- **[2026-12]** **Duplex-Qwen3-4B** - Duplex-Qwen3-4B: A Full-Duplex Language Model That Listens While It Speaks. [![arXiv-2612.28729](https://img.shields.io/badge/arXiv--2612.28729-b31b1b.svg)](https://arxiv.org/abs/2612.28729) [![HF-Model][im-hf]](https://huggingface.co/aradhye/duplex-qwen3-4b) [![Data-Link][im-data]](https://huggingface.co/datasets/aradhye/duplex-conversations) 🔓
  - _两路定时文本流，每 80 ms 输出一个 token 或静默。发布的是 Qwen3 适配器和时机预测头，不含语音编码器或合成器；评测使用合成对话和自对话。_
- [⭐️] **[2026-12]** **AmphionLive-1.0** - AmphionLive: An Open-Source Full-Duplex Voice Interaction Agent. [![arXiv-2612.13684](https://img.shields.io/badge/arXiv--2612.13684-b31b1b.svg)](https://arxiv.org/abs/2612.13684) [![Website-Link][im-web]](https://amphionlive.github.io/) [![Code-GitHub][im-code]](https://github.com/AmphionTeam/AmphionLive) [![HF-Model][im-hf]](https://huggingface.co/AmphionLive/AmphionLive-1.0-9B) [![Data-Link][im-data]](https://huggingface.co/datasets/AmphionLive/EmiliaDuplex) 🔓
  - _即使文本已经生成完毕，让话预测头仍每 80 ms 检查一次打断。Thinker 可直接调工具或委派长任务给后台智能体；流式 Talker 独立合成语音。_
- **[2026-10]** **RUBATO** - RUBATO: Decoupled Clocks Allow Full-Duplex Models to Think as Fast as They Can. [![arXiv-2610.14299](https://img.shields.io/badge/arXiv--2610.14299-b31b1b.svg)](https://arxiv.org/abs/2610.14299) 📄
  - _多流位置编码配独立时钟，思考流可按硬件自适应速率解码，实时音频流保持稳定。_
- **[2026-10]** **DiffuPlex** - DiffuPlex: Accelerating Full-Duplex Spoken Dialog Models via Rolling Masked Diffusion. [![arXiv-2610.12214](https://img.shields.io/badge/arXiv--2610.12214-b31b1b.svg)](https://arxiv.org/abs/2610.12214) [![Website-Link][im-web]](https://diffuplex.github.io/) 📄
  - _滚动掩码扩散在一次骨干前向中预测多帧用户/助手未来；与 NVIDIA Diffuplex（离散扩散）不同。_
- **[2026-09]** **StepAudio 3 Realtime** - StepAudio 3 Realtime Technical Report. [![arXiv-2609.14005](https://img.shields.io/badge/arXiv--2609.14005-b31b1b.svg)](https://arxiv.org/abs/2609.14005) [![Website-Link][im-web]](https://platform.stepfun.ai/docs/en/announcements/stepaudio-3-release) [![Blog-Link][im-blog]](https://static.stepfun.com/blog/stepaudio3/realtime/) [![Docs-Link][im-docs]](https://platform.stepfun.ai/docs/en/guides/models/stepaudio-3-realtime) 🔒
  - _双路语音、边说边推理与异步任务执行。`stepaudio-3-realtime` 于 2026-12-18 正式上线，`-preview` 旧 ID 计划于 2026-12-31（UTC+8）停用。_
- **[2026-09]** **SteerDuplex** - SteerDuplex: Steerable Duplex Speech Dialogue Models. [![arXiv-2609.12623](https://img.shields.io/badge/arXiv--2609.12623-b31b1b.svg)](https://arxiv.org/abs/2609.12623) [![Website-Link][im-web]](https://github.com/Utkarsh4430/SteerDuplex) 📄
  - _可控 Moshi 系双工模型，可引导对话行为。_
- **[2026-09]** **NemotronLabs VoiceChat 11B** - NemotronLabs VoiceChat: An Open Full-duplex Speech-to-Speech Model with Tool Calling Capabilities. [![arXiv-2609.21967](https://img.shields.io/badge/arXiv--2609.21967-b31b1b.svg)](https://arxiv.org/abs/2609.21967) [![Code-GitHub][im-code]](https://github.com/NVIDIA-NeMo/Speech/tree/nemotron-labs-voicechat) [![HF-Model][im-hf]](https://huggingface.co/nvidia/NVIDIA-NemotronLabs-VoiceChat-11B) 🔓
  - _流式编码器连接并行的助手文本头与函数调用头；辅助 RNN-T 转写用户语音，流式 TTS 合成回复。_
- **[2026-09]** **MultiTalk** - MultiTalk: Scaling Full-Duplex Speech Models to Long, Multi-Party, Bilingual Conversation. [![arXiv-2609.36903](https://img.shields.io/badge/arXiv--2609.36903-b31b1b.svg)](https://arxiv.org/abs/2609.36903) 📄
  - _将全双工语音模型扩展到长多方对话。_
- **[2026-07] [ACL'26]** **Lychee-FD** - Hierarchical Acoustic-Semantic Modeling: Modality Separation and Semantic Coherence for Full-Duplex SLMs. [![arXiv-2607.06540](https://img.shields.io/badge/arXiv--2607.06540-b31b1b.svg)](https://arxiv.org/abs/2607.06540) [![Code-GitHub][im-code]](https://github.com/HITsz-TMG/Lychee-FD) [![HF-Model][im-hf]](https://huggingface.co/HIT-TMG/Lychee-FD) 🔓
  - _在深层网络中分离声学与语义参数，减少语音建模与语言推理之间的干扰。_
- **[2026-04] [ICML'26]** **MoshiRAG** - MoshiRAG: Asynchronous Knowledge Retrieval for Full-Duplex Speech Language Models. [![arXiv-2604.12928](https://img.shields.io/badge/arXiv--2604.12928-b31b1b.svg)](https://arxiv.org/abs/2604.12928) [![Code-GitHub][im-code]](https://github.com/kyutai-labs/moshi-rag) [![HF-Model][im-hf]](https://huggingface.co/kyutai/moshika-rag-pytorch-bf16) [![Blog-Link][im-blog]](https://kyutai.org/blog/2026-04-30-moshi-rag/) 🔓
  - _检索 token 在说话时触发异步查询，参考文本编码器将结果注入当前回复。公开权重仅覆盖前台，检索后端另配。_
- [⭐️] **[2026-02]** **PersonaPlex** - PersonaPlex: Voice and Role Control for Full Duplex Conversational Speech Models. [![arXiv-2602.06053](https://img.shields.io/badge/arXiv--2602.06053-b31b1b.svg)](https://arxiv.org/abs/2602.06053) [![Website-Link][im-web]](https://research.nvidia.com/labs/adlr/personaplex/) [![Code-GitHub][im-code]](https://github.com/NVIDIA/personaplex) [![HF-Model][im-hf]](https://huggingface.co/nvidia/personaplex-7b-v1) 🧩
  - _Moshi 式双通道对话，文本提示控制角色，音频提示指定音色。代码公开，获取 Hugging Face 权重需登录并接受 NVIDIA Open Model License。_
- **[2026-02] [IWSDS'26]** **LLM-jp-Moshi** - Effects of Dialogue Corpora Properties on Fine-Tuning a Moshi-Based Spoken Dialogue Model. [![Website-Link][im-web]](https://llm-jp.github.io/llm-jp-moshi/) [![HF-Model][im-hf]](https://huggingface.co/llm-jp/llm-jp-moshi-v1) [![Blog-Link][im-blog]](https://www.nii.ac.jp/news/release/2026/0225.html) [![Docs-Link][im-docs]](https://aclanthology.org/2026.iwsds-1.10/) 🔓
  - _LLM-jp 于 2026 年 2 月发布的日语 Moshi 适配版，配套研究比较不同训练语料对停顿、话轮间隔和重叠发言的影响。_
- **[2026-01] [ACL Findings'26]** **F-Actor** - F-Actor: Controllable Conversational Behaviour in Full-Duplex Models. [![arXiv-2601.11329](https://img.shields.io/badge/arXiv--2601.11329-b31b1b.svg)](https://arxiv.org/abs/2601.11329) [![Website-Link][im-web]](https://huggingface.co/JSALT2026-Conv-AI-Simulator/f-actor-mimi-behavior-sd) [![Code-GitHub][im-code]](https://github.com/MaikeZuefle/f-actor) [![HF-Model][im-hf]](https://huggingface.co/maikezu/f-actor) [![Docs-Link][im-docs]](https://arxiv.org/abs/2609.29418) 🔓
  - _指令控制谁先开口、附和与打断的频率。原版使用 NanoCodec，只支持离线推理；后续工作换用因果 Mimi 才支持流式推理。_
- **[2025-11]** **AV-Dialog** - AV-Dialog: Spoken Dialogue Models with Audio-Visual Input. [![arXiv-2511.11124](https://img.shields.io/badge/arXiv--2511.11124-b31b1b.svg)](https://arxiv.org/abs/2511.11124) 📄
  - _音视频口语对话，用视觉线索扩展双工聆听。_
- **[2025-09] [ICASSP'26]** **KAME** - KAME: Tandem Architecture for Enhancing Knowledge in Real-Time Speech-to-Speech Conversational AI. [![arXiv-2510.02327](https://img.shields.io/badge/arXiv--2510.02327-b31b1b.svg)](https://arxiv.org/abs/2510.02327) [![Website-Link][im-web]](https://pub.sakana.ai/kame/) [![Code-GitHub][im-code]](https://github.com/SakanaAI/kame) [![HF-Model][im-hf]](https://huggingface.co/SakanaAI/kame) 🔓
  - _开放的 Moshi 前台先开始回答，外部专家模型并行生成指导文本。参考系统需另配 ASR 和专家服务。_
- **[2025-06] [ICML'25]** **NTPP** - NTPP: Generative Speech Language Modeling for Dual-Channel Spoken Dialogue via Next-Token-Pair Prediction. [![arXiv-2506.00975](https://img.shields.io/badge/arXiv--2506.00975-b31b1b.svg)](https://arxiv.org/abs/2506.00975) [![Code-GitHub][im-code]](https://github.com/Chaos96/NTPP) [![HF-Model][im-hf]](https://huggingface.co/aigc-x/NTPP-0.5B) 🔓
  - _下一对 token 目标联合预测双通道语音 token。_
- **[2025-06]** **J-Moshi** - Towards a Japanese Full-duplex Spoken Dialogue System. [![arXiv-2506.02979](https://img.shields.io/badge/arXiv--2506.02979-b31b1b.svg)](https://arxiv.org/abs/2506.02979) [![Website-Link][im-web]](https://nu-dialogue.github.io/j-moshi/) [![Code-GitHub][im-code]](https://github.com/nu-dialogue/moshi-finetune) [![HF-Model][im-hf]](https://huggingface.co/nu-dialogue/j-moshi) 🔓
  - _日语 Moshi 系双流全双工口语对话模型。_
- **[2025-05]** **Voila** - Voila: Voice-Language Foundation Models for Real-Time Autonomous Interaction and Voice Role-Play. [![arXiv-2505.02707](https://img.shields.io/badge/arXiv--2505.02707-b31b1b.svg)](https://arxiv.org/abs/2505.02707) [![Code-GitHub][im-code]](https://github.com/maitrix-org/Voila) [![HF-Model][im-hf]](https://huggingface.co/maitrix-org/Voila-autonomous-preview) 🔓
  - _Autonomous 预览版融合并行流的嵌入表示，实现同时听说。不能据此推断 Base 或 Chat 也有同样的交互能力。_
- **[2025-05] [Interspeech'25]** **SALM-Duplex** - SALM-Duplex: Efficient and Direct Duplex Modeling for Speech-to-Speech Language Model. [![arXiv-2505.15670](https://img.shields.io/badge/arXiv--2505.15670-b31b1b.svg)](https://arxiv.org/abs/2505.15670) [![Code-GitHub][im-code]](https://github.com/NVIDIA/NeMo) [![Docs-Link][im-docs]](https://docs.nvidia.com/nemo/speech/nightly/speechlm2/models.html) 🧩
  - _非对称用户/助手通道的直接双工语音语言模型。_
- **[2025-05]** **DuplexS2S** - NeMo SpeechLM2 DuplexS2S Model. [![Code-GitHub][im-code]](https://github.com/NVIDIA/NeMo) [![Docs-Link][im-docs]](https://docs.nvidia.com/nemo/speech/nightly/speechlm2/models.html) 🧩
  - _直接语音到语音模型，共享主干并分别预测文本和音频 token。区别于 DuplexSTT 与 EAR-TTS 的级联。_
- **[2025-03] [CVPR'26]** **MoshiVis** - Vision-Speech Models: Teaching Speech Models to Converse about Images. [![arXiv-2503.15633](https://img.shields.io/badge/arXiv--2503.15633-b31b1b.svg)](https://arxiv.org/abs/2503.15633) [![Website-Link][im-web]](https://kyutai.org/moshivis/) [![Code-GitHub][im-code]](https://github.com/kyutai-labs/moshivis) [![HF-Model][im-hf]](https://huggingface.co/kyutai/moshika-vis-pytorch-bf16) 🔓
  - _通过门控交叉注意力，Moshi 可在边听边说的双工对话中讨论一张图片。权重已包含视觉编码器。_
- **[2025-02]** **DuplexMamba** - DuplexMamba: Enhancing Real-time Speech Conversations with Duplex and Streaming Capabilities. [![arXiv-2502.11123](https://img.shields.io/badge/arXiv--2502.11123-b31b1b.svg)](https://arxiv.org/abs/2502.11123) [![Code-GitHub][im-code]](https://github.com/khfs/DuplexMamba) [![HF-Model][im-hf]](https://huggingface.co/Xiangyu1/DuplexMamba) 🔓
  - _状态空间双工口语对话，高效双流处理。_
- **[2025-01]** **RTS2S-DG** - Real-Time Textless Dialogue Generation. [![arXiv-2501.04877](https://img.shields.io/badge/arXiv--2501.04877-b31b1b.svg)](https://arxiv.org/abs/2501.04877) [![Code-GitHub][im-code]](https://github.com/mailong25/rts2s-dg) 🧩
  - _无文本实时双流语音对话生成系统。_
- **[2024-11]** **Hertz-dev** - Hertz-dev: An Open Full-Duplex Audio Foundation Model. [![Code-GitHub][im-code]](https://github.com/Standard-Intelligence/hertz-dev) [![HF-Model][im-hf]](https://huggingface.co/si-pbc/hertz-dev) [![Blog-Link][im-blog]](https://si.inc/posts/hertz-dev/) 🔓
  - _用于双向语音的纯音频自回归基座，并非经过指令微调的语音助手。_
- **[2024-10] [NeurIPS 2024 Workshop]** **Parrot** - Parrot: Autoregressive Spoken Dialogue Language Modeling with Decoder-only Transformers. [![Website-Link][im-web]](https://neurips.cc/virtual/2024/workshop/84706) [![Docs-Link][im-docs]](https://openreview.net/forum?id=Ttndg2Jl5F) 📄
  - _先在单通道音频上预训练，再在对话微调时对两个说话人通道的时间对齐 token 做成对预测。_
- [⭐️] **[2024-09] [ICLR'25]** **Moshi** - Moshi: a speech-text foundation model for real-time dialogue. [![arXiv-2410.00037](https://img.shields.io/badge/arXiv--2410.00037-b31b1b.svg)](https://arxiv.org/abs/2410.00037) [![Website-Link][im-web]](https://moshi-chat.kyutai.org/) [![Code-GitHub][im-code]](https://github.com/kyutai-labs/moshi) [![HF-Model][im-hf]](https://huggingface.co/kyutai/moshiko-pytorch-bf16) [![Blog-Link][im-blog]](https://kyutai.org/blog/2024-09-18-moshi-release/) 🔓
  - _分层 RQ-Transformer 并行用户/系统音频流，原生全双工；以 Moshiko（男声）与 Moshika（女声）两个权重发布。_
- **[2024-09]** **MiniCPM-Duo / DUO** - Enabling Real-Time Conversations with Minimal Training Costs. [![arXiv-2409.11727](https://img.shields.io/badge/arXiv--2409.11727-b31b1b.svg)](https://arxiv.org/abs/2409.11727) [![Docs-Link][im-docs]](https://aclanthology.org/2025.ccl-1.85/) 📄
  - _通过通道复用并行解码输入与回复文本，区别于 MiniCPM-Duplex 的时分复用，也不同于 MiniCPM-o。_
- **[2024-08] [AAAI'25]** **LSLM** - Language Model Can Listen While Speaking. [![arXiv-2408.02622](https://img.shields.io/badge/arXiv--2408.02622-b31b1b.svg)](https://arxiv.org/abs/2408.02622) [![Website-Link][im-web]](https://doi.org/10.1609/aaai.v39i23.34665) 📄
  - _流式聆听编码器与自回归发声通道同时向解码器提供输入，检测到打断时可用 IRQ token 提前停止发声。_
- [⭐️] **[2022-03]** **dGSLM** - Generative Spoken Dialogue Language Modeling. [![arXiv-2203.16502](https://img.shields.io/badge/arXiv--2203.16502-b31b1b.svg)](https://arxiv.org/abs/2203.16502) [![Website-Link][im-web]](https://dl.fbaipublicfiles.com/textless_nlp/dgslm/checkpoints/speech_dlm/speech_dlm_base.pt) [![Code-GitHub][im-code]](https://github.com/facebookresearch/fairseq/tree/main/examples/textless_nlp/dgslm) 🔓
  - _两个 Transformer 塔通过交叉注意力并行生成双方的语音单元流，可生成重叠发言和笑声。_

<a id="duplex-tdm"></a>
### 2.3 Learned 同步：时分复用 / 分块 / 状态 Token

- **[2026-12]** **Sage-Interaction** - Sage-Interaction, an Omni Interaction Model with Agentic Task Delegation. [![arXiv-2612.02084](https://img.shields.io/badge/arXiv--2612.02084-b31b1b.svg)](https://arxiv.org/abs/2612.02084) [![Website-Link][im-web]](https://internlm.github.io/Sage-Interaction/) [![Code-GitHub][im-code]](https://github.com/InternLM/Sage-Interaction) [![HF-Model][im-hf]](https://huggingface.co/internlm/Sage-Interaction) 🔓
  - _9B 前台按秒处理视听流，选择听、说或委派。后台只看到任务请求，带任务 ID 的结果以工具消息回流，由前台择机播报。_
- [⭐️] **[2026-12]** **MiniCPM-o 5.5** - MiniCPM-o 5.5 Full-Duplex Omni Agent with OmniAgent-Flow. [![Website-Link][im-web]](https://github.com/OpenBMB/MiniCPM-o) [![Docs-Link][im-docs]](https://platform.modelbest.cn/console/docs/api/o5_5) 🔒
  - _OmniAgent-Flow 用时分复用交错调度语音、推理与工具调用。需显式开启 `fc_duplex: true` 才支持工具和外部事件。12 月 23 日发布的是 API，另有开放运行时 CPM-o Desktop。_
- **[2026-12]** **LiveAct** - LiveAct: A Lightweight Agentic Full-Duplex Speech-to-Speech Framework. [![arXiv-2612.32383](https://img.shields.io/badge/arXiv--2612.32383-b31b1b.svg)](https://arxiv.org/abs/2612.32383) [![Code-GitHub][im-code]](https://github.com/ictnlp/LiveAct) [![HF-Model][im-hf]](https://huggingface.co/ICTNLP/LiveAct) 🔓
  - _一秒一轮，将不播报的任务描述交给后台解析工具参数，结果在分块边界回流。开放的是 MiniCPM-o 4.5 的 LoRA 与音频投影层权重。_
- [⭐️] **[2026-12]** **Inkling Interaction** - Thinking Machines Lab Inkling Interaction. [![Blog-Link][im-blog]](https://thinkingmachines.ai/news/inkling-interaction/) 🔒
  - _每个 200 ms 微轮次都可分出并行解码分支，直接调工具或管理多个后台会话，结果并回实时流。美国区体验开放，API 仅向部分合作方预览。_
- **[2026-12]** **D2-Omni** - Can Your Large Language Model Play Rock Paper Scissors with You? [![arXiv-2612.31981](https://img.shields.io/badge/arXiv--2612.31981-b31b1b.svg)](https://arxiv.org/abs/2612.31981) [![Website-Link][im-web]](https://penguinfish1688.github.io/D2-Omni/) [![HF-Model][im-hf]](https://huggingface.co/penguinfish1688/D2-Omni-mix-v2-step3000) 🔓
  - _在 D2 的 80 ms 语音更新周期上接入每秒一帧的视觉流。链接为实验权重，尚未确认与论文评测版本完全一致。_
- **[2026-11]** **ZPFly-Omni** - ZPFly-Omni Streaming Multimodal Dialogue with Spoken Tool Calling. [![HF-Model][im-hf]](https://huggingface.co/AustinZhang/ZPFly-Omni) 🔓
  - _基于 Realtime-Venus-Omni 适配的中英双语模型，在同一前台处理一秒语音块、视觉上下文与工具调用。_
- **[2026-11]** **Speculative Listening** - Decode Before You Hear: Speculative Listening for Chunk-Interleaved Full-Duplex Speech Language Models. [![arXiv-2611.06982](https://img.shields.io/badge/arXiv--2611.06982-b31b1b.svg)](https://arxiv.org/abs/2611.06982) 📄
  - _利用空闲算力假设下一块输入为静音，提前起草输出，待真实音频到达再验证。配套 TickTock-Bench 区分语音和工具调用的解码延迟。_
- [⭐️] **[2026-11]** **Qwen-Audio-3.1-Live** - Qwen-Audio-3.1-Live with Interleaved Speech States and Asynchronous Delegation. [![Website-Link][im-web]](https://help.aliyun.com/zh/model-studio/qwen-audio-live) [![Blog-Link][im-blog]](https://qwenaudio.github.io/blog/qwen-audio-3-1-live/) [![Docs-Link][im-docs]](https://www.alibabacloud.com/help/en/model-studio/qwen-audio-live-client-events) 🔒
  - _`qwen-audio-3.1-live` 是服务 ID。双工前台交错处理音频与助手状态（`session.model=qwen-audio-4.0-realtime-preview`，`turn_detection.type=duplex`）。Client 模式由应用按 `delegation_id` 回传进展与结果，Responses 模式则由服务端投递。_
- **[2026-11]** **Higgs Realtime Duplex** - Higgs Realtime Duplex: Face to Face, Working in the Background. [![Website-Link][im-web]](https://www.boson.ai/higgs-realtime-duplex) [![Blog-Link][im-blog]](https://www.boson.ai/blog/higgs-realtime-duplex) 📄
  - _技术预览，并非 1.5 API。前台按 160 ms 分块对齐语音和视觉事件，既能直接调用工具，也可选择将复杂请求委派给后台。_
- **[2026-11]** **Duopra** - Duopra: From Full-Duplex Conversation to Full-Duplex Agency. [![arXiv-2611.25773](https://img.shields.io/badge/arXiv--2611.25773-b31b1b.svg)](https://arxiv.org/abs/2611.25773) [![Code-GitHub][im-code]](https://github.com/cyChen2003/duopra) [![HF-Model][im-hf]](https://huggingface.co/Chechen123/Duopra) 🧩
  - _同一策略按秒决定轮次状态、说出的词和不发声的动作。后台委派只是同一通道中的可选工具。训练代码公开，权重需接受访问条件。_
- **[2026-11]** **Duo v1** - Duo: A Reciprocal World Model for Full-Duplex Interaction. [![arXiv-2611.15131](https://img.shields.io/badge/arXiv--2611.15131-b31b1b.svg)](https://arxiv.org/abs/2611.15131) [![Website-Link][im-web]](https://duo-v1.github.io/) [![Code-GitHub][im-code]](https://github.com/inclusionAI/Duo) [![HF-Model][im-hf]](https://huggingface.co/inclusionAI/Duo-1.0-causal-base) 🔓
  - _Intent 模型决定如何参与交互，Realization 按因果分块生成音视频，双方可同时行动。与 MiniCPM-Duo 是不同项目。_
- **[2026-11]** **Awaken Full Duplex** - An LLM Is All You Need: Data-Efficient Adaptation to Full-Duplex, Word-Level Spoken Dialogue. [![arXiv-2611.14774](https://img.shields.io/badge/arXiv--2611.14774-b31b1b.svg)](https://arxiv.org/abs/2611.14774) [![Website-Link][im-web]](https://avera-labs.github.io/AwakenFullDuplex-Qwen3Omni/) [![Code-GitHub][im-code]](https://github.com/avera-labs/AwakenFullDuplex-Qwen3Omni) [![HF-Model][im-hf]](https://huggingface.co/openmartdev/AwakenFullDuplex-Qwen3Omni) 🔓
  - _冻结 Qwen3-Omni 主干，每 80 ms 做一次词级时机决策，由独立 Talker 将带时序的词合成为语音。_
- **[2026-10]** **D2** - D2: High-Capability Full-Duplex Spoken Language Models from Half-Duplex Backbones. [![arXiv-2610.17124](https://img.shields.io/badge/arXiv--2610.17124-b31b1b.svg)](https://arxiv.org/abs/2610.17124) [![Website-Link][im-web]](https://d2-duplex-demo.github.io/) 📄
  - _通过无解码器流式适配将半双工 SLM 转为细粒度全双工；Qwen3-Omni-D2 报告 99.2% 轮次 TOR 与 VoiceBench 70.1。_
- **[2026-09]** **SALMONN-duo** - SALMONN-duo: Adaptive Dual-System Coordination for Full-Duplex Voice Agents. [![arXiv-2609.34247](https://img.shields.io/badge/arXiv--2609.34247-b31b1b.svg)](https://arxiv.org/abs/2609.34247) 📄
  - _语音前台以 80 ms 分块交错处理输入输出，按需委派任务并接收异步结果。未核实公开实现或权重。_
- [⭐️] **[2026-09]** **Realtime-Venus** - Realtime-Venus: A full-duplex interaction system with asynchronous delegation. [![arXiv-2609.13814](https://img.shields.io/badge/arXiv--2609.13814-b31b1b.svg)](https://arxiv.org/abs/2609.13814) [![Website-Link][im-web]](https://realtime-venus.github.io/) [![Code-GitHub][im-code]](https://github.com/inclusionAI/Realtime-Venus) [![HF-Model][im-hf]](https://huggingface.co/inclusionAI/Realtime-Venus) 🔓
  - _Audio 与 Omni 是两个独立的 9B 前台，按一秒分块，在同一时间轴处理输入、语音和委派事件；另一控制环异步执行任务。_
- [⭐️] **[2026-09]** **Gander** - Multimodal Duplex Interaction Agent. [![arXiv-2609.08977](https://img.shields.io/badge/arXiv--2609.08977-b31b1b.svg)](https://arxiv.org/abs/2609.08977) [![Website-Link][im-web]](https://omni-interaction-gander.github.io/Omni-Interaction-Agent/) [![Code-GitHub][im-code]](https://github.com/Omni-Interaction-Gander/Omni-Interaction-Agent) [![HF-Model][im-hf]](https://huggingface.co/Gander-Omni/Gander) 🔓
  - _基于 MiniCPM-o 4.5 的前台按秒交错处理视听输入、控制 token 与回复，后台大脑并行处理长任务。_
- **[2026-09]** **AdaptDuplex** - AdaptDuplex: From Static to Adaptive Full-Duplex Spoken Dialogue. [![arXiv-2609.29217](https://img.shields.io/badge/arXiv--2609.29217-b31b1b.svg)](https://arxiv.org/abs/2609.29217) 📄
  - _Qwen3-Omni 上行为token与自适应窗口(SFT+GRPO)。_
- **[2026-08]** **JoyAI-Talker** - JoyAI-Talker: Full-Duplex Speech Interactive Large Model Built for Empathetic Voice Agents. [![arXiv-2608.01119](https://img.shields.io/badge/arXiv--2608.01119-b31b1b.svg)](https://arxiv.org/abs/2608.01119) [![Website-Link][im-web]](https://research.joyai.com/joyai-talker) 📄
  - _Joy-Duplex 用交互状态 token 控制轮次，Thinker 和 Talker 分别处理语义与表达性语音。该模型与 JoyAI-VL-Interaction 权重不同。_
- **[2026-06]** **DuplexOmni** - DuplexOmni: Real-Time Listening, Seeing, Thinking, and Speaking for Full-Duplex Interaction. [![arXiv-2606.09186](https://img.shields.io/badge/arXiv--2606.09186-b31b1b.svg)](https://arxiv.org/abs/2606.09186) [![Code-GitHub][im-code]](https://github.com/MuyeHuang/DuplexOmni) [![HF-Model][im-hf]](https://huggingface.co/MuyeHuang/DuplexOmni) 🔓
  - _流式视听交互层生成语音，可插拔的思考层异步执行复杂推理和工具调用。_
- **[2026-06]** **BayLing-Duplex** - BayLing-Duplex: Native Full-Duplex Speech Dialogue with a Single Autoregressive LLM. [![arXiv-2606.14528](https://img.shields.io/badge/arXiv--2606.14528-b31b1b.svg)](https://arxiv.org/abs/2606.14528) [![Code-GitHub][im-code]](https://github.com/BayLing-Models/BayLing-Duplex) [![HF-Model][im-hf]](https://huggingface.co/BayLing-Models/BayLing-Duplex) 🔓
  - _在同一自回归序列中按块交错用户语音、回复文本与助手语音，以四种对话状态 token 代替独立轮次控制器。_
- **[2026-05]** **TML-Interaction-Small** - Interaction Models: A Scalable Approach to Human-AI Collaboration. [![Blog-Link][im-blog]](https://thinkingmachines.ai/blog/interaction-models/) 🔒
  - _5 月 11 日的研究预览介绍了时间对齐的微轮次和后台推理模型。区别于 12 月的 Inkling Interaction。_
- **[2026-05]** **DuplexSLA** - DuplexSLA: A Full-Duplex Spoken Language Model with Synchronized Speech, Language, and Action. [![arXiv-2605.20755](https://img.shields.io/badge/arXiv--2605.20755-b31b1b.svg)](https://arxiv.org/abs/2605.20755) [![Code-GitHub][im-code]](https://github.com/hyzhang24/DuplexSLA) 🧩
  - _以 160 ms 为单位联合建模用户音频、助手语音和结构化动作。公开资源含 DuplexSLA-Bench，未核实完整模型权重。_
- [⭐️] **[2026-04]** **MiniCPM-o 4.5** - MiniCPM-o 4.5: Towards Real-Time Full-Duplex Omni-Modal Interaction. [![arXiv-2604.27393](https://img.shields.io/badge/arXiv--2604.27393-b31b1b.svg)](https://arxiv.org/abs/2604.27393) [![Code-GitHub][im-code]](https://github.com/OpenBMB/MiniCPM-o) [![HF-Model][im-hf]](https://huggingface.co/openbmb/MiniCPM-o-4_5) 🔓
  - _9B Omni 模型，端侧时分复用音视频与输出流。_
- **[2026-02]** **Covo-Audio-Chat-FD** - Covo-Audio Technical Report. [![arXiv-2602.09823](https://img.shields.io/badge/arXiv--2602.09823-b31b1b.svg)](https://arxiv.org/abs/2602.09823) [![Website-Link][im-web]](https://huggingface.co/tencent/Covo-Audio-Chat) 📄
  - _技术报告描述了全双工 FD 变体。所附模型卡对应另行发布的轮次式 Chat 权重，并非 FD 权重。_
- **[2025-09]** **FLM-Audio** - FLM-Audio: Natural Monologues Improves Native Full-Duplex Chatbots via Dual Training. [![arXiv-2509.02521](https://img.shields.io/badge/arXiv--2509.02521-b31b1b.svg)](https://arxiv.org/abs/2509.02521) [![Code-GitHub][im-code]](https://github.com/cofe-ai/flm-audio) [![HF-Model][im-hf]](https://huggingface.co/CofeAI/FLM-Audio) 🔓
  - _原生双工语音模型，以内在独白辅助规划。_
- **[2025-08]** **TurnGuide** - TurnGuide: Enhancing Meaningful Full Duplex Spoken Interactions via Dynamic Turn-Level Text-Speech Interleaving. [![arXiv-2508.07375](https://img.shields.io/badge/arXiv--2508.07375-b31b1b.svg)](https://arxiv.org/abs/2508.07375) 📄
  - _基于 GLM-4-Voice，400ms 分块交错与轮次文本引导。_
- **[2025-05] [NeurIPS'25]** **SALMONN-omni** - SALMONN-omni: A Standalone Speech LLM without Codec Injection for Full-duplex Conversation. [![arXiv-2505.17060](https://img.shields.io/badge/arXiv--2505.17060-b31b1b.svg)](https://arxiv.org/abs/2505.17060) 📄
  - _使用流式语音编码器，无需将音频 codec token 加入语言模型词表。_
- **[2025-05] [Interspeech'25]** **SALM-Duplex** - SALM-Duplex: Efficient and Direct Duplex Modeling for Speech-to-Speech Language Model. [![arXiv-2505.15670](https://img.shields.io/badge/arXiv--2505.15670-b31b1b.svg)](https://arxiv.org/abs/2505.15670) [![Code-GitHub][im-code]](https://github.com/NVIDIA/NeMo) [![Docs-Link][im-docs]](https://docs.nvidia.com/nemo/speech/nightly/speechlm2/models.html) 🧩
  - _非对称用户/助手通道的直接双工语音语言模型。_
- **[2025-02]** **DuplexMamba** - DuplexMamba: Enhancing Real-time Speech Conversations with Duplex and Streaming Capabilities. [![arXiv-2502.11123](https://img.shields.io/badge/arXiv--2502.11123-b31b1b.svg)](https://arxiv.org/abs/2502.11123) [![Code-GitHub][im-code]](https://github.com/khfs/DuplexMamba) [![HF-Model][im-hf]](https://huggingface.co/Xiangyu1/DuplexMamba) 🔓
  - _状态空间双工口语对话，高效双流处理。_
- **[2025-01]** **MinMo** - MinMo: A Multimodal Large Language Model for Seamless Voice Interaction. [![arXiv-2501.06282](https://img.shields.io/badge/arXiv--2501.06282-b31b1b.svg)](https://arxiv.org/abs/2501.06282) [![Website-Link][im-web]](https://qwenaudio.github.io/minmo/) 📄
  - _多模态语音 LLM，探索全双工语音交互机制。_
- **[2024-11]** **Freeze-Omni** - Freeze-Omni: A Smart and Low Latency Speech-to-speech Dialogue Model with Frozen LLM. [![arXiv-2411.00774](https://img.shields.io/badge/arXiv--2411.00774-b31b1b.svg)](https://arxiv.org/abs/2411.00774) [![Code-GitHub][im-code]](https://github.com/VITA-MLLM/Freeze-Omni) [![HF-Model][im-hf]](https://huggingface.co/VITA-MLLM/Freeze-Omni) 🔓
  - _结合外部语音起点检测与学得的三状态分块分类器。公开语音模块需另配 Qwen2-7B-Instruct 主干。_
- **[2024-10] [ACL'25]** **OmniFlatten** - OmniFlatten: An End-to-end GPT Model for Seamless Voice Conversation. [![arXiv-2410.17799](https://img.shields.io/badge/arXiv--2410.17799-b31b1b.svg)](https://arxiv.org/abs/2410.17799) [![Website-Link][im-web]](https://omniflatten.github.io/) 📄
  - _将语音对话展平为单序列，实现双工 GPT 建模。_
- **[2024-09] [EMNLP'24]** **SyncLLM** - Beyond Turn-Based Interfaces: Synchronous LLMs as Full-Duplex Dialogue Agents. [![arXiv-2409.15594](https://img.shields.io/badge/arXiv--2409.15594-b31b1b.svg)](https://arxiv.org/abs/2409.15594) [![Website-Link][im-web]](https://syncllm.cs.washington.edu/) 📄
  - _同步时间轴 token 联合协调听说。_
- **[2024-06] [EMNLP'24]** **MiniCPM-Duplex** - Beyond the Turn-Based Game: Enabling Real-Time Conversations with Duplex Models. [![arXiv-2406.15718](https://img.shields.io/badge/arXiv--2406.15718-b31b1b.svg)](https://arxiv.org/abs/2406.15718) [![Code-GitHub][im-code]](https://github.com/thunlp/duplex-model) [![HF-Model][im-hf]](https://huggingface.co/xinrongzhang2022/MiniCPM-duplex) 🔓
  - _按时间切片做时分复用，使文本 LLM 能边生成边接收新输入；不是自带音频编解码器的完整 S2S 模型。_

<a id="duplex-documented"></a>
### 2.4 已公开全双工行为（同步机制未披露）

- **[2026-12]** **MOSS-Live 1.1** - MOSS-Live 1.1 with Proactive Vision and Asynchronous Tasks. [![Website-Link][im-web]](https://www.moss.cn/en/models/moss-live) [![Blog-Link][im-blog]](https://www.moss.cn/blog/moss-live-1-1-upgrade-outperforms-gpt-doubao-interaction) [![Docs-Link][im-docs]](https://platform.moss.cn/docs/models/moss-live-1.1) 🔒
  - _12 月 14 日更新：选择何时插入多人对话，监看视觉线索并委派长任务。视频需用 WebSocket，WebRTC 仅语音。旧版 1.0 ID 现映射到 1.1。_
- [⭐️] **[2026-12]** **Gemini Live Duplex 1** - Gemini Live Duplex 1 for Full-Duplex Audio and Video. [![Website-Link][im-web]](https://ai.google.dev/gemini-api/docs/changelog) [![Blog-Link][im-blog]](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-live-duplex-1/) [![Docs-Link][im-docs]](https://ai.google.dev/gemini-api/docs/live-api/duplex) 🔒
  - _仅通过 Live Interactions API（`v1beta`）提供。说话时持续处理 200 ms 音频帧和每秒一帧的视频，由内置后台模型推理、调用工具。区别于轮次式 `gemini-live-1`。_
- [⭐️] **[2026-12]** **GPT-Live-1.2** - OpenAI GPT-Live-1.2 with Live Video Input and Audio-Aware Delegation. [![Website-Link][im-web]](https://developers.openai.com/api/docs/guides/live-delegation) [![Blog-Link][im-blog]](https://developers.openai.com/api/docs/changelog) [![Docs-Link][im-docs]](https://developers.openai.com/api/docs/models/gpt-live-1.2) 🔒
  - _新增 WebRTC 视频，`speech_eagerness` 在启动时设置。创建会话时可开启 `include_input_audio`（默认关闭），向 Responses 后台发送转写及用户最近一轮末尾最多 15 秒的可用原声。_
- **[2026-11]** **Fish Audio Live 3** - Fish Audio Live 3 Full-Duplex Voice Interaction Layer. [![Website-Link][im-web]](https://docs.fish.audio/developer-guide/getting-started/changelog) [![Blog-Link][im-blog]](https://fish.audio/blog/introducing-live-3/) [![Docs-Link][im-docs]](https://docs.fish.audio/features/duplex-api) 🔒
  - _11 月 10 日发布，Duplex API 于 12 月 7 日正式可用。`live-3` 管理接话、发声与打断后播报进度的回传，应用端负责回复文本、对话策略和工具。_
- [⭐️] **[2026-10]** **GPT-Live-1.1** - OpenAI GPT-Live-1.1 and GPT-Live-1.1 Quip. [![Website-Link][im-web]](https://deploymentsafety.openai.com/gpt-live-1-1) [![Blog-Link][im-blog]](https://developers.openai.com/api/docs/changelog) [![Docs-Link][im-docs]](https://developers.openai.com/api/docs/models/gpt-live-1.1) 🔒
  - _10 月开始在产品端推送；`gpt-live-1.1` 于 2026-11-19 上线 API，改善多语转写与口音一致性。WebRTC 待机可暂停推理，听到说话后恢复。_
- [⭐️] **[2026-08]** **SeedRealtime / Doubao-Seed-Realtime-1.0** - SeedRealtime: An Audio-Visual Full-Duplex LLM. [![Website-Link][im-web]](https://docs.volcengine.com/docs/doubao-voice/product-dynamics-1?lang=zh) [![Blog-Link][im-blog]](https://seed.bytedance.com/en/seedrealtime) [![Docs-Link][im-docs]](https://docs.volcengine.com/docs/doubao-voice/seedrealtime?lang=zh) 🔒
  - _8 月 5 日发布，11 月列入火山引擎产品动态。`session.model=1.3.0.0` 在双工语音上增加摄像头或屏幕画面（最高 2 FPS），支持视觉触发与工具调用。_
- **[2026-07]** **GPT-Live-1 mini** - OpenAI GPT-Live-1 mini for ChatGPT Voice. [![Blog-Link][im-blog]](https://openai.com/index/introducing-gpt-live/) [![Docs-Link][im-docs]](https://deploymentsafety.openai.com/gpt-live-1-1) 🔒
  - _7 月推出的 ChatGPT Voice 型号，后继为 GPT-Live-1.1 Quip。两者均为产品端名称，并非已公布的 Live API 模型 ID。_
- [⭐️] **[2026-07]** **GPT-Live-1** - GPT-Live 1: Native Full-Duplex Voice with Backend Delegation. [![Website-Link][im-web]](https://developers.openai.com/api/docs/deprecations) [![Blog-Link][im-blog]](https://developers.openai.com/api/docs/changelog) [![Docs-Link][im-docs]](https://developers.openai.com/api/docs/models/gpt-live-1) 🔒
  - _音频 / 文本前台，支持 Responses 或客户端委派。API 于 2026-09-10 正式可用；`gpt-live-1` 于 2026-12-01 宣布弃用，计划 2027-06-01 停服。_
- [⭐️] **[2026-04]** **Seeduplex** - Doubao Seeduplex: Native Full-Duplex Speech Interaction Model. [![Blog-Link][im-blog]](https://research.doubao.com/en/seeduplex) 🔒
  - _字节原生全双工语音模型，支持连续双向对话。_

<a id="dual-system"></a>
## 🧠 3. 大小脑双系统

大小脑双系统中，快速对话前台与较慢的推理器或智能体并发运行，结果回流前台。仅有语义 Thinker 和声学 Talker 不构成双系统。3.3 也收录相关的路由、预取等设计，不要求持续并发。

<a id="dual-concepts"></a>
### 3.1 概念与研究方案

- **[2026-09]** **SALMONN-duo** - SALMONN-duo: Adaptive Dual-System Coordination for Full-Duplex Voice Agents. [![arXiv-2609.34247](https://img.shields.io/badge/arXiv--2609.34247-b31b1b.svg)](https://arxiv.org/abs/2609.34247) 📄
  - _语音前台以 80 ms 分块交错处理输入输出，按需委派任务并接收异步结果。未核实公开实现或权重。_
- **[2025-10]** **Mind-Paced Speaking / Step-Audio R1.1** - Mind-Paced Speaking: A Dual-Brain Approach to Real-Time Reasoning in Spoken Language Models. [![arXiv-2510.09592](https://img.shields.io/badge/arXiv--2510.09592-b31b1b.svg)](https://arxiv.org/abs/2510.09592) [![Code-GitHub][im-code]](https://github.com/stepfun-ai/Step-Audio-R1) [![HF-Model][im-hf]](https://huggingface.co/stepfun-ai/Step-Audio-R1.1) 🔓
  - _推理与措辞两个角色共享 LLM 权重。2026 年 1 月发布的 Step-Audio R1.1 接收音频或文本、输出文本，语音播报另需 TTS。_
- **[2025-02] [ACL'25]** **DPT-Agent** - Leveraging Dual Process Theory in Language Agent Framework for Real-time Simultaneous Human-AI Collaboration. [![arXiv-2502.11882](https://img.shields.io/badge/arXiv--2502.11882-b31b1b.svg)](https://arxiv.org/abs/2502.11882) [![Website-Link][im-web]](https://aclanthology.org/2025.acl-long.206/) [![Code-GitHub][im-code]](https://github.com/sjtu-marl/DPT-Agent) 🧩
  - _用快速动作策略与异步反思支持协作任务。这里作为双系统设计参考，并非语音模型。_
- [⭐️] **[2024-10] [NeurIPS'24 Workshop]** **Talker-Reasoner** - Agents Thinking Fast and Slow: A Talker-Reasoner Architecture. [![arXiv-2410.08328](https://img.shields.io/badge/arXiv--2410.08328-b31b1b.svg)](https://arxiv.org/abs/2410.08328) [![Website-Link][im-web]](https://openreview.net/forum?id=xPhcP6rbI4) 📄
  - _经典快 Talker + 慢 Reasoner 双系统对话智能体架构。_
- **[2024-10]** **Async-Tool FSM** - Asynchronous Tool Usage for Real-Time Agents. [![arXiv-2410.21620](https://img.shields.io/badge/arXiv--2410.21620-b31b1b.svg)](https://arxiv.org/abs/2410.21620) 📄
  - _实时智能体非阻塞工具的事件驱动状态机运行时，相当于在 Talker 旁运行的 System-2。_
- **[2021-10]** **SOFAI** - Thinking Fast and Slow in AI: the Role of Metacognition. [![arXiv-2110.01834](https://img.shields.io/badge/arXiv--2110.01834-b31b1b.svg)](https://arxiv.org/abs/2110.01834) [![Website-Link][im-web]](https://research.ibm.com/publications/thinking-fast-and-slow-in-ai-the-role-of-metacognition) 📄
  - _认知双过程架构，启发快/慢 AI 系统设计。_

<a id="dual-open"></a>
### 3.2 已发布权重或代码的双系统

- **[2026-12]** **X-Live Dual** - X-Live: Concurrent Speaking and Acting in Real-Time Voice Agents. [![arXiv-2612.14829](https://img.shields.io/badge/arXiv--2612.14829-b31b1b.svg)](https://arxiv.org/abs/2612.14829) [![Website-Link][im-web]](https://hengtaowu.github.io/xlive/) [![Code-GitHub][im-code]](https://github.com/HengtaoWu/xlive) [![HF-Model][im-hf]](https://huggingface.co/HengtaoWu/X-Live-Dual) 🧩
  - _级联语音前台的对话分支与门控工具分支共享预填充，可边说边委派、修改、查看或取消任务。Dual 权重需接受访问条件，Base 可直接获取。_
- **[2026-12]** **Sage-Interaction** - Sage-Interaction, an Omni Interaction Model with Agentic Task Delegation. [![arXiv-2612.02084](https://img.shields.io/badge/arXiv--2612.02084-b31b1b.svg)](https://arxiv.org/abs/2612.02084) [![Website-Link][im-web]](https://internlm.github.io/Sage-Interaction/) [![Code-GitHub][im-code]](https://github.com/InternLM/Sage-Interaction) [![HF-Model][im-hf]](https://huggingface.co/internlm/Sage-Interaction) 🔓
  - _9B 前台按秒处理视听流，选择听、说或委派。后台只看到任务请求，带任务 ID 的结果以工具消息回流，由前台择机播报。_
- **[2026-12]** **LiveAct** - LiveAct: A Lightweight Agentic Full-Duplex Speech-to-Speech Framework. [![arXiv-2612.32383](https://img.shields.io/badge/arXiv--2612.32383-b31b1b.svg)](https://arxiv.org/abs/2612.32383) [![Code-GitHub][im-code]](https://github.com/ictnlp/LiveAct) [![HF-Model][im-hf]](https://huggingface.co/ICTNLP/LiveAct) 🔓
  - _一秒一轮，将不播报的任务描述交给后台解析工具参数，结果在分块边界回流。开放的是 MiniCPM-o 4.5 的 LoRA 与音频投影层权重。_
- **[2026-12]** **CPM-o Desktop** - OpenBMB Desktop Interaction Harness for Full-Duplex Speech and Background Agents. [![Website-Link][im-web]](https://openbmb.cn/en/application/cpm-o-desktop) [![Code-GitHub][im-code]](https://github.com/OpenBMB/CPM-o-Desktop) [![Docs-Link][im-docs]](https://openbmb.cn/docs/en/applications/cpmo-desktop/reference/config) 🧩
  - _将实时语音端点与独立配置的任务模型或编程智能体配对。运行时管理权限，向前台回传简短口播，完整结果保留在屏幕上。_
- [⭐️] **[2026-12]** **AmphionLive-1.0** - AmphionLive: An Open-Source Full-Duplex Voice Interaction Agent. [![arXiv-2612.13684](https://img.shields.io/badge/arXiv--2612.13684-b31b1b.svg)](https://arxiv.org/abs/2612.13684) [![Website-Link][im-web]](https://amphionlive.github.io/) [![Code-GitHub][im-code]](https://github.com/AmphionTeam/AmphionLive) [![HF-Model][im-hf]](https://huggingface.co/AmphionLive/AmphionLive-1.0-9B) [![Data-Link][im-data]](https://huggingface.co/datasets/AmphionLive/EmiliaDuplex) 🔓
  - _即使文本已经生成完毕，让话预测头仍每 80 ms 检查一次打断。Thinker 可直接调工具或委派长任务给后台智能体；流式 Talker 独立合成语音。_
- **[2026-10]** **Jarvis** - Jarvis: Coordination Deserves a Brain of Its Own in Agentic Interactive Models. [![arXiv-2610.23804](https://img.shields.io/badge/arXiv--2610.23804-b31b1b.svg)](https://arxiv.org/abs/2610.23804) [![Website-Link][im-web]](https://amphionteam.github.io/Jarvis-Demo/) [![Code-GitHub][im-code]](https://github.com/AmphionTeam/Jarvis) 🧩
  - _Jarvis-Audio/Omni 大小脑协同 Harness；JEV 选择绑定任务版本的类型化操作，代码校验执行与结果投递。_
- **[2026-10]** **DuplexAgent-RSI** - DuplexAgent-RSI: Recursive Harness Improvement for Full-Duplex Voice Agent Collaboration. [![arXiv-2610.11299](https://img.shields.io/badge/arXiv--2610.11299-b31b1b.svg)](https://arxiv.org/abs/2610.11299) [![Website-Link][im-web]](https://amphionteam.github.io/DuplexAgent-RSI-Demo/) [![Code-GitHub][im-code]](https://github.com/AmphionTeam/DuplexAgent-RSI) 🧩
  - _六个可编辑 Harness 模块协调双工对话与委派。11 月发布的代码包含模拟器，以及根据带时间戳的失败轨迹迭代 Harness 的闭环。_
- [⭐️] **[2026-09]** **qwen-audio-agent** - Qwen-Audio-Agent Technical Report. [![arXiv-2609.25195](https://img.shields.io/badge/arXiv--2609.25195-b31b1b.svg)](https://arxiv.org/abs/2609.25195) [![Code-GitHub][im-code]](https://github.com/QwenAudio/qwen-audio-agent) 🧩
  - _运行时区分停止播报与取消任务，也区分执行完成与结果送达。后台智能体使用独立上下文，可请求授权。_
- [⭐️] **[2026-09]** **Realtime-Venus** - Realtime-Venus: A full-duplex interaction system with asynchronous delegation. [![arXiv-2609.13814](https://img.shields.io/badge/arXiv--2609.13814-b31b1b.svg)](https://arxiv.org/abs/2609.13814) [![Website-Link][im-web]](https://realtime-venus.github.io/) [![Code-GitHub][im-code]](https://github.com/inclusionAI/Realtime-Venus) [![HF-Model][im-hf]](https://huggingface.co/inclusionAI/Realtime-Venus) 🔓
  - _Audio 与 Omni 是两个独立的 9B 前台，按一秒分块，在同一时间轴处理输入、语音和委派事件；另一控制环异步执行任务。_
- [⭐️] **[2026-09]** **Gander** - Multimodal Duplex Interaction Agent. [![arXiv-2609.08977](https://img.shields.io/badge/arXiv--2609.08977-b31b1b.svg)](https://arxiv.org/abs/2609.08977) [![Website-Link][im-web]](https://omni-interaction-gander.github.io/Omni-Interaction-Agent/) [![Code-GitHub][im-code]](https://github.com/Omni-Interaction-Gander/Omni-Interaction-Agent) [![HF-Model][im-hf]](https://huggingface.co/Gander-Omni/Gander) 🔓
  - _基于 MiniCPM-o 4.5 的前台按秒交错处理视听输入、控制 token 与回复，后台大脑并行处理长任务。_
- **[2026-06]** **JoyAI-VL-Interaction** - JoyAI-VL-Interaction: Real-Time Vision-Language Interaction Intelligence. [![arXiv-2606.14777](https://img.shields.io/badge/arXiv--2606.14777-b31b1b.svg)](https://arxiv.org/abs/2606.14777) [![Code-GitHub][im-code]](https://github.com/jd-opensource/JoyAI-VL-Interaction) [![HF-Model][im-hf]](https://huggingface.co/jdopensource/JoyAI-VL-Interaction) [![Data-Link][im-data]](https://huggingface.co/datasets/jdopensource/JoyAI-VL-Interaction) 🔓
  - _视觉语言模型逐秒判断静默、回应或委派。语音交互由外围 ASR 与 TTS 提供。_
- **[2026-06]** **DuplexOmni** - DuplexOmni: Real-Time Listening, Seeing, Thinking, and Speaking for Full-Duplex Interaction. [![arXiv-2606.09186](https://img.shields.io/badge/arXiv--2606.09186-b31b1b.svg)](https://arxiv.org/abs/2606.09186) [![Code-GitHub][im-code]](https://github.com/MuyeHuang/DuplexOmni) [![HF-Model][im-hf]](https://huggingface.co/MuyeHuang/DuplexOmni) 🔓
  - _流式视听交互层生成语音，可插拔的思考层异步执行复杂推理和工具调用。_
- **[2026-04] [ICML'26]** **MoshiRAG** - MoshiRAG: Asynchronous Knowledge Retrieval for Full-Duplex Speech Language Models. [![arXiv-2604.12928](https://img.shields.io/badge/arXiv--2604.12928-b31b1b.svg)](https://arxiv.org/abs/2604.12928) [![Code-GitHub][im-code]](https://github.com/kyutai-labs/moshi-rag) [![HF-Model][im-hf]](https://huggingface.co/kyutai/moshika-rag-pytorch-bf16) [![Blog-Link][im-blog]](https://kyutai.org/blog/2026-04-30-moshi-rag/) 🔓
  - _检索 token 在说话时触发异步查询，参考文本编码器将结果注入当前回复。公开权重仅覆盖前台，检索后端另配。_
- **[2025-09] [ICASSP'26]** **KAME** - KAME: Tandem Architecture for Enhancing Knowledge in Real-Time Speech-to-Speech Conversational AI. [![arXiv-2510.02327](https://img.shields.io/badge/arXiv--2510.02327-b31b1b.svg)](https://arxiv.org/abs/2510.02327) [![Website-Link][im-web]](https://pub.sakana.ai/kame/) [![Code-GitHub][im-code]](https://github.com/SakanaAI/kame) [![HF-Model][im-hf]](https://huggingface.co/SakanaAI/kame) 🔓
  - _开放的 Moshi 前台先开始回答，外部专家模型并行生成指导文本。参考系统需另配 ASR 和专家服务。_

<a id="dual-cascade"></a>
### 3.3 快慢级联与投机交接

- **[2026-11]** **ReFrame** - ReFrame: Silence-Aware Compute Reclamation for Full-Duplex Speech Models. [![arXiv-2611.01835](https://img.shields.io/badge/arXiv--2611.01835-b31b1b.svg)](https://arxiv.org/abs/2611.01835) 📄
  - _在双方静默和稳定聆听时做帧级投机计算，将省下的 GPU 时间分给可暂停和恢复的检索与语言模型任务，及时注入结果。_
- **[2026-11]** **Local or Escalate?** - Local or Escalate? Post-Training Expert Routing for Real-Time Duplex Speech Models. [![arXiv-2611.01639](https://img.shields.io/badge/arXiv--2611.01639-b31b1b.svg)](https://arxiv.org/abs/2611.01639) 📄
  - _在 MiniCPM-o 4.5 从听转说时，探针读取冻结主干的隐状态，选择本地回答或转交专家。边界路由无需两个模型持续并发。_
- **[2026-10]** **Heartbeat Thinking** - Heartbeat Thinking: Speculative Reasoning and Tool Execution While Listening in Realtime Voice Agents. [![arXiv-2610.26233](https://img.shields.io/badge/arXiv--2610.26233-b31b1b.svg)](https://arxiv.org/abs/2610.26233) 📄
  - _定时触发 Thinker 读取增量转写，不中断先前调用。共享记录将已完成的推理和工具结果交给轮末启动的 Responder。_
- **[2026-09]** **NVIDIA FB Tools** - A frontend-backend architecture for tool calls in full-duplex speech models. [![arXiv-2609.19334](https://img.shields.io/badge/arXiv--2609.19334-b31b1b.svg)](https://arxiv.org/abs/2609.19334) [![Website-Link][im-web]](https://huggingface.co/spaces/frontend-backend-duplex/demo) 📄
  - _双工前台通过专用 token 委派并转交转写文本。工具执行时暂停后续发声，再复述返回的文本。公开的是录制演示。_
- **[2026-06] [Interspeech'26]** **Endpoint Anticipation** - Endpoint Anticipation for Low-Latency Spoken Dialogue. [![arXiv-2606.13450](https://img.shields.io/badge/arXiv--2606.13450-b31b1b.svg)](https://arxiv.org/abs/2606.13450) [![Code-GitHub][im-code]](https://github.com/bloodraven66/EndpointAnticipation) [![HF-Model][im-hf]](https://huggingface.co/viks66/endpoint-anticipation) 🔓
  - _提前预测可能的轮末，让后台尽早生成草稿，等确认终点后再播放。_
- **[2026-03]** **VoiceAgentRAG** - VoiceAgentRAG: Solving the RAG Latency Bottleneck in Real-Time Voice Agents Using Dual-Agent Architectures. [![arXiv-2603.02206](https://img.shields.io/badge/arXiv--2603.02206-b31b1b.svg)](https://arxiv.org/abs/2603.02206) [![Code-GitHub][im-code]](https://github.com/SalesforceAIResearch/VoiceAgentRAG) 🧩
  - _慢速 Thinker 预测后续话题，提前将文档存入语义缓存。快速 Talker 在下一次请求时优先读缓存，未命中才检索。_
- **[2026-03] [EMNLP Findings'26]** **RelayS2S** - RelayS2S: A Dual-Path Speculative Generation for Real-Time Dialogue. [![arXiv-2603.23346](https://img.shields.io/badge/arXiv--2603.23346-b31b1b.svg)](https://arxiv.org/abs/2603.23346) [![Website-Link][im-web]](https://aclanthology.org/2026.findings-emnlp.1201/) [![Code-GitHub][im-code]](https://github.com/mailong25/relays2s) [![HF-Model][im-hf]](https://huggingface.co/mailong225/relays2s) 🔓
  - _验证器判断是否采用快速语音模型起草的开头，较慢的 ASR–LLM 路径据此续写，不改写用户已听到的内容。_
- **[2026-02]** **DDTSR** - Discourse-Aware Dual-Track Streaming Response for Low-Latency Spoken Dialogue Systems. [![arXiv-2602.23266](https://img.shields.io/badge/arXiv--2602.23266-b31b1b.svg)](https://arxiv.org/abs/2602.23266) 📄
  - _小模型先发衔接语，慢轨完成推理。_
- **[2026-01] [EMNLP'26]** **LTS-VoiceAgent** - LTS-VoiceAgent: A Listen-Think-Speak Framework for Efficient Streaming Voice Interaction via Semantic Triggering and Incremental Reasoning. [![arXiv-2601.19952](https://img.shields.io/badge/arXiv--2601.19952-b31b1b.svg)](https://arxiv.org/abs/2601.19952) [![Website-Link][im-web]](https://aclanthology.org/2026.emnlp-main.1712/) 📄
  - _Thinker 在聆听中更新状态，Speaker 可在轮末前预生成，但需确认用户说完后才播放。_
- **[2025-11] [EMNLP Findings'26]** **ConvFill** - Thinking While Speaking: Inference-Time Knowledge Transfer for Responsive and Intelligent Conversational Voice Agents. [![arXiv-2511.07397](https://img.shields.io/badge/arXiv--2511.07397-b31b1b.svg)](https://arxiv.org/abs/2511.07397) [![Website-Link][im-web]](https://convfill.cs.washington.edu/) [![Code-GitHub][im-code]](https://github.com/vysri/conversational-infill) [![HF-Model][im-hf]](https://huggingface.co/vysri/Qwen-0.6B-ConvFill) [![Data-Link][im-data]](https://huggingface.co/datasets/zenglhardt/convfill-dataset) 🔓
  - _开放的 Talker 在说话时逐块吸收外部 Reasoner 传来的知识。_
- **[2025-10] [ASRU'25]** **AsyncVoice Agent** - AsyncVoice Agent: Real-Time Explanation for LLM Planning and Reasoning. [![arXiv-2510.16156](https://img.shields.io/badge/arXiv--2510.16156-b31b1b.svg)](https://arxiv.org/abs/2510.16156) 📄
  - _在慢规划/推理后端上叠加流式解释语音轨。_
- **[2025-09]** **FireRedChat** - FireRedChat: A Pluggable, Full-Duplex Voice Interaction System with Cascaded and Semi-Cascaded Implementations. [![arXiv-2509.06502](https://img.shields.io/badge/arXiv--2509.06502-b31b1b.svg)](https://arxiv.org/abs/2509.06502) [![Website-Link][im-web]](https://fireredteam.github.io/demos/firered_chat/) [![Code-GitHub][im-code]](https://github.com/FireRedTeam/FireRedChat) 🧩
  - _级联/半级联双工，含轮次控制、工具与 LiveKit 部署。_
- **[2025-06]** **PredGen** - PredGen: Accelerated Inference of Large Language Models through Input-Time Speculation for Real-Time Speech Interaction. [![arXiv-2506.15556](https://img.shields.io/badge/arXiv--2506.15556-b31b1b.svg)](https://arxiv.org/abs/2506.15556) [![Code-GitHub][im-code]](https://github.com/jacklishufan/PredGen) 🧩
  - _在增量输入期间做投机计算以降低解码延迟。研究模拟流式输入，不是完整双工语音系统的评测。_
- **[2024-09]** **Deepgram Voice Agent** - Deepgram Voice Agent API. [![Website-Link][im-web]](https://deepgram.com/blog/voice-agent-api-generally-available) [![Blog-Link][im-blog]](https://deepgram.com/blog/introducing-ai-voice-agent-api) [![Docs-Link][im-docs]](https://developers.deepgram.com/docs/voice-agent-llm-models) 🔒
  - _2024 年 9 月 19 日开放抢先体验，2025 年 6 月 16 日正式可用。STT–LLM–TTS 流水线支持托管大模型或自定义推理端点。_
- **[2024-06]** **LiveMind** - LiveMind: Low-latency Large Language Models with Simultaneous Inference. [![arXiv-2406.14319](https://img.shields.io/badge/arXiv--2406.14319-b31b1b.svg)](https://arxiv.org/abs/2406.14319) [![Code-GitHub][im-code]](https://github.com/ChuangtaoChen-TUM/LiveMind) 🧩
  - _流式输入期间同时推理，降低响应延迟。_

<a id="dual-closed"></a>
### 3.4 闭源双系统产品

- **[2026-12]** **Muse Realtime Voice** - Meta Muse Realtime Voice with Client or Server Delegation. [![Blog-Link][im-blog]](https://dev.meta.ai/resources/blog/introducing-muse-realtime-voice) [![Docs-Link][im-docs]](https://dev.meta.ai/docs/muse-realtime-voice) 🔒
  - _`muse-realtime-voice-1.0` 使用离散语音轮次。开启委派后，客户端智能体或服务端 Muse 模型可在后台执行任务，前台对话继续。_
- **[2026-12]** **MOSS-Live 1.1** - MOSS-Live 1.1 with Proactive Vision and Asynchronous Tasks. [![Website-Link][im-web]](https://www.moss.cn/en/models/moss-live) [![Blog-Link][im-blog]](https://www.moss.cn/blog/moss-live-1-1-upgrade-outperforms-gpt-doubao-interaction) [![Docs-Link][im-docs]](https://platform.moss.cn/docs/models/moss-live-1.1) 🔒
  - _12 月 14 日更新：选择何时插入多人对话，监看视觉线索并委派长任务。视频需用 WebSocket，WebRTC 仅语音。旧版 1.0 ID 现映射到 1.1。_
- [⭐️] **[2026-12]** **Inkling Interaction** - Thinking Machines Lab Inkling Interaction. [![Blog-Link][im-blog]](https://thinkingmachines.ai/news/inkling-interaction/) 🔒
  - _每个 200 ms 微轮次都可分出并行解码分支，直接调工具或管理多个后台会话，结果并回实时流。美国区体验开放，API 仅向部分合作方预览。_
- [⭐️] **[2026-12]** **Gemini Live Duplex 1** - Gemini Live Duplex 1 for Full-Duplex Audio and Video. [![Website-Link][im-web]](https://ai.google.dev/gemini-api/docs/changelog) [![Blog-Link][im-blog]](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-live-duplex-1/) [![Docs-Link][im-docs]](https://ai.google.dev/gemini-api/docs/live-api/duplex) 🔒
  - _仅通过 Live Interactions API（`v1beta`）提供。说话时持续处理 200 ms 音频帧和每秒一帧的视频，由内置后台模型推理、调用工具。区别于轮次式 `gemini-live-1`。_
- **[2026-12]** **Gemini Live 1** - Gemini Live 1 for Turn-Based Realtime Audio and Video. [![Website-Link][im-web]](https://ai.google.dev/gemini-api/docs/models/gemini-live-1) [![Blog-Link][im-blog]](https://ai.google.dev/gemini-api/docs/changelog) [![Docs-Link][im-docs]](https://ai.google.dev/gemini-api/docs/live-api) 🔒
  - _12 月 16 日正式支持 Live Interactions 与 BidiGenerateContent。支持 VAD、打断、主动视频和后台推理期间的语音进度播报；对话仍按轮次组织。_
- **[2026-12]** **Gemini 4 Live** - Gemini 4 Live with Background Reasoning and Proactive Video. [![Website-Link][im-web]](https://ai.google.dev/gemini-api/docs/changelog) [![Docs-Link][im-docs]](https://ai.google.dev/gemini-api/docs/models/gemini-4-live) 🔒
  - _12 月 2 日发布：同一接口可选快速应答或带异步工具的后台推理。Proactive Video 可在摄像头或共享屏幕发生变化时主动发言。_
- [⭐️] **[2026-12]** **GPT-Live-1.2** - OpenAI GPT-Live-1.2 with Live Video Input and Audio-Aware Delegation. [![Website-Link][im-web]](https://developers.openai.com/api/docs/guides/live-delegation) [![Blog-Link][im-blog]](https://developers.openai.com/api/docs/changelog) [![Docs-Link][im-docs]](https://developers.openai.com/api/docs/models/gpt-live-1.2) 🔒
  - _新增 WebRTC 视频，`speech_eagerness` 在启动时设置。创建会话时可开启 `include_input_audio`（默认关闭），向 Responses 后台发送转写及用户最近一轮末尾最多 15 秒的可用原声。_
- **[2026-11]** **Resia Fullplex-1 / 1.1** - Resia Fullplex Voice Sessions with Asynchronous Delegation. [![Blog-Link][im-blog]](https://www.resia.ai/blog/fullplex-1) [![Docs-Link][im-docs]](https://docs.resia.ai/concepts/fullplex) 🔒
  - _Fullplex-1 于 11 月 19 日发布。两版均可委派给客户端代码或后台助手。1.1 通过独立 Jev 模型读取近期转写并决定轮次，必要时回退到 v1 控制器。_
- [⭐️] **[2026-11]** **Qwen-Audio-3.1-Live** - Qwen-Audio-3.1-Live with Interleaved Speech States and Asynchronous Delegation. [![Website-Link][im-web]](https://help.aliyun.com/zh/model-studio/qwen-audio-live) [![Blog-Link][im-blog]](https://qwenaudio.github.io/blog/qwen-audio-3-1-live/) [![Docs-Link][im-docs]](https://www.alibabacloud.com/help/en/model-studio/qwen-audio-live-client-events) 🔒
  - _`qwen-audio-3.1-live` 是服务 ID。双工前台交错处理音频与助手状态（`session.model=qwen-audio-4.0-realtime-preview`，`turn_detection.type=duplex`）。Client 模式由应用按 `delegation_id` 回传进展与结果，Responses 模式则由服务端投递。_
- **[2026-11]** **MAI Realtime 1** - Microsoft MAI Realtime 1 Speech-to-Speech Model. [![Website-Link][im-web]](https://microsoft.ai/models/mai-realtime-1/) [![Blog-Link][im-blog]](https://microsoft.ai/news/introducing-mai-realtime-1/) 🔒
  - _快速对话系统处理附和与打断，按需调用更强的推理引擎。11 月 17 日公布，可通过 MAI Labs 或 Foundry 限量预览体验。_
- **[2026-11]** **Higgs Realtime Duplex** - Higgs Realtime Duplex: Face to Face, Working in the Background. [![Website-Link][im-web]](https://www.boson.ai/higgs-realtime-duplex) [![Blog-Link][im-blog]](https://www.boson.ai/blog/higgs-realtime-duplex) 📄
  - _技术预览，并非 1.5 API。前台按 160 ms 分块对齐语音和视觉事件，既能直接调用工具，也可选择将复杂请求委派给后台。_
- **[2026-10]** **Sesame Agents (Oct 2026)** - Sesame Agentic Voice Assistants with Updated Conversational Speech Model. [![Website-Link][im-web]](https://link.sesame.com/docs/) [![Blog-Link][im-blog]](https://www.sesame.com/journal/a-new-form-of-eyewear) [![Docs-Link][im-docs]](https://link.sesame.com/docs/changelog/) 🔒
  - _10 月的语音助手增加电脑操作与日历工具。11 月 14 日的 Sesame Link v0.1.43 实验性支持用语音跟进、打断与审批 Hermes 和 OpenCode 会话。_
- [⭐️] **[2026-10]** **GPT-Live-1.1** - OpenAI GPT-Live-1.1 and GPT-Live-1.1 Quip. [![Website-Link][im-web]](https://deploymentsafety.openai.com/gpt-live-1-1) [![Blog-Link][im-blog]](https://developers.openai.com/api/docs/changelog) [![Docs-Link][im-docs]](https://developers.openai.com/api/docs/models/gpt-live-1.1) 🔒
  - _10 月开始在产品端推送；`gpt-live-1.1` 于 2026-11-19 上线 API，改善多语转写与口音一致性。WebRTC 待机可暂停推理，听到说话后恢复。_
- **[2026-10]** **Deepgram Think-Live** - Deepgram Voice Agent with Parallel Conversation and Reasoning Models. [![Blog-Link][im-blog]](https://deepgram.com/blog/voice-agents-that-keep-the-thread) [![Docs-Link][im-docs]](https://developers.deepgram.com/docs/voice-agent-think-live) 🔒
  - _在 STT–LLM–TTS 级联中，`think_live` 负责附和、静默处理与等待时的短句，`think` 同时负责推理与函数调用。_
- **[2026-09]** **StepAudio 3 Realtime** - StepAudio 3 Realtime Technical Report. [![arXiv-2609.14005](https://img.shields.io/badge/arXiv--2609.14005-b31b1b.svg)](https://arxiv.org/abs/2609.14005) [![Website-Link][im-web]](https://platform.stepfun.ai/docs/en/announcements/stepaudio-3-release) [![Blog-Link][im-blog]](https://static.stepfun.com/blog/stepaudio3/realtime/) [![Docs-Link][im-docs]](https://platform.stepfun.ai/docs/en/guides/models/stepaudio-3-realtime) 🔒
  - _双路语音、边说边推理与异步任务执行。`stepaudio-3-realtime` 于 2026-12-18 正式上线，`-preview` 旧 ID 计划于 2026-12-31（UTC+8）停用。_
- [⭐️] **[2026-09]** **Gemini 3.8 Live Extended Thinking** - Gemini 3.8 Live with Extended Thinking. [![Website-Link][im-web]](https://ai.google.dev/gemini-api/docs/changelog) [![Docs-Link][im-docs]](https://ai.google.dev/gemini-api/docs/live-api/tools) 🔒
  - _2026 年 9 月 15 日与 `gemini-3.8-live` 一同发布的独立型号。`gemini-3.8-live-extended-thinking` 可在后台推理时继续对话，仅支持异步函数调用；3 月的 `gemini-3.1-flash-live-preview` 仅支持同步调用。_
- [⭐️] **[2026-07]** **GPT-Live-1** - GPT-Live 1: Native Full-Duplex Voice with Backend Delegation. [![Website-Link][im-web]](https://developers.openai.com/api/docs/deprecations) [![Blog-Link][im-blog]](https://developers.openai.com/api/docs/changelog) [![Docs-Link][im-docs]](https://developers.openai.com/api/docs/models/gpt-live-1) 🔒
  - _音频 / 文本前台，支持 Responses 或客户端委派。API 于 2026-09-10 正式可用；`gpt-live-1` 于 2026-12-01 宣布弃用，计划 2027-06-01 停服。_
- **[2026-05]** **TML-Interaction-Small** - Interaction Models: A Scalable Approach to Human-AI Collaboration. [![Blog-Link][im-blog]](https://thinkingmachines.ai/blog/interaction-models/) 🔒
  - _5 月 11 日的研究预览介绍了时间对齐的微轮次和后台推理模型。区别于 12 月的 Inkling Interaction。_

<a id="think-while"></a>
## 💭 4. 边听边想 / 边说边想

在同一模型时间轴上，利用聆听或说话时段做因果推理的方法——不必等完整用户轮次，也不必依赖独立后台。

- [⭐️] **[2026-12]** **Sophon-Realtime v2** - Speak Early, Commit Late: An Anchor-Producer Architecture for Thinking While Speaking in a Full-Duplex Voice Model. [![arXiv-2612.12517](https://img.shields.io/badge/arXiv--2612.12517-b31b1b.svg)](https://arxiv.org/abs/2612.12517) [![Code-GitHub][im-code]](https://github.com/adventists-ai/sophon-realtime) [![HF-Model][im-hf]](https://huggingface.co/adventists-ai/Sophon-Realtime-v2-29B) 🔓
  - _同一模型兼任「制片人」与「主播」。主播按播放进度逐句说话，等内部推理有了依据再报数字或下结论。_
- **[2026-12]** **Higgs Realtime 1.5** - Boson Higgs Realtime 1.5 with Asynchronous Tools and Visual Input. [![Blog-Link][im-blog]](https://www.boson.ai/blog/higgs-realtime-1-5) [![Docs-Link][im-docs]](https://docs.boson.ai/models/higgs-realtime/overview) 🔒
  - _12 月 3 日 API 更新：边说边自适应推理、流式摄像头画面与可取消的后台调用。取消待处理请求无法撤销工具已经完成的操作。_
- **[2026-12]** **Duplex-Text-2** - Streaming Text Dialogue with Inline Reasoning and Asynchronous Tools. [![HF-Model][im-hf]](https://huggingface.co/Trelis/Duplex-text-2) 🔓
  - _在 80 ms 文本时间轴上交错处理带说话人标签的输入、静默推理块与异步工具结果。语音部署仍需流式 ASR 和 TTS。_
- **[2026-10]** **RUBATO** - RUBATO: Decoupled Clocks Allow Full-Duplex Models to Think as Fast as They Can. [![arXiv-2610.14299](https://img.shields.io/badge/arXiv--2610.14299-b31b1b.svg)](https://arxiv.org/abs/2610.14299) 📄
  - _多流位置编码配独立时钟，思考流可按硬件自适应速率解码，实时音频流保持稳定。_
- **[2026-10]** **Diffuplex** - Full-duplex Spoken Language Modeling with Discrete Diffusion. [![arXiv-2610.17780](https://img.shields.io/badge/arXiv--2610.17780-b31b1b.svg)](https://arxiv.org/abs/2610.17780) [![Website-Link][im-web]](https://cchen1436.github.io/diffuplex-website) 📄
  - _AR 交互策略加并行离散扩散生成回复内容；与首尔市立大学 DiffuPlex（滚动掩码扩散）不同。_
- **[2026-09] [SLT'26]** **Think-Aloud SLM** - Spoken Language Models that Think Aloud. [![arXiv-2609.26488](https://img.shields.io/badge/arXiv--2609.26488-b31b1b.svg)](https://arxiv.org/abs/2609.26488) 📄
  - _轻量并行分支将选定的推理节点转成简短的语音进度提示，并非逐字播报推理过程。_
- **[2026-09]** **StepAudio 3 Realtime** - StepAudio 3 Realtime Technical Report. [![arXiv-2609.14005](https://img.shields.io/badge/arXiv--2609.14005-b31b1b.svg)](https://arxiv.org/abs/2609.14005) [![Website-Link][im-web]](https://platform.stepfun.ai/docs/en/announcements/stepaudio-3-release) [![Blog-Link][im-blog]](https://static.stepfun.com/blog/stepaudio3/realtime/) [![Docs-Link][im-docs]](https://platform.stepfun.ai/docs/en/guides/models/stepaudio-3-realtime) 🔒
  - _双路语音、边说边推理与异步任务执行。`stepaudio-3-realtime` 于 2026-12-18 正式上线，`-preview` 旧 ID 计划于 2026-12-31（UTC+8）停用。_
- **[2026-07]** **Grok Voice 2.0 (Think Fast)** - Grok Voice Reasoning While Speaking. [![Blog-Link][im-blog]](https://spacexsi.com/news/grok-voice-think-fast-2) [![Docs-Link][im-docs]](https://docs.grok.com/developers/release-notes) 🔒
  - _7 月 29 日公告描述了边说边推理和提前调用工具的行为，未披露独立后台推理器。2.0 于 10 月 14 日宣布弃用。_
- **[2026-07] [ACL Findings'26]** **Dual-Reasoner** - Dual-Reasoner: Bridging Interleaved Atomicity and Streaming Latency via Thinking-while-Talking. [![Website-Link][im-web]](https://aclanthology.org/2026.findings-acl.199/) 📄
  - _在同一模型内交替生成推理与语音块，通过流式掩码将计算安排在播报期间。_
- **[2026-05]** **Wait-Think-Answer** - Learning When to Think While Listening in Large Audio-Language Models. [![arXiv-2605.27190](https://img.shields.io/badge/arXiv--2605.27190-b31b1b.svg)](https://arxiv.org/abs/2605.27190) [![Code-GitHub][im-code]](https://github.com/realAllenSong/Learning-When-to-Think-While-Listening) [![Data-Link][im-data]](https://huggingface.co/datasets/Oulasong/SRQA_Audio) 🧩
  - _可学习控制器决定聆听时何时思考（Qwen2.5-Omni）。_
- **[2026-03] [ICML'26]** **FLAIR** - The Silent Thought: Modeling Internal Cognition in Full-Duplex Spoken Dialogue Models via Latent Reasoning. [![arXiv-2603.17837](https://img.shields.io/badge/arXiv--2603.17837-b31b1b.svg)](https://arxiv.org/abs/2603.17837) [![Website-Link][im-web]](https://icml.cc/virtual/2026/poster/62081) 📄
  - _在聆听时递归回馈隐表示，不必解码显式文本推理过程。_
- **[2025-10] [ICLR'26]** **Think-while-Listening** - Can Speech LLMs Think while Listening? [![arXiv-2510.07497](https://img.shields.io/badge/arXiv--2510.07497-b31b1b.svg)](https://arxiv.org/abs/2510.07497) 📄
  - _聆听阶段加入文本思维链再作口语回答。_
- **[2025-10] [ACL'26]** **SHANKS** - SHANKS: Simultaneous Hearing and Thinking for Spoken Language Models. [![arXiv-2510.06917](https://img.shields.io/badge/arXiv--2510.06917-b31b1b.svg)](https://arxiv.org/abs/2510.06917) [![Website-Link][im-web]](https://d223302.github.io/SHANKS/) 📄
  - _利用聆听时间推理，判断是否应在用户说完前打断或提前调用工具。_
- **[2025-10]** **Mind-Paced Speaking / Step-Audio R1.1** - Mind-Paced Speaking: A Dual-Brain Approach to Real-Time Reasoning in Spoken Language Models. [![arXiv-2510.09592](https://img.shields.io/badge/arXiv--2510.09592-b31b1b.svg)](https://arxiv.org/abs/2510.09592) [![Code-GitHub][im-code]](https://github.com/stepfun-ai/Step-Audio-R1) [![HF-Model][im-hf]](https://huggingface.co/stepfun-ai/Step-Audio-R1.1) 🔓
  - _推理与措辞两个角色共享 LLM 权重。2026 年 1 月发布的 Step-Audio R1.1 接收音频或文本、输出文本，语音播报另需 TTS。_
- **[2025-10] [SIGDIAL'26]** **CT-SDLM** - Chronological Thinking in Full-Duplex Spoken Dialogue Language Models. [![arXiv-2510.05150](https://img.shields.io/badge/arXiv--2510.05150-b31b1b.svg)](https://arxiv.org/abs/2510.05150) [![Website-Link][im-web]](https://aclanthology.org/2026.sigdial-1.33/) 📄
  - _全双工聆听时使用显式时序思考 token。_
- **[2025-08]** **Mini-Omni-Reasoner** - Mini-Omni-Reasoner: Token-Level Thinking-in-Speaking in Large Speech Models. [![arXiv-2508.15827](https://img.shields.io/badge/arXiv--2508.15827-b31b1b.svg)](https://arxiv.org/abs/2508.15827) [![Website-Link][im-web]](https://github.com/xzf-thu/Mini-Omni-Reasoner) 📄
  - _生成时交错静默思考 token 与口语 token。_
- **[2025-07] [ICLR'26]** **STITCH** - STITCH: Simultaneous Thinking and Talking with Chunked Reasoning for Spoken Language Models. [![arXiv-2507.15375](https://img.shields.io/badge/arXiv--2507.15375-b31b1b.svg)](https://arxiv.org/abs/2507.15375) [![Website-Link][im-web]](https://d223302.github.io/STITCH/) 📄
  - _交错生成推理与口语片段，利用播放时间计算下一部分回答。_

<a id="agentic"></a>
## 🛠️ 5. Agentic 交互模型与 Harness

在对话持续进行时调用工具、检索知识或执行长任务的交互系统。Harness 是组织上下文、工具、任务状态、权限与结果投递的运行时——位于前台模型之外（或环绕其周围）。

<a id="agentic-native"></a>
### 5.1 原生工具 / RAG / 动作通道

- [⭐️] **[2026-12]** **MiniCPM-o 5.5** - MiniCPM-o 5.5 Full-Duplex Omni Agent with OmniAgent-Flow. [![Website-Link][im-web]](https://github.com/OpenBMB/MiniCPM-o) [![Docs-Link][im-docs]](https://platform.modelbest.cn/console/docs/api/o5_5) 🔒
  - _OmniAgent-Flow 用时分复用交错调度语音、推理与工具调用。需显式开启 `fc_duplex: true` 才支持工具和外部事件。12 月 23 日发布的是 API，另有开放运行时 CPM-o Desktop。_
- **[2026-12]** **Higgs Realtime 1.5** - Boson Higgs Realtime 1.5 with Asynchronous Tools and Visual Input. [![Blog-Link][im-blog]](https://www.boson.ai/blog/higgs-realtime-1-5) [![Docs-Link][im-docs]](https://docs.boson.ai/models/higgs-realtime/overview) 🔒
  - _12 月 3 日 API 更新：边说边自适应推理、流式摄像头画面与可取消的后台调用。取消待处理请求无法撤销工具已经完成的操作。_
- **[2026-12]** **HY Realtime** - Tencent Hunyuan End-to-End Voice Interaction via TRTC. [![Website-Link][im-web]](https://cloud.tencent.com/document/product/647/142547) [![Docs-Link][im-docs]](https://cloud.tencent.com/document/product/647/140385) 🔒
  - _12 月 21 日 TRTC 文档：`trtc-hy` 支持语义断句、边听边预推理、搜索和函数调用。MCP 服务由应用方提供，该 S2S 模式不含视频。_
- **[2026-12]** **Fish Audio Realtime1-Mini** - Realtime1-Mini Audio Reasoning and Tool Calling with Streaming Turn Detection. [![Code-GitHub][im-code]](https://github.com/fishaudio/fish-realtime) [![HF-Model][im-hf]](https://huggingface.co/fishaudio/realtime1-mini-thinker) [![Blog-Link][im-blog]](https://fish.audio/blog/fish-audio-realtime1-mini/) 🔓
  - _开放的 Thinker 直接读取音频，输出文本或工具调用。自部署需配合 ATD 和流式 TTS，托管语音系统则使用独立的 Live 3 模型。_
- **[2026-12]** **Duplex-Text-2** - Streaming Text Dialogue with Inline Reasoning and Asynchronous Tools. [![HF-Model][im-hf]](https://huggingface.co/Trelis/Duplex-text-2) 🔓
  - _在 80 ms 文本时间轴上交错处理带说话人标签的输入、静默推理块与异步工具结果。语音部署仍需流式 ASR 和 TTS。_
- **[2026-12]** **AmphionLive-VoiceControl-9B** - AmphionLive Streaming Voice Control for Desktop Actions. [![Code-GitHub][im-code]](https://github.com/AmphionTeam/AmphionLive) [![HF-Model][im-hf]](https://huggingface.co/AmphionLive/AmphionLive-VoiceControl-9B) 🔓
  - _12 月 16 日发布的权重每 80 ms 接收音频，按解码器速度生成工具调用和屏幕文本，生成时仍检测打断。与 AmphionLive-1.0 不同，本版不含 Talker。_
- [⭐️] **[2026-12]** **AmphionLive-1.0** - AmphionLive: An Open-Source Full-Duplex Voice Interaction Agent. [![arXiv-2612.13684](https://img.shields.io/badge/arXiv--2612.13684-b31b1b.svg)](https://arxiv.org/abs/2612.13684) [![Website-Link][im-web]](https://amphionlive.github.io/) [![Code-GitHub][im-code]](https://github.com/AmphionTeam/AmphionLive) [![HF-Model][im-hf]](https://huggingface.co/AmphionLive/AmphionLive-1.0-9B) [![Data-Link][im-data]](https://huggingface.co/datasets/AmphionLive/EmiliaDuplex) 🔓
  - _即使文本已经生成完毕，让话预测头仍每 80 ms 检查一次打断。Thinker 可直接调工具或委派长任务给后台智能体；流式 Talker 独立合成语音。_
- **[2026-11]** **ZPFly-Omni** - ZPFly-Omni Streaming Multimodal Dialogue with Spoken Tool Calling. [![HF-Model][im-hf]](https://huggingface.co/AustinZhang/ZPFly-Omni) 🔓
  - _基于 Realtime-Venus-Omni 适配的中英双语模型，在同一前台处理一秒语音块、视觉上下文与工具调用。_
- **[2026-11]** **Duopra** - Duopra: From Full-Duplex Conversation to Full-Duplex Agency. [![arXiv-2611.25773](https://img.shields.io/badge/arXiv--2611.25773-b31b1b.svg)](https://arxiv.org/abs/2611.25773) [![Code-GitHub][im-code]](https://github.com/cyChen2003/duopra) [![HF-Model][im-hf]](https://huggingface.co/Chechen123/Duopra) 🧩
  - _同一策略按秒决定轮次状态、说出的词和不发声的动作。后台委派只是同一通道中的可选工具。训练代码公开，权重需接受访问条件。_
- **[2026-10]** **Rime Prism** - Rime Prism Speech-to-Speech Model with Editable Intermediate Text. [![Blog-Link][im-blog]](https://www.rime.ai/resources/prism-first-speech-to-speech-for-enterprise) [![Docs-Link][im-docs]](https://docs.rime.ai/docs/changelog) 🔒
  - _工具调用可与说话并行。发声前保留可检查的中间文本，应用可在播报前审核或改写即将说出的内容。_
- **[2026-10]** **Phonic-1 / 1.1** - Phonic Speech-to-Speech Agents with Early Tool Execution. [![Website-Link][im-web]](https://phonic.ai/blog/phonic-1) [![Blog-Link][im-blog]](https://phonic.ai/blog/phonic-1-1) 🔒
  - _10 月 29 日发布的 Phonic-1 可在用户说完前发起工具调用。11 月 23 日的 1.1 更新针对犹豫停顿和背景人声改进接话。_
- **[2026-10]** **Nova 2.5 Sonic** - Amazon Nova 2.5 Sonic. [![Website-Link][im-web]](https://aws.amazon.com/about-aws/whats-new/2026/10/amazon-nova-2.5-Sonic/) [![Docs-Link][im-docs]](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-nova-2-5-sonic.html) 🔒
  - _`amazon.nova-2-5-sonic` 通过 Bedrock 双向流式接口提供可配置的打断控制。工具可在后台异步执行，对话仍可继续。_
- **[2026-10]** **Heard Enough to Act** - Heard Enough to Act: Early Tool Calling in Spoken Dialogue Systems. [![arXiv-2610.34653](https://img.shields.io/badge/arXiv--2610.34653-b31b1b.svg)](https://arxiv.org/abs/2610.34653) 📄
  - _在合成对话中标注最早能确定工具及全部必填参数的语音前缀。分块策略判断何时信息足够，再由下游模块组装调用。_
- **[2026-10]** **Apriel Voice 27B Preview** - Apriel Voice 27B Preview: An Open Model for Speech, Reasoning, and Tool Use. [![arXiv-2610.40738](https://img.shields.io/badge/arXiv--2610.40738-b31b1b.svg)](https://arxiv.org/abs/2610.40738) [![HF-Model][im-hf]](https://huggingface.co/ServiceNow-AI/Apriel-Voice-27B-preview) 🔓
  - _将语音映射到 Gemma 4 主干，生成文本或结构化工具调用。轮次控制和语音合成由应用层负责。_
- **[2026-09]** **StepAudio 3 Realtime** - StepAudio 3 Realtime Technical Report. [![arXiv-2609.14005](https://img.shields.io/badge/arXiv--2609.14005-b31b1b.svg)](https://arxiv.org/abs/2609.14005) [![Website-Link][im-web]](https://platform.stepfun.ai/docs/en/announcements/stepaudio-3-release) [![Blog-Link][im-blog]](https://static.stepfun.com/blog/stepaudio3/realtime/) [![Docs-Link][im-docs]](https://platform.stepfun.ai/docs/en/guides/models/stepaudio-3-realtime) 🔒
  - _双路语音、边说边推理与异步任务执行。`stepaudio-3-realtime` 于 2026-12-18 正式上线，`-preview` 旧 ID 计划于 2026-12-31（UTC+8）停用。_
- **[2026-09]** **Qwen3.8-Omni-Flash-Realtime** - Qwen3.8-Omni: Towards Native Omni-Modal Agents. [![arXiv-2609.25611](https://img.shields.io/badge/arXiv--2609.25611-b31b1b.svg)](https://arxiv.org/abs/2609.25611) [![Code-GitHub][im-code]](https://github.com/QwenLM/Qwen-Live-Harness) [![Docs-Link][im-docs]](https://www.alibabacloud.com/help/en/model-studio/qwen3-8-omni-flash-realtime) 🔒
  - _流式接收音频与图像帧，支持打断、函数调用和 MCP 工具，输出音频与文本。普通 `qwen3.8-omni-flash` 端点只输出文本。_
- [⭐️] **[2026-09]** **Qwen-Audio-3.1-Realtime** - Qwen-Audio-3.1-Realtime: Towards Reliable Agentic Voice Interaction. [![arXiv-2609.25176](https://img.shields.io/badge/arXiv--2609.25176-b31b1b.svg)](https://arxiv.org/abs/2609.25176) [![Website-Link][im-web]](https://qwenaudio.github.io/qwen-audio-3.1-realtime/) [![Blog-Link][im-blog]](https://qwenaudio.github.io/blog/qwen-audio-3-1-realtime/) [![Docs-Link][im-docs]](https://www.alibabacloud.com/help/en/model-studio/qwen-audio-3-1-realtime-flash) 🔒
  - _Plus 与 2026-10-27 新增的 Flash 将轮次控制与回复生成分开。报告中的持续任务 Harness 原型使用 3.0 前台；内置委派见 3.1 Live。_
- **[2026-09]** **NemotronLabs VoiceChat 11B** - NemotronLabs VoiceChat: An Open Full-duplex Speech-to-Speech Model with Tool Calling Capabilities. [![arXiv-2609.21967](https://img.shields.io/badge/arXiv--2609.21967-b31b1b.svg)](https://arxiv.org/abs/2609.21967) [![Code-GitHub][im-code]](https://github.com/NVIDIA-NeMo/Speech/tree/nemotron-labs-voicechat) [![HF-Model][im-hf]](https://huggingface.co/nvidia/NVIDIA-NemotronLabs-VoiceChat-11B) 🔓
  - _流式编码器连接并行的助手文本头与函数调用头；辅助 RNN-T 转写用户语音，流式 TTS 合成回复。_
- [⭐️] **[2026-07]** **gpt-realtime-2.1** - OpenAI GPT Realtime 2.1 / 2.1 mini. [![Website-Link][im-web]](https://developers.openai.com/api/docs/changelog) [![Docs-Link][im-docs]](https://developers.openai.com/api/docs/models/gpt-realtime-2.1) 🔒
  - _7 月 6 日在 `/v1/realtime` 上线，支持可配置推理与工具调用。与可委派后台的 GPT-Live 会话是不同接口。_
- **[2026-05]** **DuplexSLA** - DuplexSLA: A Full-Duplex Spoken Language Model with Synchronized Speech, Language, and Action. [![arXiv-2605.20755](https://img.shields.io/badge/arXiv--2605.20755-b31b1b.svg)](https://arxiv.org/abs/2605.20755) [![Code-GitHub][im-code]](https://github.com/hyzhang24/DuplexSLA) 🧩
  - _以 160 ms 为单位联合建模用户音频、助手语音和结构化动作。公开资源含 DuplexSLA-Bench，未核实完整模型权重。_
- **[2026-04] [ACL'26]** **VoxMind** - VoxMind: An End-to-End Agentic Spoken Dialogue System. [![arXiv-2604.15710](https://img.shields.io/badge/arXiv--2604.15710-b31b1b.svg)](https://arxiv.org/abs/2604.15710) [![Code-GitHub][im-code]](https://github.com/MM-Speech/VoxMind) [![HF-Model][im-hf]](https://huggingface.co/leungtianle/VoxMind) 🔓
  - _端到端智能体口语对话，含规划与工具执行。_
- **[2026-04] [ICML'26]** **MoshiRAG** - MoshiRAG: Asynchronous Knowledge Retrieval for Full-Duplex Speech Language Models. [![arXiv-2604.12928](https://img.shields.io/badge/arXiv--2604.12928-b31b1b.svg)](https://arxiv.org/abs/2604.12928) [![Code-GitHub][im-code]](https://github.com/kyutai-labs/moshi-rag) [![HF-Model][im-hf]](https://huggingface.co/kyutai/moshika-rag-pytorch-bf16) [![Blog-Link][im-blog]](https://kyutai.org/blog/2026-04-30-moshi-rag/) 🔓
  - _检索 token 在说话时触发异步查询，参考文本编码器将结果注入当前回复。公开权重仅覆盖前台，检索后端另配。_
- **[2025-12]** **Nova 2 Sonic** - Amazon Nova 2 Sonic: Bidirectional Speech with Async Tools. [![Website-Link][im-web]](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-nova-2-sonic.html) [![Docs-Link][im-docs]](https://docs.aws.amazon.com/nova/latest/nova2-userguide/sonic-async-tools.html) 🔒
  - _用户改口不会自动取消未完成的工具调用。结果仍送回模型，由模型判断是否继续采用。Bedrock 仍将该版本列为可用。_
- **[2025-10] [ICML'26]** **Stream RAG** - Stream RAG: Instant and Accurate Spoken Dialogue Systems with Streaming Tool Usage. [![arXiv-2510.02044](https://img.shields.io/badge/arXiv--2510.02044-b31b1b.svg)](https://arxiv.org/abs/2510.02044) [![Website-Link][im-web]](https://proceedings.mlr.press/v306/arora26a.html) 📄
  - _用户话未说完时就预测并发起工具查询，再把检索到的文本融入语音回答。_
- **[2025-07]** **Voxtral** - Voxtral. [![arXiv-2507.13264](https://img.shields.io/badge/arXiv--2507.13264-b31b1b.svg)](https://arxiv.org/abs/2507.13264) [![Website-Link][im-web]](https://huggingface.co/mistralai/Voxtral-Mini-3B-2507) [![HF-Model][im-hf]](https://huggingface.co/mistralai/Voxtral-Small-24B-2507) [![Blog-Link][im-blog]](https://mistral.ai/news/voxtral) 🔓
  - _Mini（3B）和 Small（24B）直接接收语音，输出文本或函数调用，均不生成语音回复。_
- **[2025-07]** **Step-Audio 2** - Step-Audio 2 Technical Report. [![arXiv-2507.16632](https://img.shields.io/badge/arXiv--2507.16632-b31b1b.svg)](https://arxiv.org/abs/2507.16632) [![Website-Link][im-web]](https://chat.stepfun.com/research/en/step-audio2) [![Docs-Link][im-docs]](https://platform.stepfun.com/docs/zh/guides/models/deprecations) 🔒
  - _完整版支持原生工具调用。阶跃星辰公告将托管的 `step-audio-2` 和 `step-audio-2-mini` 列为预计于 2026-12-24 下线，未确认实际停服。公告不涉及另行发布的 mini 权重。_
- **[2025-06]** **UITron-Speech** - UITron-Speech: Towards Automated GUI Agents Based on Speech Instructions. [![arXiv-2506.11127](https://img.shields.io/badge/arXiv--2506.11127-b31b1b.svg)](https://arxiv.org/abs/2506.11127) [![Code-GitHub][im-code]](https://github.com/UITron-hub/UITron-Speech) [![HF-Model][im-hf]](https://huggingface.co/hj611/qwen25_omni_stage2_d1) 🔓
  - _根据语音指令与屏幕截图预测 GUI 操作。基准使用合成指令，不测操作过程中的连续语音纠正。_
- **[2025-02] [ACL'25]** **WavRAG** - WavRAG: Audio-Integrated Retrieval Augmented Generation for Spoken Dialogue Models. [![arXiv-2502.14727](https://img.shields.io/badge/arXiv--2502.14727-b31b1b.svg)](https://arxiv.org/abs/2502.14727) [![Website-Link][im-web]](https://aclanthology.org/2025.acl-long.613/) 📄
  - _WavRetriever 直接用语音检索音频和文本的联合索引，无需先转写问题。_
- **[2025-01]** **GLM-Realtime** - Zhipu GLM-Realtime audiovisual API. [![Docs-Link][im-docs]](https://docs.bigmodel.cn/cn/guide/models/sound-and-video/glm-realtime) 🔒
  - _WebSocket 接口接收音频和视频帧，支持函数调用及服务端或客户端 VAD。仅凭可打断不能认定原生语音全双工。_
- **[2024-12]** **AsyncLM** - Asynchronous LLM Function Calling. [![arXiv-2412.07017](https://img.shields.io/badge/arXiv--2412.07017-b31b1b.svg)](https://arxiv.org/abs/2412.07017) 📄
  - _非阻塞函数调用，结果返回时用中断 token 注入。_

<a id="agentic-harness"></a>
### 5.2 交互 Harness 与运行时

- **[2026-12]** **X-Live Dual** - X-Live: Concurrent Speaking and Acting in Real-Time Voice Agents. [![arXiv-2612.14829](https://img.shields.io/badge/arXiv--2612.14829-b31b1b.svg)](https://arxiv.org/abs/2612.14829) [![Website-Link][im-web]](https://hengtaowu.github.io/xlive/) [![Code-GitHub][im-code]](https://github.com/HengtaoWu/xlive) [![HF-Model][im-hf]](https://huggingface.co/HengtaoWu/X-Live-Dual) 🧩
  - _级联语音前台的对话分支与门控工具分支共享预填充，可边说边委派、修改、查看或取消任务。Dual 权重需接受访问条件，Base 可直接获取。_
- **[2026-12]** **SHINE / Talk2Switch** - Speak, Plan, Switch: A Benchmark and Interactive Agent Harness for Acting on Evolving User Intent. [![arXiv-2612.37610](https://img.shields.io/badge/arXiv--2612.37610-b31b1b.svg)](https://arxiv.org/abs/2612.37610) [![Website-Link][im-web]](https://geyi-fan.github.io/Talk2Switch/) 📄
  - _用户口头改动要求后，带版本的任务管理器拒绝过期计划。Talk2Switch 测试机器人能否从先前动作留下的物理状态切换目标，无需重置环境。_
- **[2026-12]** **MiniSkydive** - MiniSkydive: Exploring Open-Source Full-Duplex Agents for Real-Time Computer Use and Interaction. [![arXiv-2612.35593](https://img.shields.io/badge/arXiv--2612.35593-b31b1b.svg)](https://arxiv.org/abs/2612.35593) [![Code-GitHub][im-code]](https://github.com/MiG-NJU/MiniSkydive) 🧩
  - _将持续语音与屏幕感知同可打断的 GUI 执行解耦。快速动作和慢速规划共享同一模型上下文，按需回看原始历史。_
- **[2026-12]** **LiveAct** - LiveAct: A Lightweight Agentic Full-Duplex Speech-to-Speech Framework. [![arXiv-2612.32383](https://img.shields.io/badge/arXiv--2612.32383-b31b1b.svg)](https://arxiv.org/abs/2612.32383) [![Code-GitHub][im-code]](https://github.com/ictnlp/LiveAct) [![HF-Model][im-hf]](https://huggingface.co/ICTNLP/LiveAct) 🔓
  - _一秒一轮，将不播报的任务描述交给后台解析工具参数，结果在分块边界回流。开放的是 MiniCPM-o 4.5 的 LoRA 与音频投影层权重。_
- **[2026-12]** **L3Voice-4B** - Mid-Layer Speech Alignment: From 2.4-Second Closed-Form Ridge to Local Full-Duplex Tool-Using Voice Agents. [![arXiv-2612.14970](https://img.shields.io/badge/arXiv--2612.14970-b31b1b.svg)](https://arxiv.org/abs/2612.14970) [![Code-GitHub][im-code]](https://github.com/aswincsekar/l3-voice) [![HF-Model][im-hf]](https://huggingface.co/aswincsekar/L3Voice-4B) 🔓
  - _开放的桥接层将 Whisper 编码特征注入冻结的 Qwen3.5-4B 第三层。本地 MLX 运行时配合系统回声消除处理打断和异步工具调用。_
- [⭐️] **[2026-12]** **Inkling Interaction** - Thinking Machines Lab Inkling Interaction. [![Blog-Link][im-blog]](https://thinkingmachines.ai/news/inkling-interaction/) 🔒
  - _每个 200 ms 微轮次都可分出并行解码分支，直接调工具或管理多个后台会话，结果并回实时流。美国区体验开放，API 仅向部分合作方预览。_
- **[2026-12]** **CPM-o Desktop** - OpenBMB Desktop Interaction Harness for Full-Duplex Speech and Background Agents. [![Website-Link][im-web]](https://openbmb.cn/en/application/cpm-o-desktop) [![Code-GitHub][im-code]](https://github.com/OpenBMB/CPM-o-Desktop) [![Docs-Link][im-docs]](https://openbmb.cn/docs/en/applications/cpmo-desktop/reference/config) 🧩
  - _将实时语音端点与独立配置的任务模型或编程智能体配对。运行时管理权限，向前台回传简短口播，完整结果保留在屏幕上。_
- [⭐️] **[2026-12]** **AmphionLive-1.0** - AmphionLive: An Open-Source Full-Duplex Voice Interaction Agent. [![arXiv-2612.13684](https://img.shields.io/badge/arXiv--2612.13684-b31b1b.svg)](https://arxiv.org/abs/2612.13684) [![Website-Link][im-web]](https://amphionlive.github.io/) [![Code-GitHub][im-code]](https://github.com/AmphionTeam/AmphionLive) [![HF-Model][im-hf]](https://huggingface.co/AmphionLive/AmphionLive-1.0-9B) [![Data-Link][im-data]](https://huggingface.co/datasets/AmphionLive/EmiliaDuplex) 🔓
  - _即使文本已经生成完毕，让话预测头仍每 80 ms 检查一次打断。Thinker 可直接调工具或委派长任务给后台智能体；流式 Talker 独立合成语音。_
- **[2026-12]** **ALICE / Project Alicization** - Project Alicization Technical Report: Building ALICE, a Modular Full-Duplex AI Companion with Long-Term Memory and Expressive Speech. [![arXiv-2612.28911](https://img.shields.io/badge/arXiv--2612.28911-b31b1b.svg)](https://arxiv.org/abs/2612.28911) [![Code-GitHub][im-code]](https://github.com/kkcc-1/Alicization) [![HF-Model][im-hf]](https://huggingface.co/kkcc-x/Alice-Live) 🧩
  - _可提前起草回复，但等用户交出发言权后才执行外部写操作，长任务通过 ACP 委派。所附权重为 TTS 适配器与风格分类器，并非整个智能体。_
- [⭐️] **[2026-11]** **Qwen-Audio-3.1-Live** - Qwen-Audio-3.1-Live with Interleaved Speech States and Asynchronous Delegation. [![Website-Link][im-web]](https://help.aliyun.com/zh/model-studio/qwen-audio-live) [![Blog-Link][im-blog]](https://qwenaudio.github.io/blog/qwen-audio-3-1-live/) [![Docs-Link][im-docs]](https://www.alibabacloud.com/help/en/model-studio/qwen-audio-live-client-events) 🔒
  - _`qwen-audio-3.1-live` 是服务 ID。双工前台交错处理音频与助手状态（`session.model=qwen-audio-4.0-realtime-preview`，`turn_detection.type=duplex`）。Client 模式由应用按 `delegation_id` 回传进展与结果，Responses 模式则由服务端投递。_
- **[2026-10]** **SteerablePlex** - SteerablePlex: Can We Steer Full-Duplex Models? [![arXiv-2610.12201](https://img.shields.io/badge/arXiv--2610.12201-b31b1b.svg)](https://arxiv.org/abs/2610.12201) 📄
  - _Actor-Director Harness 支持在线指令注入与 GDPO；提出 SimIF-Bench 评测模拟器指令遵循。_
- **[2026-10]** **Sesame Agents (Oct 2026)** - Sesame Agentic Voice Assistants with Updated Conversational Speech Model. [![Website-Link][im-web]](https://link.sesame.com/docs/) [![Blog-Link][im-blog]](https://www.sesame.com/journal/a-new-form-of-eyewear) [![Docs-Link][im-docs]](https://link.sesame.com/docs/changelog/) 🔒
  - _10 月的语音助手增加电脑操作与日历工具。11 月 14 日的 Sesame Link v0.1.43 实验性支持用语音跟进、打断与审批 Hermes 和 OpenCode 会话。_
- **[2026-10]** **Jarvis** - Jarvis: Coordination Deserves a Brain of Its Own in Agentic Interactive Models. [![arXiv-2610.23804](https://img.shields.io/badge/arXiv--2610.23804-b31b1b.svg)](https://arxiv.org/abs/2610.23804) [![Website-Link][im-web]](https://amphionteam.github.io/Jarvis-Demo/) [![Code-GitHub][im-code]](https://github.com/AmphionTeam/Jarvis) 🧩
  - _Jarvis-Audio/Omni 大小脑协同 Harness；JEV 选择绑定任务版本的类型化操作，代码校验执行与结果投递。_
- **[2026-10]** **Heartbeat Thinking** - Heartbeat Thinking: Speculative Reasoning and Tool Execution While Listening in Realtime Voice Agents. [![arXiv-2610.26233](https://img.shields.io/badge/arXiv--2610.26233-b31b1b.svg)](https://arxiv.org/abs/2610.26233) 📄
  - _定时触发 Thinker 读取增量转写，不中断先前调用。共享记录将已完成的推理和工具结果交给轮末启动的 Responder。_
- **[2026-10]** **DuplexAgent-RSI** - DuplexAgent-RSI: Recursive Harness Improvement for Full-Duplex Voice Agent Collaboration. [![arXiv-2610.11299](https://img.shields.io/badge/arXiv--2610.11299-b31b1b.svg)](https://arxiv.org/abs/2610.11299) [![Website-Link][im-web]](https://amphionteam.github.io/DuplexAgent-RSI-Demo/) [![Code-GitHub][im-code]](https://github.com/AmphionTeam/DuplexAgent-RSI) 🧩
  - _六个可编辑 Harness 模块协调双工对话与委派。11 月发布的代码包含模拟器，以及根据带时间戳的失败轨迹迭代 Harness 的闭环。_
- [⭐️] **[2026-09]** **qwen-audio-agent** - Qwen-Audio-Agent Technical Report. [![arXiv-2609.25195](https://img.shields.io/badge/arXiv--2609.25195-b31b1b.svg)](https://arxiv.org/abs/2609.25195) [![Code-GitHub][im-code]](https://github.com/QwenAudio/qwen-audio-agent) 🧩
  - _运行时区分停止播报与取消任务，也区分执行完成与结果送达。后台智能体使用独立上下文，可请求授权。_
- **[2026-09]** **Venus Harness** - Realtime-Venus Harness: Dual-Loop Task Execution and Speech Delivery. [![Code-GitHub][im-code]](https://github.com/inclusionAI/Realtime-Venus) 🧩
  - _组织 Venus 任务循环、权限与语音投递的运行时。_
- **[2026-09]** **Gander Runtime** - Gander Agent Orchestration Runtime. [![Code-GitHub][im-code]](https://github.com/Omni-Interaction-Gander/Omni-Interaction-Agent) 🧩
  - _Gander 的任务状态机、权限、上下文与投递运行时。_
- [⭐️] **[2026-08]** **Qwen-Live-Harness** - Qwen-Live-Harness: Realtime Perception, Watch, and Task Delegation. [![Code-GitHub][im-code]](https://github.com/QwenLM/Qwen-Live-Harness) 🧩
  - _实时感知 + 主动监看 + 任务委派运行时。_
- **[2026-07]** **Qwen-MM-Plugins** - Qwen-MM-Plugins: Multimodal Tools for Existing Agent Harnesses. [![Code-GitHub][im-code]](https://github.com/QwenLM/Qwen-MM-Plugins) 🧩
  - _为现有智能体 Harness 增添多模态工具插件包。_
- **[2026-07]** **Cicero** - Cicero: Self-Hosted Voice Client for Coding Agent Harnesses. [![Code-GitHub][im-code]](https://github.com/5uck1ess/cicero) 🧩
  - _本地语音客户端，对接 Claude Code/Codex/Gemini/ACP。_
- **[2026-07]** **AnovaX** - AnovaX: A Local, Multi-Agent Voice Assistant with LLM Planning, Typed Executors, and Adaptive Recovery. [![arXiv-2607.15367](https://img.shields.io/badge/arXiv--2607.15367-b31b1b.svg)](https://arxiv.org/abs/2607.15367) 📄
  - _本地多智能体语音助手，含类型化执行器与自适应恢复。_
- **[2026-03]** **StreamingClaw** - StreamingClaw Technical Report. [![arXiv-2603.22120](https://img.shields.io/badge/arXiv--2603.22120-b31b1b.svg)](https://arxiv.org/abs/2603.22120) [![Website-Link][im-web]](https://jackyu6.github.io/StreamingClaw-Page/) 📄
  - _监看智能体在实时视频中跟踪用户指定的事件，触发提醒或工具调用。报告中的系统主要接收视觉和文本输入，通过语音合成播报。_
- **[2026-03]** **DuplexCascade** - DuplexCascade: Full-Duplex Speech-to-Speech Dialogue with VAD-Free Cascaded ASR-LLM-TTS Pipeline and Micro-Turn Optimization. [![arXiv-2603.09180](https://img.shields.io/badge/arXiv--2603.09180-b31b1b.svg)](https://arxiv.org/abs/2603.09180) [![Code-GitHub][im-code]](https://github.com/sbintuitions/DuplexCascade) 🧩
  - _无 VAD 级联双工系统，采用微轮次控制策略。_
- **[2025-12]** **gamechat** - gamechat: Voice Supervisor for Coding Agents. [![Code-GitHub][im-code]](https://github.com/zdql/gamechat) 🧩
  - _实时语音前台将命名任务委派给 Claude Code/Codex。_
- **[2025-12]** **XTalk** - X-Talk: On the Underestimated Potential of Modular Speech-to-Speech Dialogue System. [![arXiv-2512.18706](https://img.shields.io/badge/arXiv--2512.18706-b31b1b.svg)](https://arxiv.org/abs/2512.18706) [![Code-GitHub][im-code]](https://github.com/xcc-zach/xtalk) 🧩
  - _系统级全双工语音交互，工程化同步层。_
- **[2025-10]** **VoiceMode** - VoiceMode: MCP Voice Tools for Coding Agents. [![Website-Link][im-web]](https://voicemode.dev) [![Code-GitHub][im-code]](https://github.com/mbailey/voicemode) 🧩
  - _MCP 服务/插件，为编程智能体添加语音对话工具。_
- **[2025-09]** **Strands BidiAgent** - AWS Strands BidiAgent for Bidirectional Voice Agents. [![Blog-Link][im-blog]](https://strandsagents.com/blog/bidi-agents-now-ga/) [![Docs-Link][im-docs]](https://strandsagents.com/docs/user-guide/sdk/bidi/) 🧩
  - _Strands 双向流、打断与并发工具支持。2026-10-05 正式 GA，支持 Nova Sonic、OpenAI 与 Gemini 语音模型。_
- **[2025-09]** **Letta Voice** - Letta Stateful Voice Agents with Sleep-Time Memory Compute. [![Code-GitHub][im-code]](https://github.com/letta-ai/letta-voice) 🧩
  - _语音智能体，含睡眠期后台记忆/计算循环。_
- **[2025-09]** **FireRedChat** - FireRedChat: A Pluggable, Full-Duplex Voice Interaction System with Cascaded and Semi-Cascaded Implementations. [![arXiv-2509.06502](https://img.shields.io/badge/arXiv--2509.06502-b31b1b.svg)](https://arxiv.org/abs/2509.06502) [![Website-Link][im-web]](https://fireredteam.github.io/demos/firered_chat/) [![Code-GitHub][im-code]](https://github.com/FireRedTeam/FireRedChat) 🧩
  - _级联/半级联双工，含轮次控制、工具与 LiveKit 部署。_
- **[2025-06]** **CleanS2S** - CleanS2S: Single-file Framework for Proactive Speech-to-Speech Interaction. [![arXiv-2506.01268](https://img.shields.io/badge/arXiv--2506.01268-b31b1b.svg)](https://arxiv.org/abs/2506.01268) [![Code-GitHub][im-code]](https://github.com/opendilab/CleanS2S) 🧩
  - _开放主动/实时语音对话流水线，含双工控制模块。_
- **[2025-06]** **Cartesia Line** - Cartesia Line Voice Agent SDK. [![Code-GitHub][im-code]](https://github.com/cartesia-ai/line) [![Docs-Link][im-docs]](https://docs.cartesia.ai/line/sdk/overview) 🧩
  - _SDK：后台工具在语音打断后仍可继续。_
- **[2025-06]** **AURA** - AURA: Agent for Understanding, Reasoning, and Automated Tool Use in Voice-Driven Tasks. [![arXiv-2506.23049](https://img.shields.io/badge/arXiv--2506.23049-b31b1b.svg)](https://arxiv.org/abs/2506.23049) [![Code-GitHub][im-code]](https://github.com/Sentientia/Aura) 🧩
  - _ReAct 智能体根据语音转写文本推理并调用工具，独立的语音合成器负责播报回复。_
- **[2025-05]** **Unmute** - Kyutai Unmute: Low-Latency Modular Speech Interaction Stack. [![Website-Link][im-web]](https://kyutai.org/unmute/) [![Code-GitHub][im-code]](https://github.com/kyutai-labs/unmute) [![Blog-Link][im-blog]](https://kyutai.org/blog/2025-07-03-tts-unmute-open-source/) 🧩
  - _流式语音识别判断用户何时交出话轮，文本大模型尚未生成完回复时即可开始语音合成。2025 年 5 月 22 日公布，7 月 3 日开放代码。_
- **[2025-05]** **Google ADK Live** - Google ADK Live / Streaming Agent Runtime. [![Docs-Link][im-docs]](https://adk.dev/streaming/) 🧩
  - _Google ADK 中的双向流式智能体运行时。_
- **[2025-05]** **GenAI Processors** - Google GenAI Processors for Live Async Function Calling. [![Code-GitHub][im-code]](https://github.com/google-gemini/genai-processors) [![Docs-Link][im-docs]](https://google-gemini.github.io/genai-processors/) 🧩
  - _组合 Live API 流与异步函数调用的开放库。_
- **[2025-05]** **Azure Voice Live** - Microsoft Azure Voice Live API. [![Blog-Link][im-blog]](https://devblogs.microsoft.com/foundry/whats-new-in-microsoft-foundry-ignite-2026/) [![Docs-Link][im-docs]](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/voice-live-how-to) 🔒
  - _Foundry 语音智能体于 11 月正式可用。另有 `microsoft-realtime-flash-1` 预览版，接收语音和文本，经 Azure TTS 发声；它与 MAI Realtime 1 不同。_
- **[2025-04]** **OpenAI Chat-Supervisor** - OpenAI Realtime Agents: Chat-Supervisor Pattern. [![Code-GitHub][im-code]](https://github.com/openai/openai-realtime-agents) 🧩
  - _实时模型负责交谈，文本 Supervisor 跑工具/工作流。_
- **[2025-03]** **WebNav** - WebNav: An Intelligent Agent for Voice-Controlled Web Navigation. [![arXiv-2503.13843](https://img.shields.io/badge/arXiv--2503.13843-b31b1b.svg)](https://arxiv.org/abs/2503.13843) 📄
  - _Whisper 转写语音指令，控制器根据截图和带编号的网页元素规划下一步，另一个大模型将其转成浏览器操作。_
- **[2025-03]** **OpenAvatarChat** - OpenAvatarChat: Real-Time Digital Human Interaction System. [![Code-GitHub][im-code]](https://github.com/HumanAIGC-Engineering/OpenAvatarChat) 🧩
  - _开放实时数字人对话交互系统。_
- **[2025-03]** **OpenAI Agents SDK Voice** - OpenAI Agents SDK Voice Workflows. [![Docs-Link][im-docs]](https://openai.github.io/openai-agents-python/voice/quickstart/) 🧩
  - _VoicePipeline 先转写语音，再执行含工具调用和智能体交接的工作流，最后流式输出合成语音。_
- **[2025-02]** **FastRTC** - FastRTC: Interactive Audio/Video Transport for Agents. [![Code-GitHub][im-code]](https://github.com/gradio-app/fastrtc) 🧩
  - _语音智能体的交互音视频传输与回调层。_
- **[2024-10]** **HF speech-to-speech** - Hugging Face speech-to-speech Realtime Pipeline. [![Code-GitHub][im-code]](https://github.com/huggingface/speech-to-speech) 🧩
  - _社区模块化实时语音到语音流水线模板。_
- **[2024-10]** **Async-Tool FSM** - Asynchronous Tool Usage for Real-Time Agents. [![arXiv-2410.21620](https://img.shields.io/badge/arXiv--2410.21620-b31b1b.svg)](https://arxiv.org/abs/2410.21620) 📄
  - _实时智能体非阻塞工具的事件驱动状态机运行时，相当于在 Talker 旁运行的 System-2。_
- **[2024-08]** **TEN** - TEN Framework / TEN Agent: Realtime Multimodal Agents. [![Code-GitHub][im-code]](https://github.com/TEN-framework/ten-framework) 🧩
  - _可组合实时多模态智能体框架与参考智能体。_
- **[2024-05]** **Pipecat** - Pipecat: Composable Realtime Voice & Multimodal Agent Framework. [![Code-GitHub][im-code]](https://github.com/pipecat-ai/pipecat) [![Docs-Link][im-docs]](https://docs.pipecat.ai/overview/introduction) 🧩
  - _可组合实时语音与多模态智能体流水线框架。_
- **[2024-01]** **LiveKit Agents** - LiveKit Agents: Realtime Voice Agent Framework. [![Code-GitHub][im-code]](https://github.com/livekit/agents) [![Docs-Link][im-docs]](https://docs.livekit.io/agents/) 🧩
  - _语音智能体框架与教程，覆盖轮次检测、打断、工具执行和实时模型接入。实际双工能力取决于所选模型和会话配置。_
- **[2023-11]** **Open-LLM-VTuber** - Open-LLM-VTuber. [![Code-GitHub][im-code]](https://github.com/Open-LLM-VTuber/Open-LLM-VTuber) 🧩
  - _适合产品壳层研究，不是新的 speech foundation model。_
- **[2023-04]** **AudioGPT** - AudioGPT: Understanding and Generating Speech, Music, Sound, and Talking Head. [![arXiv-2304.12995](https://img.shields.io/badge/arXiv--2304.12995-b31b1b.svg)](https://arxiv.org/abs/2304.12995) [![Code-GitHub][im-code]](https://github.com/AIGC-Audio/AudioGPT) 🧩
  - _文本大模型选择并串联独立的语音识别、语音合成、音乐与声音处理工具。_

<a id="agentic-frameworks"></a>
### 5.3 语音 Agent 框架与 SDK

- **[2026-11]** **EMIP** - EMIP: Embodied Multi-Party Interaction Platform. [![arXiv-2611.29333](https://img.shields.io/badge/arXiv--2611.29333-b31b1b.svg)](https://arxiv.org/abs/2611.29333) [![Code-GitHub][im-code]](https://github.com/AI-Humans-Lab/EMIP-Embodied-Multi-Party-Interaction-Platform) 🧩
  - _支持多人和多个智能体边说边行动的共享虚拟环境。MCP 接口提供观测、动作与音频输入输出，发布的是实验平台而非机器人权重。_
- **[2025-12]** **XTalk** - X-Talk: On the Underestimated Potential of Modular Speech-to-Speech Dialogue System. [![arXiv-2512.18706](https://img.shields.io/badge/arXiv--2512.18706-b31b1b.svg)](https://arxiv.org/abs/2512.18706) [![Code-GitHub][im-code]](https://github.com/xcc-zach/xtalk) 🧩
  - _系统级全双工语音交互，工程化同步层。_
- **[2025-09]** **Strands BidiAgent** - AWS Strands BidiAgent for Bidirectional Voice Agents. [![Blog-Link][im-blog]](https://strandsagents.com/blog/bidi-agents-now-ga/) [![Docs-Link][im-docs]](https://strandsagents.com/docs/user-guide/sdk/bidi/) 🧩
  - _Strands 双向流、打断与并发工具支持。2026-10-05 正式 GA，支持 Nova Sonic、OpenAI 与 Gemini 语音模型。_
- **[2025-09]** **FireRedChat** - FireRedChat: A Pluggable, Full-Duplex Voice Interaction System with Cascaded and Semi-Cascaded Implementations. [![arXiv-2509.06502](https://img.shields.io/badge/arXiv--2509.06502-b31b1b.svg)](https://arxiv.org/abs/2509.06502) [![Website-Link][im-web]](https://fireredteam.github.io/demos/firered_chat/) [![Code-GitHub][im-code]](https://github.com/FireRedTeam/FireRedChat) 🧩
  - _级联/半级联双工，含轮次控制、工具与 LiveKit 部署。_
- **[2025-06]** **CleanS2S** - CleanS2S: Single-file Framework for Proactive Speech-to-Speech Interaction. [![arXiv-2506.01268](https://img.shields.io/badge/arXiv--2506.01268-b31b1b.svg)](https://arxiv.org/abs/2506.01268) [![Code-GitHub][im-code]](https://github.com/opendilab/CleanS2S) 🧩
  - _开放主动/实时语音对话流水线，含双工控制模块。_
- **[2025-05]** **Unmute** - Kyutai Unmute: Low-Latency Modular Speech Interaction Stack. [![Website-Link][im-web]](https://kyutai.org/unmute/) [![Code-GitHub][im-code]](https://github.com/kyutai-labs/unmute) [![Blog-Link][im-blog]](https://kyutai.org/blog/2025-07-03-tts-unmute-open-source/) 🧩
  - _流式语音识别判断用户何时交出话轮，文本大模型尚未生成完回复时即可开始语音合成。2025 年 5 月 22 日公布，7 月 3 日开放代码。_
- **[2025-05]** **Google ADK Live** - Google ADK Live / Streaming Agent Runtime. [![Docs-Link][im-docs]](https://adk.dev/streaming/) 🧩
  - _Google ADK 中的双向流式智能体运行时。_
- **[2025-03]** **OpenAvatarChat** - OpenAvatarChat: Real-Time Digital Human Interaction System. [![Code-GitHub][im-code]](https://github.com/HumanAIGC-Engineering/OpenAvatarChat) 🧩
  - _开放实时数字人对话交互系统。_
- **[2025-03]** **OpenAI Agents SDK Voice** - OpenAI Agents SDK Voice Workflows. [![Docs-Link][im-docs]](https://openai.github.io/openai-agents-python/voice/quickstart/) 🧩
  - _VoicePipeline 先转写语音，再执行含工具调用和智能体交接的工作流，最后流式输出合成语音。_
- **[2025-02]** **FastRTC** - FastRTC: Interactive Audio/Video Transport for Agents. [![Code-GitHub][im-code]](https://github.com/gradio-app/fastrtc) 🧩
  - _语音智能体的交互音视频传输与回调层。_
- **[2024-10]** **HF speech-to-speech** - Hugging Face speech-to-speech Realtime Pipeline. [![Code-GitHub][im-code]](https://github.com/huggingface/speech-to-speech) 🧩
  - _社区模块化实时语音到语音流水线模板。_
- **[2024-08]** **TEN** - TEN Framework / TEN Agent: Realtime Multimodal Agents. [![Code-GitHub][im-code]](https://github.com/TEN-framework/ten-framework) 🧩
  - _可组合实时多模态智能体框架与参考智能体。_
- **[2024-05]** **Pipecat** - Pipecat: Composable Realtime Voice & Multimodal Agent Framework. [![Code-GitHub][im-code]](https://github.com/pipecat-ai/pipecat) [![Docs-Link][im-docs]](https://docs.pipecat.ai/overview/introduction) 🧩
  - _可组合实时语音与多模态智能体流水线框架。_
- **[2024-01]** **LiveKit Agents** - LiveKit Agents: Realtime Voice Agent Framework. [![Code-GitHub][im-code]](https://github.com/livekit/agents) [![Docs-Link][im-docs]](https://docs.livekit.io/agents/) 🧩
  - _语音智能体框架与教程，覆盖轮次检测、打断、工具执行和实时模型接入。实际双工能力取决于所选模型和会话配置。_
- **[2023-11]** **Open-LLM-VTuber** - Open-LLM-VTuber. [![Code-GitHub][im-code]](https://github.com/Open-LLM-VTuber/Open-LLM-VTuber) 🧩
  - _适合产品壳层研究，不是新的 speech foundation model。_

<a id="agentic-memory"></a>
### 5.4 交互智能体的记忆

- **[2026-12]** **MiniSkydive** - MiniSkydive: Exploring Open-Source Full-Duplex Agents for Real-Time Computer Use and Interaction. [![arXiv-2612.35593](https://img.shields.io/badge/arXiv--2612.35593-b31b1b.svg)](https://arxiv.org/abs/2612.35593) [![Code-GitHub][im-code]](https://github.com/MiG-NJU/MiniSkydive) 🧩
  - _将持续语音与屏幕感知同可打断的 GUI 执行解耦。快速动作和慢速规划共享同一模型上下文，按需回看原始历史。_
- **[2026-12]** **ALICE / Project Alicization** - Project Alicization Technical Report: Building ALICE, a Modular Full-Duplex AI Companion with Long-Term Memory and Expressive Speech. [![arXiv-2612.28911](https://img.shields.io/badge/arXiv--2612.28911-b31b1b.svg)](https://arxiv.org/abs/2612.28911) [![Code-GitHub][im-code]](https://github.com/kkcc-1/Alicization) [![HF-Model][im-hf]](https://huggingface.co/kkcc-x/Alice-Live) 🧩
  - _可提前起草回复，但等用户交出发言权后才执行外部写操作，长任务通过 ACP 委派。所附权重为 TTS 适配器与风格分类器，并非整个智能体。_
- **[2026-10]** **Two-Resolution Context** - Diagnosing and Mitigating Long-Session Degradation in Full-Duplex Speech Models. [![arXiv-2610.34991](https://img.shields.io/badge/arXiv--2610.34991-b31b1b.svg)](https://arxiv.org/abs/2610.34991) [![Website-Link][im-web]](https://kimjunho333.github.io/dmlsd-fdsm/) [![Code-GitHub][im-code]](https://github.com/KIMJUNHO333/dmlsd-fdsm-code) 🧩
  - _完整保留近期语音并压缩较早的上下文，利用闭环模拟器追踪长会话中的响应性、口语内容和音色一致性。_
- **[2026-10]** **PERSIST** - PERSIST: Who-What-When Memory Across Sessions for Full-Duplex Spoken Dialogue. [![arXiv-2610.07725](https://img.shields.io/badge/arXiv--2610.07725-b31b1b.svg)](https://arxiv.org/abs/2610.07725) 📄
  - _跨会话 Who-What-When 持久记忆与 SpokenTrace 诊断基准；复用对话骨干特征实现低延迟检索。_
- **[2026-10]** **OneStreamer** - OneStreamer: Unifying Perception, Memory, and Proactive Response in Streaming Video Interaction. [![arXiv-2610.01762](https://img.shields.io/badge/arXiv--2610.01762-b31b1b.svg)](https://arxiv.org/abs/2610.01762) [![Code-GitHub][im-code]](https://github.com/MCG-NJU/OneStreamer) [![HF-Model][im-hf]](https://huggingface.co/MCG-NJU/OneStreamer-4B) 🔓
  - _4B 流式视频 LLM，含主动分层字幕记忆与状态转移学习；OneStreamer-1M 训练集约百万条记录。_
- **[2026-10]** **DuplexLedger** - DuplexLedger: Benchmarking Transactional Memory in Full-Duplex Speech Agents. [![arXiv-2610.27581](https://img.shields.io/badge/arXiv--2610.27581-b31b1b.svg)](https://arxiv.org/abs/2610.27581) [![Code-GitHub][im-code]](https://github.com/lyx-researcher/DuplexLedger) [![Data-Link][im-data]](https://huggingface.co/datasets/dontdef/DuplexLedger) 🧩
  - _在 1,094 段中英合成会话中，检查打断、附和及旁人交谈时哪些事实应写入、更新、忽略或保留。_
- **[2026-08]** **VoiceMem** - VoiceMem: Streaming Dual-Brain Memory for Real-Time Interaction. [![arXiv-2608.26005](https://img.shields.io/badge/arXiv--2608.26005-b31b1b.svg)](https://arxiv.org/abs/2608.26005) 📄
  - _在双工语音时延内的流式事实/情感记忆库。_
- **[2026-03]** **VoiceAgentRAG** - VoiceAgentRAG: Solving the RAG Latency Bottleneck in Real-Time Voice Agents Using Dual-Agent Architectures. [![arXiv-2603.02206](https://img.shields.io/badge/arXiv--2603.02206-b31b1b.svg)](https://arxiv.org/abs/2603.02206) [![Code-GitHub][im-code]](https://github.com/SalesforceAIResearch/VoiceAgentRAG) 🧩
  - _慢速 Thinker 预测后续话题，提前将文档存入语义缓存。快速 Talker 在下一次请求时优先读缓存，未命中才检索。_
- **[2025-09]** **EgoMem** - EgoMem: Lifelong Memory Agent for Full-duplex Omnimodal Models. [![arXiv-2509.11914](https://img.shields.io/badge/arXiv--2509.11914-b31b1b.svg)](https://arxiv.org/abs/2509.11914) [![Data-Link][im-data]](https://huggingface.co/datasets/yqyao/EgoMem-eval) 🧩
  - _人脸与声音检索、双工对话及记忆更新异步运行。公开的是含干净和带噪语音的评测数据，并非模型权重。_

<a id="agentic-computer-use"></a>
### 5.5 语音驱动的电脑操作

- **[2026-12]** **Skydive-Neo** - Skydive-Neo: An Open-Source Native Full-Duplex Voice Computer-Use Agent. [![arXiv-2612.36607](https://img.shields.io/badge/arXiv--2612.36607-b31b1b.svg)](https://arxiv.org/abs/2612.36607) 📄
  - _通过因果音频适配器将语音与 GUI 观测接入冻结 VLM 以解码动作。论文的 OSWorld 测试使用合成语音；尚未核实公开代码与权重。_
- **[2026-12]** **Skydive** - OpenAI Skydive for Real-Time Desktop Control. [![Blog-Link][im-blog]](https://openai.com/index/meet-skydive/) [![Docs-Link][im-docs]](https://help.openai.com/en/articles/20001745-using-skydive-on-mac-and-windows) 🔒
  - _用户话未说完即可开始操作，执行中可继续接收纠正。官方展示的反馈是屏幕文字与标注，证明的是边听边做，不能据此推断同时听说。_
- **[2026-12]** **MiniSkydive** - MiniSkydive: Exploring Open-Source Full-Duplex Agents for Real-Time Computer Use and Interaction. [![arXiv-2612.35593](https://img.shields.io/badge/arXiv--2612.35593-b31b1b.svg)](https://arxiv.org/abs/2612.35593) [![Code-GitHub][im-code]](https://github.com/MiG-NJU/MiniSkydive) 🧩
  - _将持续语音与屏幕感知同可打断的 GUI 执行解耦。快速动作和慢速规划共享同一模型上下文，按需回看原始历史。_
- **[2026-12]** **AmphionLive-VoiceControl-9B** - AmphionLive Streaming Voice Control for Desktop Actions. [![Code-GitHub][im-code]](https://github.com/AmphionTeam/AmphionLive) [![HF-Model][im-hf]](https://huggingface.co/AmphionLive/AmphionLive-VoiceControl-9B) 🔓
  - _12 月 16 日发布的权重每 80 ms 接收音频，按解码器速度生成工具调用和屏幕文本，生成时仍检测打断。与 AmphionLive-1.0 不同，本版不含 Talker。_
- **[2025-06]** **UITron-Speech** - UITron-Speech: Towards Automated GUI Agents Based on Speech Instructions. [![arXiv-2506.11127](https://img.shields.io/badge/arXiv--2506.11127-b31b1b.svg)](https://arxiv.org/abs/2506.11127) [![Code-GitHub][im-code]](https://github.com/UITron-hub/UITron-Speech) [![HF-Model][im-hf]](https://huggingface.co/hj611/qwen25_omni_stage2_d1) 🔓
  - _根据语音指令与屏幕截图预测 GUI 操作。基准使用合成指令，不测操作过程中的连续语音纠正。_
- **[2025-03]** **WebNav** - WebNav: An Intelligent Agent for Voice-Controlled Web Navigation. [![arXiv-2503.13843](https://img.shields.io/badge/arXiv--2503.13843-b31b1b.svg)](https://arxiv.org/abs/2503.13843) 📄
  - _Whisper 转写语音指令，控制器根据截图和带编号的网页元素规划下一步，另一个大模型将其转成浏览器操作。_

<a id="streaming-omni"></a>
## 👁️ 6. 流式 Omni 与主动视觉交互

持续感知、自主决定回应时机与生成语音是不同能力。由用户提问触发的流式视频问答，与主动判断介入时机的模型分开收录。

<a id="streaming-omni-assistants"></a>
### 6.1 流式 / 双工 Omni 助手

- **[2026-12]** **Sage-Interaction** - Sage-Interaction, an Omni Interaction Model with Agentic Task Delegation. [![arXiv-2612.02084](https://img.shields.io/badge/arXiv--2612.02084-b31b1b.svg)](https://arxiv.org/abs/2612.02084) [![Website-Link][im-web]](https://internlm.github.io/Sage-Interaction/) [![Code-GitHub][im-code]](https://github.com/InternLM/Sage-Interaction) [![HF-Model][im-hf]](https://huggingface.co/internlm/Sage-Interaction) 🔓
  - _9B 前台按秒处理视听流，选择听、说或委派。后台只看到任务请求，带任务 ID 的结果以工具消息回流，由前台择机播报。_
- **[2026-12]** **Movens-Live** - Movens-Live: Humanoid Full-Duplex Interaction with Concurrent Speech and Whole-Body Motion. [![arXiv-2612.33213](https://img.shields.io/badge/arXiv--2612.33213-b31b1b.svg)](https://arxiv.org/abs/2612.33213) [![Code-GitHub][im-code]](https://github.com/yediong/Movens-Live) [![HF-Model][im-hf]](https://huggingface.co/Tinghong-Ye66/Movens-Live) 🔓
  - _语音与动作共享视听感知，分别维护记忆。行为状态回写减少过早接管，跨事件过渡学习让新语音指令打断当前动作时的切换更平滑。权重需搭配 Qwen2.5-Omni-3B。_
- [⭐️] **[2026-12]** **MiniCPM-o 5.5** - MiniCPM-o 5.5 Full-Duplex Omni Agent with OmniAgent-Flow. [![Website-Link][im-web]](https://github.com/OpenBMB/MiniCPM-o) [![Docs-Link][im-docs]](https://platform.modelbest.cn/console/docs/api/o5_5) 🔒
  - _OmniAgent-Flow 用时分复用交错调度语音、推理与工具调用。需显式开启 `fc_duplex: true` 才支持工具和外部事件。12 月 23 日发布的是 API，另有开放运行时 CPM-o Desktop。_
- **[2026-12]** **MOSS-Live 1.1** - MOSS-Live 1.1 with Proactive Vision and Asynchronous Tasks. [![Website-Link][im-web]](https://www.moss.cn/en/models/moss-live) [![Blog-Link][im-blog]](https://www.moss.cn/blog/moss-live-1-1-upgrade-outperforms-gpt-doubao-interaction) [![Docs-Link][im-docs]](https://platform.moss.cn/docs/models/moss-live-1.1) 🔒
  - _12 月 14 日更新：选择何时插入多人对话，监看视觉线索并委派长任务。视频需用 WebSocket，WebRTC 仅语音。旧版 1.0 ID 现映射到 1.1。_
- [⭐️] **[2026-12]** **Inkling Interaction** - Thinking Machines Lab Inkling Interaction. [![Blog-Link][im-blog]](https://thinkingmachines.ai/news/inkling-interaction/) 🔒
  - _每个 200 ms 微轮次都可分出并行解码分支，直接调工具或管理多个后台会话，结果并回实时流。美国区体验开放，API 仅向部分合作方预览。_
- **[2026-12]** **Higgs Realtime 1.5** - Boson Higgs Realtime 1.5 with Asynchronous Tools and Visual Input. [![Blog-Link][im-blog]](https://www.boson.ai/blog/higgs-realtime-1-5) [![Docs-Link][im-docs]](https://docs.boson.ai/models/higgs-realtime/overview) 🔒
  - _12 月 3 日 API 更新：边说边自适应推理、流式摄像头画面与可取消的后台调用。取消待处理请求无法撤销工具已经完成的操作。_
- [⭐️] **[2026-12]** **Gemini Live Duplex 1** - Gemini Live Duplex 1 for Full-Duplex Audio and Video. [![Website-Link][im-web]](https://ai.google.dev/gemini-api/docs/changelog) [![Blog-Link][im-blog]](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-live-duplex-1/) [![Docs-Link][im-docs]](https://ai.google.dev/gemini-api/docs/live-api/duplex) 🔒
  - _仅通过 Live Interactions API（`v1beta`）提供。说话时持续处理 200 ms 音频帧和每秒一帧的视频，由内置后台模型推理、调用工具。区别于轮次式 `gemini-live-1`。_
- **[2026-12]** **Gemini Live 1** - Gemini Live 1 for Turn-Based Realtime Audio and Video. [![Website-Link][im-web]](https://ai.google.dev/gemini-api/docs/models/gemini-live-1) [![Blog-Link][im-blog]](https://ai.google.dev/gemini-api/docs/changelog) [![Docs-Link][im-docs]](https://ai.google.dev/gemini-api/docs/live-api) 🔒
  - _12 月 16 日正式支持 Live Interactions 与 BidiGenerateContent。支持 VAD、打断、主动视频和后台推理期间的语音进度播报；对话仍按轮次组织。_
- [⭐️] **[2026-12]** **GPT-Live-1.2** - OpenAI GPT-Live-1.2 with Live Video Input and Audio-Aware Delegation. [![Website-Link][im-web]](https://developers.openai.com/api/docs/guides/live-delegation) [![Blog-Link][im-blog]](https://developers.openai.com/api/docs/changelog) [![Docs-Link][im-docs]](https://developers.openai.com/api/docs/models/gpt-live-1.2) 🔒
  - _新增 WebRTC 视频，`speech_eagerness` 在启动时设置。创建会话时可开启 `include_input_audio`（默认关闭），向 Responses 后台发送转写及用户最近一轮末尾最多 15 秒的可用原声。_
- **[2026-12]** **D2-Omni** - Can Your Large Language Model Play Rock Paper Scissors with You? [![arXiv-2612.31981](https://img.shields.io/badge/arXiv--2612.31981-b31b1b.svg)](https://arxiv.org/abs/2612.31981) [![Website-Link][im-web]](https://penguinfish1688.github.io/D2-Omni/) [![HF-Model][im-hf]](https://huggingface.co/penguinfish1688/D2-Omni-mix-v2-step3000) 🔓
  - _在 D2 的 80 ms 语音更新周期上接入每秒一帧的视觉流。链接为实验权重，尚未确认与论文评测版本完全一致。_
- **[2026-12]** **Bandera** - Bandera: A Cascaded Multimodal Full-Duplex System with Audio-Visual Turn-Taking. [![arXiv-2612.37717](https://img.shields.io/badge/arXiv--2612.37717-b31b1b.svg)](https://arxiv.org/abs/2612.37717) 📄
  - _VLM 指定要监看的事件，独立视听轮次模型持续决定开口、等待或打断，语音识别和合成由外部模块完成。_
- **[2026-11]** **ZPFly-Omni** - ZPFly-Omni Streaming Multimodal Dialogue with Spoken Tool Calling. [![HF-Model][im-hf]](https://huggingface.co/AustinZhang/ZPFly-Omni) 🔓
  - _基于 Realtime-Venus-Omni 适配的中英双语模型，在同一前台处理一秒语音块、视觉上下文与工具调用。_
- **[2026-11]** **Higgs Realtime Duplex** - Higgs Realtime Duplex: Face to Face, Working in the Background. [![Website-Link][im-web]](https://www.boson.ai/higgs-realtime-duplex) [![Blog-Link][im-blog]](https://www.boson.ai/blog/higgs-realtime-duplex) 📄
  - _技术预览，并非 1.5 API。前台按 160 ms 分块对齐语音和视觉事件，既能直接调用工具，也可选择将复杂请求委派给后台。_
- **[2026-11]** **Duo v1** - Duo: A Reciprocal World Model for Full-Duplex Interaction. [![arXiv-2611.15131](https://img.shields.io/badge/arXiv--2611.15131-b31b1b.svg)](https://arxiv.org/abs/2611.15131) [![Website-Link][im-web]](https://duo-v1.github.io/) [![Code-GitHub][im-code]](https://github.com/inclusionAI/Duo) [![HF-Model][im-hf]](https://huggingface.co/inclusionAI/Duo-1.0-causal-base) 🔓
  - _Intent 模型决定如何参与交互，Realization 按因果分块生成音视频，双方可同时行动。与 MiniCPM-Duo 是不同项目。_
- **[2026-11]** **AURA 2.0 (Video)** - Beyond Answering: Learning to Speak First and Act in Streaming Video. [![arXiv-2611.17048](https://img.shields.io/badge/arXiv--2611.17048-b31b1b.svg)](https://arxiv.org/abs/2611.17048) [![Website-Link][im-web]](https://aurateam2026.github.io/Aura-2.0/) [![Code-GitHub][im-code]](https://github.com/aurateam2026/Aura2.0) [![HF-Model][im-hf]](https://huggingface.co/aurateam/AURA_2) 🔓
  - _可根据实时画面主动发起对话，场景变化时还可替换正在播报的回复。语音链路使用外部 ASR 与 TTS。_
- **[2026-10]** **JAVIS** - JAVIS: Joint Audio-Visual Interaction and Streaming for Real-Time Conversational Agents. [![arXiv-2610.22499](https://img.shields.io/badge/arXiv--2610.22499-b31b1b.svg)](https://arxiv.org/abs/2610.22499) [![Website-Link][im-web]](https://mm.kaist.ac.kr/projects/JAVIS) 📄
  - _端到端流式框架，共享 LLM 表征经 Joint Refined Head 驱动语音与面部支路；含 JAVIS-Syn 语料。_
- **[2026-10]** **EgoVoice** - EgoVoice: Proactive Spoken Assistance from Egocentric Multimodal Streams. [![arXiv-2610.12248](https://img.shields.io/badge/arXiv--2610.12248-b31b1b.svg)](https://arxiv.org/abs/2610.12248) [![Website-Link][im-web]](https://egocentricvoice.github.io/) 📄
  - _从第一人称视听流训练与评测主动口语助手，决定何时开口与说什么。_
- [⭐️] **[2026-09]** **Realtime-Venus** - Realtime-Venus: A full-duplex interaction system with asynchronous delegation. [![arXiv-2609.13814](https://img.shields.io/badge/arXiv--2609.13814-b31b1b.svg)](https://arxiv.org/abs/2609.13814) [![Website-Link][im-web]](https://realtime-venus.github.io/) [![Code-GitHub][im-code]](https://github.com/inclusionAI/Realtime-Venus) [![HF-Model][im-hf]](https://huggingface.co/inclusionAI/Realtime-Venus) 🔓
  - _Audio 与 Omni 是两个独立的 9B 前台，按一秒分块，在同一时间轴处理输入、语音和委派事件；另一控制环异步执行任务。_
- **[2026-09]** **Qwen3.8-Omni-Flash-Realtime** - Qwen3.8-Omni: Towards Native Omni-Modal Agents. [![arXiv-2609.25611](https://img.shields.io/badge/arXiv--2609.25611-b31b1b.svg)](https://arxiv.org/abs/2609.25611) [![Code-GitHub][im-code]](https://github.com/QwenLM/Qwen-Live-Harness) [![Docs-Link][im-docs]](https://www.alibabacloud.com/help/en/model-studio/qwen3-8-omni-flash-realtime) 🔒
  - _流式接收音频与图像帧，支持打断、函数调用和 MCP 工具，输出音频与文本。普通 `qwen3.8-omni-flash` 端点只输出文本。_
- [⭐️] **[2026-09]** **Gander** - Multimodal Duplex Interaction Agent. [![arXiv-2609.08977](https://img.shields.io/badge/arXiv--2609.08977-b31b1b.svg)](https://arxiv.org/abs/2609.08977) [![Website-Link][im-web]](https://omni-interaction-gander.github.io/Omni-Interaction-Agent/) [![Code-GitHub][im-code]](https://github.com/Omni-Interaction-Gander/Omni-Interaction-Agent) [![HF-Model][im-hf]](https://huggingface.co/Gander-Omni/Gander) 🔓
  - _基于 MiniCPM-o 4.5 的前台按秒交错处理视听输入、控制 token 与回复，后台大脑并行处理长任务。_
- [⭐️] **[2026-08]** **SeedRealtime / Doubao-Seed-Realtime-1.0** - SeedRealtime: An Audio-Visual Full-Duplex LLM. [![Website-Link][im-web]](https://docs.volcengine.com/docs/doubao-voice/product-dynamics-1?lang=zh) [![Blog-Link][im-blog]](https://seed.bytedance.com/en/seedrealtime) [![Docs-Link][im-docs]](https://docs.volcengine.com/docs/doubao-voice/seedrealtime?lang=zh) 🔒
  - _8 月 5 日发布，11 月列入火山引擎产品动态。`session.model=1.3.0.0` 在双工语音上增加摄像头或屏幕画面（最高 2 FPS），支持视觉触发与工具调用。_
- **[2026-06]** **Wan-Streamer** - Wan-Streamer v0.1: End-to-end Real-time Interactive Foundation Models. [![arXiv-2606.25041](https://img.shields.io/badge/arXiv--2606.25041-b31b1b.svg)](https://arxiv.org/abs/2606.25041) 📄
  - _端到端实时交互 Omni 流式原型。_
- **[2026-06]** **JoyAI-VL-Interaction** - JoyAI-VL-Interaction: Real-Time Vision-Language Interaction Intelligence. [![arXiv-2606.14777](https://img.shields.io/badge/arXiv--2606.14777-b31b1b.svg)](https://arxiv.org/abs/2606.14777) [![Code-GitHub][im-code]](https://github.com/jd-opensource/JoyAI-VL-Interaction) [![HF-Model][im-hf]](https://huggingface.co/jdopensource/JoyAI-VL-Interaction) [![Data-Link][im-data]](https://huggingface.co/datasets/jdopensource/JoyAI-VL-Interaction) 🔓
  - _视觉语言模型逐秒判断静默、回应或委派。语音交互由外围 ASR 与 TTS 提供。_
- **[2026-06]** **DuplexOmni** - DuplexOmni: Real-Time Listening, Seeing, Thinking, and Speaking for Full-Duplex Interaction. [![arXiv-2606.09186](https://img.shields.io/badge/arXiv--2606.09186-b31b1b.svg)](https://arxiv.org/abs/2606.09186) [![Code-GitHub][im-code]](https://github.com/MuyeHuang/DuplexOmni) [![HF-Model][im-hf]](https://huggingface.co/MuyeHuang/DuplexOmni) 🔓
  - _流式视听交互层生成语音，可插拔的思考层异步执行复杂推理和工具调用。_
- **[2026-04]** **Qwen3.5-Omni** - Qwen3.5-Omni Technical Report. [![arXiv-2604.15804](https://img.shields.io/badge/arXiv--2604.15804-b31b1b.svg)](https://arxiv.org/abs/2604.15804) [![Docs-Link][im-docs]](https://www.alibabacloud.com/help/en/model-studio/qwen3-5-omni-plus-realtime) 🔒
  - _阿里云文档列出 Plus Realtime 托管 API 的函数调用、联网搜索和语义打断能力；这些功能不足以证明模型采用全双工架构。_
- [⭐️] **[2026-04]** **MiniCPM-o 4.5** - MiniCPM-o 4.5: Towards Real-Time Full-Duplex Omni-Modal Interaction. [![arXiv-2604.27393](https://img.shields.io/badge/arXiv--2604.27393-b31b1b.svg)](https://arxiv.org/abs/2604.27393) [![Code-GitHub][im-code]](https://github.com/OpenBMB/MiniCPM-o) [![HF-Model][im-hf]](https://huggingface.co/openbmb/MiniCPM-o-4_5) 🔓
  - _9B Omni 模型，端侧时分复用音视频与输出流。_
- **[2026-01]** **ROMA** - ROMA: Real-time Omni-Multimodal Assistant with Interactive Streaming Understanding. [![arXiv-2601.10323](https://img.shields.io/badge/arXiv--2601.10323-b31b1b.svg)](https://arxiv.org/abs/2601.10323) [![Website-Link][im-web]](https://eureka-maggie.github.io/ROMA_show/) [![Code-GitHub][im-code]](https://github.com/Eureka-Maggie/ROMA) [![HF-Model][im-hf]](https://huggingface.co/EurekaTian/ROMA) [![Data-Link][im-data]](https://huggingface.co/datasets/EurekaTian/ROMA_proactive) 🔓
  - _Speak Head 按秒处理视听输入并判断是否回应，公开权重包含 Thinker、Talker 和波形合成模块。_
- **[2025-10]** **Ming-flash-omni** - Ming-Flash-Omni: Large MoE Omni Generation Models. [![Code-GitHub][im-code]](https://github.com/inclusionAI/Ming) [![HF-Model][im-hf]](https://huggingface.co/inclusionAI/Ming-flash-omni-2.0) 🔓
  - _2025 年 10 月发布预览版；所链接的 2.0 权重于 2026 年 2 月发布，使用同一通道生成语音、音效和音乐。_
- **[2025-10]** **LongCat-Flash-Omni** - LongCat-Flash-Omni Technical Report. [![arXiv-2511.00279](https://img.shields.io/badge/arXiv--2511.00279-b31b1b.svg)](https://arxiv.org/abs/2511.00279) [![Code-GitHub][im-code]](https://github.com/meituan-longcat/LongCat-Flash-Omni) [![HF-Model][im-hf]](https://huggingface.co/meituan-longcat/LongCat-Flash-Omni) 🔓
  - _按块交错处理音视频特征，并流式生成语音。_
- **[2025-09]** **X-Streamer** - X-Streamer: Unified Human World Modeling with Audiovisual Interaction. [![arXiv-2509.21574](https://img.shields.io/badge/arXiv--2509.21574-b31b1b.svg)](https://arxiv.org/abs/2509.21574) [![Website-Link][im-web]](https://byteaigc.github.io/X-Streamer/) 📄
  - _给定一张人像，Actor 将 Thinker 的隐状态解码为时间对齐的文本、语音与视频片段，驱动实时数字人。_
- [⭐️] **[2025-09]** **Qwen3-Omni** - Qwen3-Omni Technical Report. [![arXiv-2509.17765](https://img.shields.io/badge/arXiv--2509.17765-b31b1b.svg)](https://arxiv.org/abs/2509.17765) [![Code-GitHub][im-code]](https://github.com/QwenLM/Qwen3-Omni) [![HF-Model][im-hf]](https://huggingface.co/Qwen/Qwen3-Omni-30B-A3B-Instruct) [![Docs-Link][im-docs]](https://github.com/QwenLM/Qwen3-Omni/blob/main/cookbooks/audio_function_call.ipynb) 🔓
  - _Instruct 模型流式生成文本和语音。语音函数调用示例输出结构化调用请求，由应用执行。_
- **[2025-06]** **Stream-Omni** - Stream-Omni: Simultaneous Multimodal Interactions with Large Language-Vision-Speech Model. [![arXiv-2506.13642](https://img.shields.io/badge/arXiv--2506.13642-b31b1b.svg)](https://arxiv.org/abs/2506.13642) [![Code-GitHub][im-code]](https://github.com/ictnlp/Stream-Omni) [![HF-Model][im-hf]](https://huggingface.co/ICTNLP/stream-omni-8b) 🔓
  - _在语音交互中显示输入转写和回复文本。展示这些中间结果与边听边说是不同的能力。_
- **[2025-03]** **Qwen2.5-Omni** - Qwen2.5-Omni Technical Report. [![arXiv-2503.20215](https://img.shields.io/badge/arXiv--2503.20215-b31b1b.svg)](https://arxiv.org/abs/2503.20215) [![Code-GitHub][im-code]](https://github.com/QwenLM/Qwen2.5-Omni) [![HF-Model][im-hf]](https://huggingface.co/Qwen/Qwen2.5-Omni-7B) [![Blog-Link][im-blog]](https://qwenlm.github.io/blog/qwen2.5-omni/) 🔓
  - _Talker 根据 Thinker 的文本和隐状态流式生成语音 token。两者是同一模型的组成部分，并非两个独立的对话智能体。_
- **[2025-03] [CVPR'26]** **MoshiVis** - Vision-Speech Models: Teaching Speech Models to Converse about Images. [![arXiv-2503.15633](https://img.shields.io/badge/arXiv--2503.15633-b31b1b.svg)](https://arxiv.org/abs/2503.15633) [![Website-Link][im-web]](https://kyutai.org/moshivis/) [![Code-GitHub][im-code]](https://github.com/kyutai-labs/moshivis) [![HF-Model][im-hf]](https://huggingface.co/kyutai/moshika-vis-pytorch-bf16) 🔓
  - _通过门控交叉注意力，Moshi 可在边听边说的双工对话中讨论一张图片。权重已包含视觉编码器。_
- **[2025-01]** **VITA-1.5** - VITA-1.5: Towards GPT-4o Level Real-Time Vision and Speech Interaction. [![arXiv-2501.01957](https://img.shields.io/badge/arXiv--2501.01957-b31b1b.svg)](https://arxiv.org/abs/2501.01957) [![Code-GitHub][im-code]](https://github.com/VITA-MLLM/VITA) [![HF-Model][im-hf]](https://huggingface.co/VITA-MLLM/VITA-1.5) 🔓
  - _升级双模型 Omni 交互，支持流式语音与视觉。_
- **[2025-01]** **GLM-Realtime** - Zhipu GLM-Realtime audiovisual API. [![Docs-Link][im-docs]](https://docs.bigmodel.cn/cn/guide/models/sound-and-video/glm-realtime) 🔒
  - _WebSocket 接口接收音频和视频帧，支持函数调用及服务端或客户端 VAD。仅凭可打断不能认定原生语音全双工。_
- **[2024-12]** **IXC2.5-OL** - InternLM-XComposer2.5-OmniLive: A Comprehensive Multimodal System for Long-term Streaming Video and Audio Interactions. [![arXiv-2412.09596](https://img.shields.io/badge/arXiv--2412.09596-b31b1b.svg)](https://arxiv.org/abs/2412.09596) [![Code-GitHub][im-code]](https://github.com/InternLM/InternLM-XComposer/tree/main/InternLM-XComposer-2.5-OmniLive) [![HF-Model][im-hf]](https://huggingface.co/internlm/internlm-xcomposer2d5-ol-7b) 🔓
  - _感知模块持续根据实时音视频更新短期和长期记忆，用户提问时触发独立的推理模块。_

<a id="when-to-speak"></a>
### 6.2 视觉回应时机与主动解说

- **[2026-12]** **MIRAGE** - MIRAGE: Unlocking Proactive Video Understanding from Image Streams. [![arXiv-2612.11602](https://img.shields.io/badge/arXiv--2612.11602-b31b1b.svg)](https://arxiv.org/abs/2612.11602) [![Code-GitHub][im-code]](https://github.com/kyutai-labs/mirage) [![HF-Model][im-hf]](https://huggingface.co/kyutai/mirage-Qwen3.5-9B) [![Blog-Link][im-blog]](https://kyutai.org/blog/2026-12-08-mirage/) 🔓
  - _借助交叉注意力逐帧决定回复还是保持沉默。模型接收图像和文本，演示中的语音来自 Unmute。_
- **[2026-12]** **Gemini 4 Live** - Gemini 4 Live with Background Reasoning and Proactive Video. [![Website-Link][im-web]](https://ai.google.dev/gemini-api/docs/changelog) [![Docs-Link][im-docs]](https://ai.google.dev/gemini-api/docs/models/gemini-4-live) 🔒
  - _12 月 2 日发布：同一接口可选快速应答或带异步工具的后台推理。Proactive Video 可在摄像头或共享屏幕发生变化时主动发言。_
- **[2026-12]** **BLIP-Live-Jev** - BLIP-Live-Jev: Learning Jev-Style Response Decision Controller for Proactive Streaming Video Assistance. [![arXiv-2612.07612](https://img.shields.io/badge/arXiv--2612.07612-b31b1b.svg)](https://arxiv.org/abs/2612.07612) [![Code-GitHub][im-code]](https://github.com/SalesforceAIResearch/BLIPLiveJev) [![HF-Model][im-hf]](https://huggingface.co/Salesforce/BLIP-Live-Jev) 🔓
  - _开放的是决策控制器：预测 Silence、Hold 或 Response，确定何时调用独立的回答模型，本身不生成答案。_
- **[2026-11]** **AURA 2.0 (Video)** - Beyond Answering: Learning to Speak First and Act in Streaming Video. [![arXiv-2611.17048](https://img.shields.io/badge/arXiv--2611.17048-b31b1b.svg)](https://arxiv.org/abs/2611.17048) [![Website-Link][im-web]](https://aurateam2026.github.io/Aura-2.0/) [![Code-GitHub][im-code]](https://github.com/aurateam2026/Aura2.0) [![HF-Model][im-hf]](https://huggingface.co/aurateam/AURA_2) 🔓
  - _可根据实时画面主动发起对话，场景变化时还可替换正在播报的回复。语音链路使用外部 ASR 与 TTS。_
- **[2026-10]** **OneStreamer** - OneStreamer: Unifying Perception, Memory, and Proactive Response in Streaming Video Interaction. [![arXiv-2610.01762](https://img.shields.io/badge/arXiv--2610.01762-b31b1b.svg)](https://arxiv.org/abs/2610.01762) [![Code-GitHub][im-code]](https://github.com/MCG-NJU/OneStreamer) [![HF-Model][im-hf]](https://huggingface.co/MCG-NJU/OneStreamer-4B) 🔓
  - _4B 流式视频 LLM，含主动分层字幕记忆与状态转移学习；OneStreamer-1M 训练集约百万条记录。_
- **[2026-10]** **EgoVoice** - EgoVoice: Proactive Spoken Assistance from Egocentric Multimodal Streams. [![arXiv-2610.12248](https://img.shields.io/badge/arXiv--2610.12248-b31b1b.svg)](https://arxiv.org/abs/2610.12248) [![Website-Link][im-web]](https://egocentricvoice.github.io/) 📄
  - _从第一人称视听流训练与评测主动口语助手，决定何时开口与说什么。_
- [⭐️] **[2026-08]** **SeedRealtime / Doubao-Seed-Realtime-1.0** - SeedRealtime: An Audio-Visual Full-Duplex LLM. [![Website-Link][im-web]](https://docs.volcengine.com/docs/doubao-voice/product-dynamics-1?lang=zh) [![Blog-Link][im-blog]](https://seed.bytedance.com/en/seedrealtime) [![Docs-Link][im-docs]](https://docs.volcengine.com/docs/doubao-voice/seedrealtime?lang=zh) 🔒
  - _8 月 5 日发布，11 月列入火山引擎产品动态。`session.model=1.3.0.0` 在双工语音上增加摄像头或屏幕画面（最高 2 FPS），支持视觉触发与工具调用。_
- **[2026-06]** **JoyAI-VL-Interaction** - JoyAI-VL-Interaction: Real-Time Vision-Language Interaction Intelligence. [![arXiv-2606.14777](https://img.shields.io/badge/arXiv--2606.14777-b31b1b.svg)](https://arxiv.org/abs/2606.14777) [![Code-GitHub][im-code]](https://github.com/jd-opensource/JoyAI-VL-Interaction) [![HF-Model][im-hf]](https://huggingface.co/jdopensource/JoyAI-VL-Interaction) [![Data-Link][im-data]](https://huggingface.co/datasets/jdopensource/JoyAI-VL-Interaction) 🔓
  - _视觉语言模型逐秒判断静默、回应或委派。语音交互由外围 ASR 与 TTS 提供。_
- **[2026-03]** **StreamingClaw** - StreamingClaw Technical Report. [![arXiv-2603.22120](https://img.shields.io/badge/arXiv--2603.22120-b31b1b.svg)](https://arxiv.org/abs/2603.22120) [![Website-Link][im-web]](https://jackyu6.github.io/StreamingClaw-Page/) 📄
  - _监看智能体在实时视频中跟踪用户指定的事件，触发提醒或工具调用。报告中的系统主要接收视觉和文本输入，通过语音合成播报。_
- **[2026-03]** **Proact-VL** - Proact-VL: A Proactive VideoLLM for Real-Time AI Companions. [![arXiv-2603.03447](https://img.shields.io/badge/arXiv--2603.03447-b31b1b.svg)](https://arxiv.org/abs/2603.03447) 📄
  - _面向实时陪伴介入的主动 VideoLLM。_
- **[2026-01]** **ROMA** - ROMA: Real-time Omni-Multimodal Assistant with Interactive Streaming Understanding. [![arXiv-2601.10323](https://img.shields.io/badge/arXiv--2601.10323-b31b1b.svg)](https://arxiv.org/abs/2601.10323) [![Website-Link][im-web]](https://eureka-maggie.github.io/ROMA_show/) [![Code-GitHub][im-code]](https://github.com/Eureka-Maggie/ROMA) [![HF-Model][im-hf]](https://huggingface.co/EurekaTian/ROMA) [![Data-Link][im-data]](https://huggingface.co/datasets/EurekaTian/ROMA_proactive) 🔓
  - _Speak Head 按秒处理视听输入并判断是否回应，公开权重包含 Thinker、Talker 和波形合成模块。_
- **[2025-12]** **Streamo** - Streaming Video Instruction Tuning. [![arXiv-2512.21334](https://img.shields.io/badge/arXiv--2512.21334-b31b1b.svg)](https://arxiv.org/abs/2512.21334) [![Website-Link][im-web]](https://jiaerxia.github.io/Streamo/) [![Code-GitHub][im-code]](https://github.com/maifoundations/Streamo) [![HF-Model][im-hf]](https://huggingface.co/JiaerX/Streamo_3B) 🔓
  - _3B 模型随视频流预测回应状态 token，决定保持沉默、等待更多画面证据或立即回答。_
- **[2025-12] [ICLR'26]** **MMDuet2** - MMDuet2: Enhancing Proactive Interaction of Video MLLMs with Multi-Turn Reinforcement Learning. [![arXiv-2512.06810](https://img.shields.io/badge/arXiv--2512.06810-b31b1b.svg)](https://arxiv.org/abs/2512.06810) [![Website-Link][im-web]](https://iclr.cc/virtual/2026/poster/10007101) [![Code-GitHub][im-code]](https://github.com/yellow-binary-tree/MMDuet2) [![HF-Model][im-hf]](https://huggingface.co/wangyueqian/MMDuet2) 🔓
  - _通过多轮强化学习，模型在收到新画面时直接生成回复或 `NO REPLY`，无需手动调整触发阈值。_
- **[2025-11] [NeurIPS'25]** **LiveStar** - LiveStar: Live Streaming Assistant for Real-World Online Video Understanding. [![arXiv-2511.05299](https://img.shields.io/badge/arXiv--2511.05299-b31b1b.svg)](https://arxiv.org/abs/2511.05299) [![Code-GitHub][im-code]](https://github.com/sotayang/LiveStar) [![HF-Model][im-hf]](https://huggingface.co/yzy666/LiveStar_8B) 🔓
  - _流式验证解码用一次前向计算判断是否需要更新解说，或继续保持沉默。_
- **[2025-10] [ICLR'26]** **StreamingVLM** - StreamingVLM: Real-Time Understanding for Infinite Video Streams. [![arXiv-2510.09608](https://img.shields.io/badge/arXiv--2510.09608-b31b1b.svg)](https://arxiv.org/abs/2510.09608) [![Website-Link][im-web]](https://hanlab.mit.edu/projects/streamingvlm) [![Code-GitHub][im-code]](https://github.com/mit-han-lab/streaming-vlm) [![HF-Model][im-hf]](https://huggingface.co/mit-han-lab/StreamingVLM) 🔓
  - _按秒学习生成解说词，用省略号表示沉默。KV 缓存保留较短的视频窗口和较长的文本历史。_
- **[2025-08] [EMNLP Findings'26]** **StreamAgent** - StreamAgent: Towards Anticipatory Agents for Streaming Video Understanding. [![arXiv-2508.01875](https://img.shields.io/badge/arXiv--2508.01875-b31b1b.svg)](https://arxiv.org/abs/2508.01875) [![Website-Link][im-web]](https://aclanthology.org/2026.findings-emnlp.65/) 📄
  - _收到问题后，智能体预测所需线索出现的时间与位置，可等后续画面提供足够证据再回答。_
- **[2025-06] [EMNLP'25]** **ProAssist** - Proactive Assistant Dialogue Generation from Streaming Egocentric Videos. [![arXiv-2506.05904](https://img.shields.io/badge/arXiv--2506.05904-b31b1b.svg)](https://arxiv.org/abs/2506.05904) [![Website-Link][im-web]](https://pro-assist.github.io/) [![Code-GitHub][im-code]](https://github.com/pro-assist/ProAssist) [![HF-Model][im-hf]](https://huggingface.co/594zyc/ProAssist-Model-L4096-I5) 🧩
  - _跟踪第一人称视频中的任务进展，决定何时给出提示或保持沉默。公开的适配器依赖需申请访问的 Llama 3.1 8B Instruct 基座。_
- **[2025-05] [NeurIPS'25]** **StreamBridge** - StreamBridge: Turning Your Offline Video Large Language Model into a Proactive Streaming Assistant. [![arXiv-2505.05467](https://img.shields.io/badge/arXiv--2505.05467-b31b1b.svg)](https://arxiv.org/abs/2505.05467) [![Code-GitHub][im-code]](https://github.com/apple-aiml-research/ml-streambridge) 🧩
  - _独立的触发模型决定何时让离线视频大模型根据压缩记忆回应。作者公开了代码和合成数据，因视频版权限制未发布权重。_
- **[2025-04] [ACM MM'25]** **TimeChat-Online** - TimeChat-Online: 80% Visual Tokens are Naturally Redundant in Streaming Videos. [![arXiv-2504.17343](https://img.shields.io/badge/arXiv--2504.17343-b31b1b.svg)](https://arxiv.org/abs/2504.17343) [![Website-Link][im-web]](https://timechat-online.github.io/) [![Code-GitHub][im-code]](https://github.com/yaolinli/TimeChat-Online) [![HF-Model][im-hf]](https://huggingface.co/wyccccc/TimeChatOnline-7B) 🔓
  - _丢弃相邻帧间冗余的视觉 token。丢弃率骤降提示场景变化，无需用户再次提问即可触发回应。_
- **[2025-04] [CVPR'25]** **LiveCC** - LiveCC: Learning Video LLM with Streaming Speech Transcription at Scale. [![arXiv-2504.16030](https://img.shields.io/badge/arXiv--2504.16030-b31b1b.svg)](https://arxiv.org/abs/2504.16030) [![Website-Link][im-web]](https://showlab.github.io/livecc/) [![Code-GitHub][im-code]](https://github.com/showlab/livecc) [![HF-Model][im-hf]](https://huggingface.co/chenjoya/LiveCC-7B-Instruct) 🔓
  - _将视频帧和带时间戳的语音转写交错排列，训练实时解说模型。没有解说词的时段用省略号标记。_
- **[2025-03] [ICCV'25]** **ViSpeak** - ViSpeak: Visual Instruction Feedback in Streaming Videos. [![arXiv-2503.12769](https://img.shields.io/badge/arXiv--2503.12769-b31b1b.svg)](https://arxiv.org/abs/2503.12769) [![Code-GitHub][im-code]](https://github.com/HumanMLLM/ViSpeak) [![HF-Model][im-hf]](https://huggingface.co/fushh7/ViSpeak-s3) 🔓
  - _第三阶段权重学会根据视觉指令回应，例如看到用户对镜头挥手时主动问候。_
- **[2025-03] [ICCV'25]** **StreamMind** - StreamMind: Unlocking Full Frame Rate Streaming Video Dialogue through Event-Gated Cognition. [![arXiv-2503.06220](https://img.shields.io/badge/arXiv--2503.06220-b31b1b.svg)](https://arxiv.org/abs/2503.06220) [![Code-GitHub][im-code]](https://github.com/xinding-bot/StreamMind) 🧩
  - _事件门控决定新画面是否需要回应。训练、评测和服务代码已公开，尚未核实训练好的权重。_
- **[2025-03] [CVPR'25]** **LION-FS** - LION-FS: Fast & Slow Video-Language Thinker as Online Video Assistant. [![arXiv-2503.03663](https://img.shields.io/badge/arXiv--2503.03663-b31b1b.svg)](https://arxiv.org/abs/2503.03663) [![Code-GitHub][im-code]](https://github.com/iLearn-Lab/CVPR25-LION-FS) 🧩
  - _快通路逐帧判断是否需要回应，慢通路进一步分析关键帧细节，生成回复。_
- **[2025-03]** **AssistPDA** - AssistPDA: An Online Video Surveillance Assistant for Video Anomaly Prediction, Detection, and Analysis. [![arXiv-2503.21904](https://img.shields.io/badge/arXiv--2503.21904-b31b1b.svg)](https://arxiv.org/abs/2503.21904) 📄
  - _根据流式 EOS 概率阈值触发异常事件预警或告警，用户追问时再分析事件。_
- **[2025-02] [NAACL Findings'25]** **EgoSpeak** - EgoSpeak: Learning When to Speak for Egocentric Conversational Agents in the Wild. [![arXiv-2502.14892](https://img.shields.io/badge/arXiv--2502.14892-b31b1b.svg)](https://arxiv.org/abs/2502.14892) [![Website-Link][im-web]](https://jun297.github.io/EgoSpeak/) [![Code-GitHub][im-code]](https://github.com/jun297/EgoSpeak) [![HF-Model][im-hf]](https://huggingface.co/kjunh/EgoSpeak) 🔓
  - _根据第一人称音视频预测相机佩戴者何时开始说话。公开模型只预测发言时机，不生成发言内容。_
- **[2025-01] [CVPR'25]** **Dispider** - Dispider: Enabling Video LLMs with Active Real-Time Interaction via Disentangled Perception, Decision, and Reaction. [![arXiv-2501.03218](https://img.shields.io/badge/arXiv--2501.03218-b31b1b.svg)](https://arxiv.org/abs/2501.03218) [![Code-GitHub][im-code]](https://github.com/Mark12Ding/Dispider) [![HF-Model][im-hf]](https://huggingface.co/Mar2Ding/Dispider) 🔓
  - _1.5B 模型维护时序记忆并决定何时调用 7B 模型生成回复。公开权重包含两者。_
- **[2024-11] [EMNLP Findings'25]** **MMDuet** - VideoLLM Knows When to Speak: Enhancing Time-Sensitive Video Comprehension with Video-Text Duet Interaction Format. [![arXiv-2411.17991](https://img.shields.io/badge/arXiv--2411.17991-b31b1b.svg)](https://arxiv.org/abs/2411.17991) [![Website-Link][im-web]](https://aclanthology.org/2025.findings-emnlp.336/) [![Code-GitHub][im-code]](https://github.com/yellow-binary-tree/MMDuet) [![HF-Model][im-hf]](https://huggingface.co/wangyueqian/MMDuet) 🔓
  - _两个预测头分别评估每帧带来的新信息及其与问题的相关性，决定何时回应。公开的适配器需搭配 LLaVA-OneVision-Qwen2-7B-OV。_
- [⭐️] **[2024-06] [CVPR'24]** **VideoLLM-online** - VideoLLM-online: Online Video Large Language Model for Streaming Video. [![arXiv-2406.11816](https://img.shields.io/badge/arXiv--2406.11816-b31b1b.svg)](https://arxiv.org/abs/2406.11816) [![Website-Link][im-web]](https://showlab.github.io/videollm-online/) [![Code-GitHub][im-code]](https://github.com/showlab/videollm-online) [![HF-Model][im-hf]](https://huggingface.co/chenjoya/videollm-online-8b-v1plus) 🧩
  - _每帧后预测流式 EOS，决定继续等待还是回应。v1+ 适配器在 Hugging Face 上申请后自动获批，Llama 3 8B Instruct 基座需另行审批。_

<a id="streaming-video-qa"></a>
### 6.3 提问触发的流式视频问答

- **[2025-10] [ICML'26]** **video-SALMONN S** - video-SALMONN S: Memory-Enhanced Streaming Audio-Visual LLM. [![arXiv-2510.11129](https://img.shields.io/badge/arXiv--2510.11129-b31b1b.svg)](https://arxiv.org/abs/2510.11129) [![Code-GitHub][im-code]](https://github.com/bytedance/SALMONN/tree/video-salmonn-S) [![HF-Model][im-hf]](https://huggingface.co/tsinghua-ee/video_SALMONN_S) 🔓
  - _通过测试时训练将视频流写入长期记忆，按问题筛选相关缓存。基座与含记忆层的 LoRA 适配器均已公开。_
- **[2025-03] [ICLR'25]** **ReKV** - Streaming Video Question-Answering with In-context Video KV-Cache Retrieval. [![arXiv-2503.00540](https://img.shields.io/badge/arXiv--2503.00540-b31b1b.svg)](https://arxiv.org/abs/2503.00540) [![Code-GitHub][im-code]](https://github.com/Becomebright/ReKV) 🧩
  - _无需训练即可接入现有视频大模型。接收视频帧时将 KV 缓存移出显存，用户提问后再检索相关内容。_
- **[2025-01]** **VideoChat-Online** - Online Video Understanding: OVBench and VideoChat-Online. [![arXiv-2501.00584](https://img.shields.io/badge/arXiv--2501.00584-b31b1b.svg)](https://arxiv.org/abs/2501.00584) [![Code-GitHub][im-code]](https://github.com/MCG-NJU/VideoChat-Online) [![HF-Model][im-hf]](https://huggingface.co/MCG-NJU/VideoChatOnline-4B) 🔓
  - _金字塔记忆库以多种时间尺度保留视觉细节，供视频播放中提问时使用。模型没有内置的主动回应触发机制。_
- **[2024-12]** **StreamChat** - StreamChat: Chatting with Streaming Video. [![arXiv-2412.08646](https://img.shields.io/badge/arXiv--2412.08646-b31b1b.svg)](https://arxiv.org/abs/2412.08646) [![Website-Link][im-web]](https://jihaonew.github.io/projects/streamchat.html) 📄
  - _用户提问后，每个解码步骤都关注最新视频帧，让回答反映生成过程中发生的变化。_
- **[2024-06]** **Flash-VStream** - Flash-VStream: Memory-Based Real-Time Understanding for Long Video Streams. [![arXiv-2406.08085](https://img.shields.io/badge/arXiv--2406.08085-b31b1b.svg)](https://arxiv.org/abs/2406.08085) [![Website-Link][im-web]](https://invinciblewyq.github.io/vstream-page/) [![Code-GitHub][im-code]](https://github.com/IVGSZ/Flash-VStream/tree/main/Flash-VStream-LLaVA) [![HF-Model][im-hf]](https://huggingface.co/IVGSZ/Flash-VStream-7b) 🔓
  - _一个进程持续将视频帧写入 STAR 记忆，另一个进程在用户提问时读取记忆作答。所链接的是 2024 年的 LLaVA 版本权重。_

<a id="embodied"></a>
## 🤖 7. 具身交互

分别考察语音与动作协同、分层控制和执行中修改动作的能力。快慢两种控制频率不代表支持中途改口；能执行口头指令也不代表能开口对话。

<a id="embodied-duplex"></a>
### 7.1 全双工具身模型

- **[2026-12]** **Movens-Live** - Movens-Live: Humanoid Full-Duplex Interaction with Concurrent Speech and Whole-Body Motion. [![arXiv-2612.33213](https://img.shields.io/badge/arXiv--2612.33213-b31b1b.svg)](https://arxiv.org/abs/2612.33213) [![Code-GitHub][im-code]](https://github.com/yediong/Movens-Live) [![HF-Model][im-hf]](https://huggingface.co/Tinghong-Ye66/Movens-Live) 🔓
  - _语音与动作共享视听感知，分别维护记忆。行为状态回写减少过早接管，跨事件过渡学习让新语音指令打断当前动作时的切换更平滑。权重需搭配 Qwen2.5-Omni-3B。_
- **[2026-11]** **EMIP** - EMIP: Embodied Multi-Party Interaction Platform. [![arXiv-2611.29333](https://img.shields.io/badge/arXiv--2611.29333-b31b1b.svg)](https://arxiv.org/abs/2611.29333) [![Code-GitHub][im-code]](https://github.com/AI-Humans-Lab/EMIP-Embodied-Multi-Party-Interaction-Platform) 🧩
  - _支持多人和多个智能体边说边行动的共享虚拟环境。MCP 接口提供观测、动作与音频输入输出，发布的是实验平台而非机器人权重。_
- **[2026-11]** **EIP** - Embodied Interaction Policy: A Unified Model for Full-Duplex Human-Robot Interaction. [![arXiv-2611.27327](https://img.shields.io/badge/arXiv--2611.27327-b31b1b.svg)](https://arxiv.org/abs/2611.27327) [![Website-Link][im-web]](https://youqiang-gui.github.io/EIP/) [![Code-GitHub][im-code]](https://github.com/Youqiang-Gui/EIP) 🧩
  - _通过联合注意力耦合语音与动作专家，在听、说及打断时协调手势。已发布训练和离线推理代码，需另备权重。_
- **[2026-10]** **ELLSA 2** - Full-Duplex Interaction with Speech, Expressions and Gestures. [![arXiv-2610.21452](https://img.shields.io/badge/arXiv--2610.21452-b31b1b.svg)](https://arxiv.org/abs/2610.21452) [![Code-GitHub][im-code]](https://github.com/bytedance/SALMONN/tree/ELLSA2) [![HF-Model][im-hf]](https://huggingface.co/tsinghua-ee/ELLSA2) 🔓
  - _端到端全双工语音并流式生成手势与表情；公开独立生成器权重与 ELLSA2 分支代码。_
- **[2026-09]** **MIRA** - MIRA: Real-Time Full-Duplex Human-Robot Interaction for Embodied Companions. [![arXiv-2609.24547](https://img.shields.io/badge/arXiv--2609.24547-b31b1b.svg)](https://arxiv.org/abs/2609.24547) [![Website-Link][im-web]](https://gagajian.github.io/MIRA/) 📄
  - _用户插话时，快速门控可停止播报和手势，较慢的对话策略再判断应当回答还是继续刚才的回复。_
- **[2025-10]** **VITA-E** - VITA-E: Natural Embodied Interaction with Concurrent Seeing, Hearing, Speaking, and Acting. [![arXiv-2510.21817](https://img.shields.io/badge/arXiv--2510.21817-b31b1b.svg)](https://arxiv.org/abs/2510.21817) [![Code-GitHub][im-code]](https://github.com/Tencent/VITA/tree/VITA-E) [![HF-Model][im-hf]](https://huggingface.co/VITA-MLLM/VITA-E) 🔓
  - _执行模型操作机器人时，监听模型持续接收新指令。实机测试涵盖用语音切换任务和紧急停止。_
- **[2025-10] [ICLR'26]** **ELLSA** - End-to-end Listen, Look, Speak and Act. [![arXiv-2510.16756](https://img.shields.io/badge/arXiv--2510.16756-b31b1b.svg)](https://arxiv.org/abs/2510.16756) [![Code-GitHub][im-code]](https://github.com/bytedance/SALMONN/tree/ELLSA) [![HF-Model][im-hf]](https://huggingface.co/tsinghua-ee/ELLSA) 🧩
  - _执行动作时可同时回答问题，听到停止指令则取消动作。ELLSA 权重已公开，官方推理流程还需申请访问 Llama 3.1 8B Instruct。_
- **[2025-06]** **RoboEgo** - RoboEgo System Card: An Omnimodal Model with Native Full Duplexity. [![arXiv-2506.01934](https://img.shields.io/badge/arXiv--2506.01934-b31b1b.svg)](https://arxiv.org/abs/2506.01934) 📄
  - _独立解码器从共享状态生成语音、文本和机器人动作。已公开的 FLM-Audio 是音频语言版本，并非完整的机器人模型。_

<a id="embodied-dual-vla"></a>
### 7.2 分层与快慢机器人控制

- **[2025-10]** **Gemini Robotics** - Gemini Robotics 1.5: Pushing the Frontier of Generalist Robots with Advanced Embodied Reasoning, Thinking, and Motion Transfer. [![arXiv-2510.03342](https://img.shields.io/badge/arXiv--2510.03342-b31b1b.svg)](https://arxiv.org/abs/2510.03342) 🔒
  - _编排器负责规划/工具，思考动作模型执行技能。_
- **[2025-06] [NeurIPS'25]** **Fast-in-Slow** - Fast-in-Slow: A Dual-System Foundation Model Unifying Fast Manipulation within Slow Reasoning. [![arXiv-2506.01953](https://img.shields.io/badge/arXiv--2506.01953-b31b1b.svg)](https://arxiv.org/abs/2506.01953) [![Website-Link][im-web]](https://fast-in-slow.github.io) [![Code-GitHub][im-code]](https://github.com/CHEN-H01/Fast-in-Slow) [![HF-Model][im-hf]](https://huggingface.co/chenhao01/fisvla) 🔓
  - _FiS-VLA 复用慢速视觉语言模型的最后几个 Transformer 层，快速生成动作。预训练策略权重已公开。_
- **[2025-05]** **RoboOS** - RoboOS: A Hierarchical Embodied Framework for Cross-Embodiment and Multi-Agent Collaboration. [![arXiv-2505.03673](https://img.shields.io/badge/arXiv--2505.03673-b31b1b.svg)](https://arxiv.org/abs/2505.03673) [![Code-GitHub][im-code]](https://github.com/FlagOpen/RoboOS) 🧩
  - _显式大小脑层级，支持跨本体协作。_
- **[2025-03]** **GR00T N1** - GR00T N1: An Open Foundation Model for Generalist Humanoid Robots. [![arXiv-2503.14734](https://img.shields.io/badge/arXiv--2503.14734-b31b1b.svg)](https://arxiv.org/abs/2503.14734) [![Code-GitHub][im-code]](https://github.com/NVIDIA/Isaac-GR00T/releases/tag/n1-release) [![HF-Model][im-hf]](https://huggingface.co/nvidia/GR00T-N1-2B) [![Blog-Link][im-blog]](https://developer.nvidia.com/blog/accelerate-generalist-humanoid-robot-development-with-nvidia-isaac-gr00t-n1/) 🔓
  - _初代 N1 用 10 Hz 的视觉语言模块为扩散 Transformer 提供条件，后者以 120 Hz 生成控制动作。_
- [⭐️] **[2025-02] [ICML'25]** **Hi Robot** - Hi Robot: Open-Ended Instruction Following with Hierarchical Vision-Language-Action Models. [![arXiv-2502.19417](https://img.shields.io/badge/arXiv--2502.19417-b31b1b.svg)](https://arxiv.org/abs/2502.19417) [![Website-Link][im-web]](https://www.pi.website/research/hirobot) 📄
  - _高层视觉语言模型结合当前画面理解“那不是垃圾”等纠正语，并修改发给 π0 控制器的下一步指令。_
- **[2025-02]** **Helix** - Helix: A Vision-Language-Action Model for Generalist Humanoid Control. [![Blog-Link][im-blog]](https://www.figure.ai/news/helix) 🔒
  - _7B System-2 潜变量更新 + 200Hz System-1 人形控制。_
- **[2024-10]** **RoboDual** - Towards Synergistic, Generalized, and Efficient Dual-System for Robotic Manipulation. [![arXiv-2410.08001](https://img.shields.io/badge/arXiv--2410.08001-b31b1b.svg)](https://arxiv.org/abs/2410.08001) [![Website-Link][im-web]](https://huggingface.co/qwbu/RoboDual-Specialist) [![Code-GitHub][im-code]](https://github.com/OpenDriveLab/RoboDual) [![HF-Model][im-hf]](https://huggingface.co/qwbu/RoboDual-OpenVLA-Generalist) 🔓
  - _慢速 OpenVLA 通用策略为快速扩散专用策略提供任务特征和离散动作。两套 CALVIN 权重分别发布。_
- **[2024-03] [RSS'24]** **YAY Robot** - Yell At Your Robot: Improving On-the-Fly from Language Corrections. [![arXiv-2403.12910](https://img.shields.io/badge/arXiv--2403.12910-b31b1b.svg)](https://arxiv.org/abs/2403.12910) [![Website-Link][im-web]](https://yay-robot.github.io/) [![Code-GitHub][im-code]](https://github.com/yay-robot/yay_robot) 🧩
  - _口头纠正暂时接管高层策略，直接指导底层控制器。收集到的纠正指令还用于后续微调高层策略。_

<a id="embodied-interjections"></a>
### 7.3 执行中打断与语言纠正

- **[2026-12]** **SHINE / Talk2Switch** - Speak, Plan, Switch: A Benchmark and Interactive Agent Harness for Acting on Evolving User Intent. [![arXiv-2612.37610](https://img.shields.io/badge/arXiv--2612.37610-b31b1b.svg)](https://arxiv.org/abs/2612.37610) [![Website-Link][im-web]](https://geyi-fan.github.io/Talk2Switch/) 📄
  - _用户口头改动要求后，带版本的任务管理器拒绝过期计划。Talk2Switch 测试机器人能否从先前动作留下的物理状态切换目标，无需重置环境。_
- **[2026-12]** **Movens-Live** - Movens-Live: Humanoid Full-Duplex Interaction with Concurrent Speech and Whole-Body Motion. [![arXiv-2612.33213](https://img.shields.io/badge/arXiv--2612.33213-b31b1b.svg)](https://arxiv.org/abs/2612.33213) [![Code-GitHub][im-code]](https://github.com/yediong/Movens-Live) [![HF-Model][im-hf]](https://huggingface.co/Tinghong-Ye66/Movens-Live) 🔓
  - _语音与动作共享视听感知，分别维护记忆。行为状态回写减少过早接管，跨事件过渡学习让新语音指令打断当前动作时的切换更平滑。权重需搭配 Qwen2.5-Omni-3B。_
- **[2026-03] [IJRR'26]** **HEAR** - Towards the Vision-Sound-Language-Action Paradigm: The HEAR Framework for Sound-Centric Manipulation. [![arXiv-2603.16086](https://img.shields.io/badge/arXiv--2603.16086-b31b1b.svg)](https://arxiv.org/abs/2603.16086) [![Website-Link][im-web]](https://hear.irmv.top/) [![Code-GitHub][im-code]](https://github.com/IRMVLab/HEAR) [![HF-Model][im-hf]](https://huggingface.co/biubiu2/HEAR-Qwen3-Omni-30B-A3B-Instruct-Pruned) [![Data-Link][im-data]](https://huggingface.co/datasets/biubiu2/OpenX-Sound) 🧩
  - _流式听觉记忆保留两次控制更新之间的声音线索。HEAR-Bench 测试运动中口头要求复位和通过语调纠正选择。所附权重是基座，并非训练好的控制策略。_
- **[2025-10]** **VITA-E** - VITA-E: Natural Embodied Interaction with Concurrent Seeing, Hearing, Speaking, and Acting. [![arXiv-2510.21817](https://img.shields.io/badge/arXiv--2510.21817-b31b1b.svg)](https://arxiv.org/abs/2510.21817) [![Code-GitHub][im-code]](https://github.com/Tencent/VITA/tree/VITA-E) [![HF-Model][im-hf]](https://huggingface.co/VITA-MLLM/VITA-E) 🔓
  - _执行模型操作机器人时，监听模型持续接收新指令。实机测试涵盖用语音切换任务和紧急停止。_
- **[2025-10] [ICLR'26]** **ELLSA** - End-to-end Listen, Look, Speak and Act. [![arXiv-2510.16756](https://img.shields.io/badge/arXiv--2510.16756-b31b1b.svg)](https://arxiv.org/abs/2510.16756) [![Code-GitHub][im-code]](https://github.com/bytedance/SALMONN/tree/ELLSA) [![HF-Model][im-hf]](https://huggingface.co/tsinghua-ee/ELLSA) 🧩
  - _执行动作时可同时回答问题，听到停止指令则取消动作。ELLSA 权重已公开，官方推理流程还需申请访问 Llama 3.1 8B Instruct。_
- **[2025-06]** **SwitchVLA** - SwitchVLA: Execution-Aware Task Switching for Vision-Language-Action Models. [![arXiv-2506.03574](https://img.shields.io/badge/arXiv--2506.03574-b31b1b.svg)](https://arxiv.org/abs/2506.03574) [![Website-Link][im-web]](https://switchvla.github.io/) 📄
  - _操作中收到新指令时，策略根据当前接触阶段切换任务，无需独立规划器。_
- **[2025-05] [ICLR'26]** **OneTwoVLA** - OneTwoVLA: A Unified Vision-Language-Action Model with Adaptive Reasoning. [![arXiv-2505.11917](https://img.shields.io/badge/arXiv--2505.11917-b31b1b.svg)](https://arxiv.org/abs/2505.11917) [![Website-Link][im-web]](https://one-two-vla.github.io/) [![Code-GitHub][im-code]](https://github.com/Fanqi-Lin/OneTwoVLA) [![Data-Link][im-data]](https://huggingface.co/datasets/Richard-Nai/onetwovla-dataset) 🧩
  - _同一策略接收执行中的文本纠正，在推理和行动之间切换。推理期间机器人需要暂停两到三秒，并非两个控制环并发运行。_
- [⭐️] **[2025-02] [ICML'25]** **Hi Robot** - Hi Robot: Open-Ended Instruction Following with Hierarchical Vision-Language-Action Models. [![arXiv-2502.19417](https://img.shields.io/badge/arXiv--2502.19417-b31b1b.svg)](https://arxiv.org/abs/2502.19417) [![Website-Link][im-web]](https://www.pi.website/research/hirobot) 📄
  - _高层视觉语言模型结合当前画面理解“那不是垃圾”等纠正语，并修改发给 π0 控制器的下一步指令。_
- **[2024-03] [RSS'24]** **YAY Robot** - Yell At Your Robot: Improving On-the-Fly from Language Corrections. [![arXiv-2403.12910](https://img.shields.io/badge/arXiv--2403.12910-b31b1b.svg)](https://arxiv.org/abs/2403.12910) [![Website-Link][im-web]](https://yay-robot.github.io/) [![Code-GitHub][im-code]](https://github.com/yay-robot/yay_robot) 🧩
  - _口头纠正暂时接管高层策略，直接指导底层控制器。收集到的纠正指令还用于后续微调高层策略。_

<a id="embodied-instruction"></a>
### 7.4 语音指令驱动的动作

- **[2025-10]** **RoboOmni** - RoboOmni: Proactive Robot Manipulation in Omni-modal Context. [![arXiv-2510.23763](https://img.shields.io/badge/arXiv--2510.23763-b31b1b.svg)](https://arxiv.org/abs/2510.23763) [![Website-Link][im-web]](https://openmoss.github.io/RoboOmni/) [![Code-GitHub][im-code]](https://github.com/OpenMOSS/RoboOmni) [![HF-Model][im-hf]](https://huggingface.co/OpenMOSS-Team/RoboOmni) 🔓
  - _结合对话、环境声和视觉线索推断操作意图，可在行动前追问确认。这与执行中改换任务不同。_
- **[2025-02]** **VLAS** - VLAS: Vision-Language-Action Model With Speech Instructions For Customized Robot Manipulation. [![arXiv-2502.13508](https://img.shields.io/badge/arXiv--2502.13508-b31b1b.svg)](https://arxiv.org/abs/2502.13508) [![Code-GitHub][im-code]](https://github.com/whichwhichgone/VLAS) 🧩
  - _结合语音指令与说话人身份执行个性化操作。实验评估的是指令跟随，而非执行过程中的纠正。_

<a id="cross-cutting"></a>
## 🔬 8. 横切技术主题

跨模型家族的方法：轮次控制、双工行为的 RL 对齐、表达控制、同声传译、多方交互与低延迟解码。

<a id="turn-taking-methods"></a>
### 8.1 轮次、Backchannel 与打断

- [⭐️] **[2026-12]** **Sophon-Realtime v2** - Speak Early, Commit Late: An Anchor-Producer Architecture for Thinking While Speaking in a Full-Duplex Voice Model. [![arXiv-2612.12517](https://img.shields.io/badge/arXiv--2612.12517-b31b1b.svg)](https://arxiv.org/abs/2612.12517) [![Code-GitHub][im-code]](https://github.com/adventists-ai/sophon-realtime) [![HF-Model][im-hf]](https://huggingface.co/adventists-ai/Sophon-Realtime-v2-29B) 🔓
  - _同一模型兼任「制片人」与「主播」。主播按播放进度逐句说话，等内部推理有了依据再报数字或下结论。_
- **[2026-12]** **RWKV-Duplex** - RWKV-7 Duplex Chinese Voice Assistant with Five-State Turn Control. [![Code-GitHub][im-code]](https://github.com/w1c2j3/RWKV-Duplex) [![HF-Model][im-hf]](https://huggingface.co/RWKV-Agent-Lab/RWKV-Duplex-OpenSource) 🔓
  - _控制与内容两条路径直接读取 SenseVoice 连续特征，无需 ASR 转写。五状态控制器协调 1.5B RWKV 和流式 Qwen3-TTS。_
- **[2026-12]** **Fish Audio ATD** - Fish Audio Automatic Turn Detection Technical Report. [![arXiv-2612.21921](https://img.shields.io/badge/arXiv--2612.21921-b31b1b.svg)](https://arxiv.org/abs/2612.21921) [![Code-GitHub][im-code]](https://github.com/fishaudio/fish-realtime) [![HF-Model][im-hf]](https://huggingface.co/fishaudio/realtime1-mini-atd) 🔓
  - _每次读取 320 ms 用户音频和播放标记。早期句末信号可触发预生成，用户续说则丢弃草稿；另区分附和与打断。_
- **[2026-12]** **Duplex-Qwen3-4B** - Duplex-Qwen3-4B: A Full-Duplex Language Model That Listens While It Speaks. [![arXiv-2612.28729](https://img.shields.io/badge/arXiv--2612.28729-b31b1b.svg)](https://arxiv.org/abs/2612.28729) [![HF-Model][im-hf]](https://huggingface.co/aradhye/duplex-qwen3-4b) [![Data-Link][im-data]](https://huggingface.co/datasets/aradhye/duplex-conversations) 🔓
  - _两路定时文本流，每 80 ms 输出一个 token 或静默。发布的是 Qwen3 适配器和时机预测头，不含语音编码器或合成器；评测使用合成对话和自对话。_
- **[2026-12]** **Bandera** - Bandera: A Cascaded Multimodal Full-Duplex System with Audio-Visual Turn-Taking. [![arXiv-2612.37717](https://img.shields.io/badge/arXiv--2612.37717-b31b1b.svg)](https://arxiv.org/abs/2612.37717) 📄
  - _VLM 指定要监看的事件，独立视听轮次模型持续决定开口、等待或打断，语音识别和合成由外部模块完成。_
- **[2026-12]** **BRIDGE** - Known in Latent, Lost in Decoding: The Representation--Execution Gap in Full-Duplex Speech. [![arXiv-2612.07578](https://img.shields.io/badge/arXiv--2612.07578-b31b1b.svg)](https://arxiv.org/abs/2612.07578) 📄
  - _两个门控读取冻结模型隐状态的变化：说话时判断是否让话，聆听时区分旁人干扰与应当接话的信号。_
- **[2026-11]** **SAVA** - Semantic Acoustic Voice Activity: Streaming Speech and End-of-Turn Detection. [![Code-GitHub][im-code]](https://github.com/inworld-ai/sava) [![HF-Model][im-hf]](https://huggingface.co/inworld/sava) [![Blog-Link][im-blog]](https://inworld.ai/blog/introducing-sava) 🔓
  - _同一流式网络分别估计是否有语音、当前话轮是否结束两个概率，短暂停顿不必触发回复。_
- **[2026-11]** **Omni-JEV** - Omni-JEV: Text and Dual-Stream Speech Decisions. [![arXiv-2611.13777](https://img.shields.io/badge/arXiv--2611.13777-b31b1b.svg)](https://arxiv.org/abs/2611.13777) 📄
  - _在片段边界结合用户与助手双路语音及回复状态，判断听、开始、继续、停止或恢复。评测对象是决策策略，不是语音生成器。_
- **[2026-10]** **XTurnix** - XTurnix: Large-Scale Self-Supervised Turn Control through Two-State Binary Decisions. [![arXiv-2610.04400](https://img.shields.io/badge/arXiv--2610.04400-b31b1b.svg)](https://arxiv.org/abs/2610.04400) [![Code-GitHub][im-code]](https://github.com/xcc-zach/xturnix) [![HF-Model][im-hf]](https://huggingface.co/xcczach/xturnix-pt) 🔓
  - _紧凑文本轮次控制器，状态条件 keep/start/stop 动作，在 550 万自监督样例上预训练。_
- **[2026-10]** **Window Likelihood** - Integrate the Reward, Don't Sample It: Window Likelihood for Interruptions and Backchannels in Full-Duplex Speech Models. [![arXiv-2610.35581](https://img.shields.io/badge/arXiv--2610.35581-b31b1b.svg)](https://arxiv.org/abs/2610.35581) 📄
  - _直接计算短时间窗内停止说话的概率，而非采样停止决策；分别评估漏掉真实打断和听到附和时误停。_
- **[2026-10]** **VoxTurn** - VoxTurn: Answering Several Turn-Taking Questions in One Pass with One Model. [![arXiv-2610.21150](https://img.shields.io/badge/arXiv--2610.21150-b31b1b.svg)](https://arxiv.org/abs/2610.21150) [![Website-Link][im-web]](https://swagshaw.github.io/voxturn/) [![HF-Model][im-hf]](https://huggingface.co/AustinXiao/voxturn) [![Docs-Link][im-docs]](https://huggingface.co/AustinXiao/voxturn/blob/main/voxturn.py) 🧩
  - _一次前向计算判断话轮是否结束及打断意图。公开内容包括推理代码、LoRA 权重、投影层和打分头，需另行下载开放的 Qwen3-ASR 主干。_
- **[2026-10]** **Tyger** - Tyger: Open-Weight Streaming ASR with Full-Duplex Turn Control. [![Website-Link][im-web]](https://www.nineninesix.ai/) [![Code-GitHub][im-code]](https://github.com/nineninesix-ai/tyger-s2s) [![HF-Model][im-hf]](https://huggingface.co/nineninesix/tyger) 🔓
  - _Nemotron 流式 ASR 加 14M 因果 GRU，每 80 ms 判定句末/打断/附和；tyger-s2s 为配套本地语音智能体栈。_
- **[2026-10]** **Initiative Vector** - Reference-Guided Turn-Taking Style Transfer for Full-Duplex Spoken Language Models. [![arXiv-2610.20763](https://img.shields.io/badge/arXiv--2610.20763-b31b1b.svg)](https://arxiv.org/abs/2610.20763) [![Website-Link][im-web]](https://elpsykongloo.github.io/initiative-vector/) 📄
  - _识别晚期层主动性向量，无需重训即可调节发言占比与轮次风格。_
- **[2026-09]** **BC-Head** - Controlling Backchannels in Streamable Full-duplex Models. [![arXiv-2609.29418](https://img.shields.io/badge/arXiv--2609.29418-b31b1b.svg)](https://arxiv.org/abs/2609.29418) 📄
  - _流式双工模型中可控 backchannel 的专用头。_
- **[2026-08]** **X2-Turn** - X2-Turn: Frame-Synchronous Dual-Head Modeling for Joint Streaming ASR and Turn State Prediction. [![arXiv-2608.10878](https://img.shields.io/badge/arXiv--2608.10878-b31b1b.svg)](https://arxiv.org/abs/2608.10878) [![Code-GitHub][im-code]](https://github.com/X-Square-Robot/X2-Turn) [![HF-Model][im-hf]](https://huggingface.co/x-square-robot/X2-Turn-4B-0812) 🔓
  - _流式转写中英文语音，每 80 毫秒判断静默、仍在发言、话轮结束或附和。_
- **[2026-06] [Interspeech'26]** **Endpoint Anticipation** - Endpoint Anticipation for Low-Latency Spoken Dialogue. [![arXiv-2606.13450](https://img.shields.io/badge/arXiv--2606.13450-b31b1b.svg)](https://arxiv.org/abs/2606.13450) [![Code-GitHub][im-code]](https://github.com/bloodraven66/EndpointAnticipation) [![HF-Model][im-hf]](https://huggingface.co/viks66/endpoint-anticipation) 🔓
  - _提前预测可能的轮末，让后台尽早生成草稿，等确认终点后再播放。_
- **[2026-06]** **Audio-Interaction** - Audio Interaction Model. [![arXiv-2606.05121](https://img.shields.io/badge/arXiv--2606.05121-b31b1b.svg)](https://arxiv.org/abs/2606.05121) [![Website-Link][im-web]](https://xzf-thu.github.io/Audio-Interaction/) [![Code-GitHub][im-code]](https://github.com/xzf-thu/Audio-Interaction) [![HF-Model][im-hf]](https://huggingface.co/zhifeixie/AudioInteraction) [![Data-Link][im-data]](https://huggingface.co/datasets/zhifeixie/StreamAudio-2M) 🔓
  - _EIP 所用的流式交互主干根据连续音频块选择静默或开始文本回复。单独使用时输出文本，不合成语音。_
- **[2026-04]** **TurnSense** - TurnSense and TurnSense 1.1: Three-Class Semantic Turn Detection for Chinese and English Speech Interaction. [![Code-GitHub][im-code]](https://github.com/Bairong-Xdynamics/TurnSense) [![HF-Model][im-hf]](https://huggingface.co/brgroup/TurnSense) 🔓
  - _将输入分为完整、未完或无效三类。1.1 版增强英文轮次判断，是否打断由应用决定。_
- **[2026-03]** **SoulX-Duplug** - SoulX-Duplug: Plug-and-Play Streaming State Prediction Module for Realtime Full-Duplex Speech Conversation. [![arXiv-2603.14877](https://img.shields.io/badge/arXiv--2603.14877-b31b1b.svg)](https://arxiv.org/abs/2603.14877) [![Code-GitHub][im-code]](https://github.com/Soul-AILab/SoulX-Duplug) [![HF-Model][im-hf]](https://huggingface.co/Soul-AILab/SoulX-Duplug-0.6B) 🔓
  - _逐块转写输入语音，提示系统何时可以接话。插件本身不生成语音回复。_
- **[2026-03]** **DualTurn** - DualTurn: Learning Turn-Taking from Dual-Channel Generative Speech Pretraining. [![arXiv-2603.08216](https://img.shields.io/badge/arXiv--2603.08216-b31b1b.svg)](https://arxiv.org/abs/2603.08216) [![HF-Model][im-hf]](https://huggingface.co/anyreach-ai/dualturn-qwen2.5-mimi-0.5B) 🧩
  - _根据双路音频预测话轮边界、停顿与附和。作者提供推理代码和中间权重，模型卡将最终权重列为待发布。_
- **[2025-10]** **Deepgram Flux** - Deepgram Flux STT with integrated turn detection. [![Blog-Link][im-blog]](https://deepgram.com/blog/introducing-flux-conversational-speech-recognition) [![Docs-Link][im-docs]](https://developers.deepgram.com/docs/flux/feature-overview) 🔒
  - _2025 年 10 月 1 日发布。由同一流式模型转写语音，并结合声学和语义上下文判断轮次结束。_
- **[2025-09]** **Smart Turn v3** - Pipecat Smart Turn v3: Semantic End-of-Turn Detection. [![Code-GitHub][im-code]](https://github.com/pipecat-ai/smart-turn) [![HF-Model][im-hf]](https://huggingface.co/pipecat-ai/smart-turn-v3) [![Blog-Link][im-blog]](https://www.daily.co/blog/announcing-smart-turn-v3-with-cpu-inference-in-just-12ms/) 🔓
  - _使用 Whisper Tiny 编码器根据最长 8 秒的音频判断话轮是否结束，另用 VAD 检测停顿。_
- **[2025-09]** **EasyTurn** - Easy Turn: Integrating Acoustic and Linguistic Modalities for Robust Turn-Taking in Full-Duplex Spoken Dialogue Systems. [![arXiv-2509.23938](https://img.shields.io/badge/arXiv--2509.23938-b31b1b.svg)](https://arxiv.org/abs/2509.23938) [![Code-GitHub][im-code]](https://github.com/ASLP-lab/Easy-Turn) [![HF-Model][im-hf]](https://huggingface.co/ASLP-lab/Easy-Turn) 🔓
  - _结合声学和语言线索，区分话轮完整、话轮未完、附和与请求等待四种状态。_
- **[2025-06]** **NAC Endpointer** - Streaming Endpointer for Spoken Dialogue using Neural Audio Codecs and Label-Delayed Training. [![arXiv-2506.07081](https://img.shields.io/badge/arXiv--2506.07081-b31b1b.svg)](https://arxiv.org/abs/2506.07081) 📄
  - _以神经音频编码特征和延迟标签训练流式端点检测器。_
- **[2025-04]** **TEN Turn Detection** - TEN Turn Detection Module. [![Code-GitHub][im-code]](https://github.com/TEN-framework/ten-turn-detection) [![HF-Model][im-hf]](https://huggingface.co/TEN-framework/TEN_Turn_Detection) 🔓
  - _将中英文文本分为已说完、未说完或明确要求等待三类。语音输入需先转写。_
- **[2025-03]** **SpeculativeETD** - Speculative End-Turn Detector for Efficient Speech Chatbot Assistant. [![arXiv-2503.23439](https://img.shields.io/badge/arXiv--2503.23439-b31b1b.svg)](https://arxiv.org/abs/2503.23439) 📄
  - _端侧/云端协同结束轮检测，服务双工流水线。_
- **[2024-12]** **LiveKit Turn Detector** - LiveKit Turn Detector: Semantic Turn-Taking Model. [![Code-GitHub][im-code]](https://github.com/livekit/agents/tree/main/livekit-plugins/livekit-plugins-turn-detector) [![HF-Model][im-hf]](https://huggingface.co/livekit/turn-detector) [![Blog-Link][im-blog]](https://livekit.com/blog/using-a-transformer-to-improve-end-of-turn-detection) [![Docs-Link][im-docs]](https://docs.livekit.io/agents/logic/turns/turn-detector/) 🔓
  - _公开权重根据转写文本判断话轮是否结束。LiveKit 已弃用该插件，改用另一款直接处理音频的检测器。_
- **[2024-10]** **Mini-Omni2** - Mini-Omni2: Towards Open-source GPT-4o with Vision, Speech and Duplex Capabilities. [![arXiv-2410.11190](https://img.shields.io/badge/arXiv--2410.11190-b31b1b.svg)](https://arxiv.org/abs/2410.11190) [![Code-GitHub][im-code]](https://github.com/gpt-omni/mini-omni2) [![HF-Model][im-hf]](https://huggingface.co/gpt-omni/mini-omni2) 🔓
  - _演示通过特定口头停止指令打断播报，不等同于在自然重叠语音中自主判断轮次。_
- **[2024-01] [IWSDS'24]** **VAP-Realtime** - Real-time and Continuous Turn-taking Prediction Using Voice Activity Projection. [![arXiv-2401.04868](https://img.shields.io/badge/arXiv--2401.04868-b31b1b.svg)](https://arxiv.org/abs/2401.04868) [![Website-Link][im-web]](https://github.com/inokoj/VAP-Realtime/tree/main/asset/vap) [![Code-GitHub][im-code]](https://github.com/inokoj/VAP-Realtime) [![HF-Model][im-hf]](https://huggingface.co/maai-kyoto/vap_en) [![Docs-Link][im-docs]](https://github.com/MaAI-Kyoto/MaAI) 🔓
  - _从双路音频连续预测接下来谁会发言。原仓库附带权重，所链接的英文权重来自后续项目 MaAI。_
- **[2023-05] [Interspeech'23]** **Semantic VAD** - Semantic VAD: Low-Latency Voice Activity Detection for Speech Interaction. [![arXiv-2305.12450](https://img.shields.io/badge/arXiv--2305.12450-b31b1b.svg)](https://arxiv.org/abs/2305.12450) 📄
  - _面向对话智能体的低延迟语义语音活动检测。_
- [⭐️] **[2022-05]** **VAP** - Voice Activity Projection: Self-supervised Learning of Turn-taking Events. [![arXiv-2205.09812](https://img.shields.io/badge/arXiv--2205.09812-b31b1b.svg)](https://arxiv.org/abs/2205.09812) [![Website-Link][im-web]](https://github.com/ErikEkstedt/VAP/tree/main/example/checkpoints) [![Code-GitHub][im-code]](https://github.com/ErikEkstedt/VAP) 🔓
  - _预测未来语音活动以判断话轮交接。作者的双通道实现附带训练好的权重，每位说话人对应一路音频。_
- **[2020-10]** **TurnGPT** - TurnGPT: a Transformer-based Language Model for Predicting Turn-taking in Spoken Dialog. [![arXiv-2010.10874](https://img.shields.io/badge/arXiv--2010.10874-b31b1b.svg)](https://arxiv.org/abs/2010.10874) [![Code-GitHub][im-code]](https://github.com/ErikEkstedt/TurnGPT) 🧩
  - _根据对话文本预测话轮切换。仓库提供微调代码，未给出训练好的 TurnGPT 权重链接。_

<a id="duplex-alignment"></a>
### 8.2 交互对齐与强化学习

- **[2026-11]** **Omni-JEV** - Omni-JEV: Text and Dual-Stream Speech Decisions. [![arXiv-2611.13777](https://img.shields.io/badge/arXiv--2611.13777-b31b1b.svg)](https://arxiv.org/abs/2611.13777) 📄
  - _在片段边界结合用户与助手双路语音及回复状态，判断听、开始、继续、停止或恢复。评测对象是决策策略，不是语音生成器。_
- **[2026-11]** **Duopra** - Duopra: From Full-Duplex Conversation to Full-Duplex Agency. [![arXiv-2611.25773](https://img.shields.io/badge/arXiv--2611.25773-b31b1b.svg)](https://arxiv.org/abs/2611.25773) [![Code-GitHub][im-code]](https://github.com/cyChen2003/duopra) [![HF-Model][im-hf]](https://huggingface.co/Chechen123/Duopra) 🧩
  - _同一策略按秒决定轮次状态、说出的词和不发声的动作。后台委派只是同一通道中的可选工具。训练代码公开，权重需接受访问条件。_
- **[2026-10]** **Window Likelihood** - Integrate the Reward, Don't Sample It: Window Likelihood for Interruptions and Backchannels in Full-Duplex Speech Models. [![arXiv-2610.35581](https://img.shields.io/badge/arXiv--2610.35581-b31b1b.svg)](https://arxiv.org/abs/2610.35581) 📄
  - _直接计算短时间窗内停止说话的概率，而非采样停止决策；分别评估漏掉真实打断和听到附和时误停。_
- **[2026-10]** **SteerablePlex** - SteerablePlex: Can We Steer Full-Duplex Models? [![arXiv-2610.12201](https://img.shields.io/badge/arXiv--2610.12201-b31b1b.svg)](https://arxiv.org/abs/2610.12201) 📄
  - _Actor-Director Harness 支持在线指令注入与 GDPO；提出 SimIF-Bench 评测模拟器指令遵循。_
- **[2026-10]** **HiPLEX** - HiPLEX: Hierarchical Policy Factorization for Full Duplex Speech Language Models. [![arXiv-2610.07727](https://img.shields.io/badge/arXiv--2610.07727-b31b1b.svg)](https://arxiv.org/abs/2610.07727) 📄
  - _将策略分解为控制策略（何时）与条件内容策略（说什么），并用事件因果时机优势更新。_
- **[2026-06]** **Multi-Faceted RL** - Multi-Faceted Interactivity Alignment in Full-Duplex Speech Models. [![arXiv-2606.11167](https://img.shields.io/badge/arXiv--2606.11167-b31b1b.svg)](https://arxiv.org/abs/2606.11167) [![Website-Link][im-web]](https://huggingface.co/kyutai/personaplex-rl-seamless) [![HF-Model][im-hf]](https://huggingface.co/kyutai/moshika-rl-seamless) 🧩
  - _分别奖励停顿处理、轮次交接、附和与打断行为。Moshika 与 PersonaPlex 的 RL 权重均需接受访问条件。_
- **[2026-04]** **WavAlign** - WavAlign: Enhancing Intelligence and Expressiveness in Spoken Dialogue Models via Adaptive Hybrid Post-Training. [![arXiv-2604.14932](https://img.shields.io/badge/arXiv--2604.14932-b31b1b.svg)](https://arxiv.org/abs/2604.14932) 📄
  - _对齐方法提升口语对话模型智能与表达力。_
- **[2026-04]** **DualAxisRM** - Dual-Axis Generative Reward Model Toward Semantic and Turn-taking Robustness in Interactive Spoken Dialogue Models. [![arXiv-2604.14920](https://img.shields.io/badge/arXiv--2604.14920-b31b1b.svg)](https://arxiv.org/abs/2604.14920) 📄
  - _生成式奖励模型，联合打分语义与轮次质量。_
- **[2026-04]** **ASPIRin** - ASPIRin: Action Space Projection for Interactivity-Optimized Reinforcement Learning in Full-Duplex Speech Language Models. [![arXiv-2604.10065](https://img.shields.io/badge/arXiv--2604.10065-b31b1b.svg)](https://arxiv.org/abs/2604.10065) 📄
  - _投影说/静音动作空间，优化双工交互性。_
- **[2025-10] [COLM'25]** **ORISE** - ORISE: Reinforcement Learning Enhanced Full-Duplex Spoken Dialogue LMs. [![Docs-Link][im-docs]](https://openreview.net/forum?id=QbLbXz8Idp) 📄
  - _自动评估生成语音，为在线强化学习提供反馈，优化话轮交接、打断处理与附和行为。_
- **[2025-06]** **Moshi-Align** - Aligning Spoken Dialogue Models from User Interactions. [![arXiv-2506.21463](https://img.shields.io/badge/arXiv--2506.21463-b31b1b.svg)](https://arxiv.org/abs/2506.21463) 📄
  - _基于时机偏好对的 DPO，对齐双工口语模型。_
- **[2025-05]** **WavReward** - WavReward: Spoken Dialogue Models With Generalist Reward Evaluators. [![arXiv-2505.09558](https://img.shields.io/badge/arXiv--2505.09558-b31b1b.svg)](https://arxiv.org/abs/2505.09558) [![Website-Link][im-web]](https://github.com/jishengpeng/WavReward) 📄
  - _从音频评估口语回复。作者仓库仅预告后续发布，尚未提供评估模型。_

<a id="expressive"></a>
### 8.3 表达、共情与人设控制

- **[2026-11]** **EIP** - Embodied Interaction Policy: A Unified Model for Full-Duplex Human-Robot Interaction. [![arXiv-2611.27327](https://img.shields.io/badge/arXiv--2611.27327-b31b1b.svg)](https://arxiv.org/abs/2611.27327) [![Website-Link][im-web]](https://youqiang-gui.github.io/EIP/) [![Code-GitHub][im-code]](https://github.com/Youqiang-Gui/EIP) 🧩
  - _通过联合注意力耦合语音与动作专家，在听、说及打断时协调手势。已发布训练和离线推理代码，需另备权重。_
- **[2026-10]** **JAVIS** - JAVIS: Joint Audio-Visual Interaction and Streaming for Real-Time Conversational Agents. [![arXiv-2610.22499](https://img.shields.io/badge/arXiv--2610.22499-b31b1b.svg)](https://arxiv.org/abs/2610.22499) [![Website-Link][im-web]](https://mm.kaist.ac.kr/projects/JAVIS) 📄
  - _端到端流式框架，共享 LLM 表征经 Joint Refined Head 驱动语音与面部支路；含 JAVIS-Syn 语料。_
- **[2026-10]** **Initiative Vector** - Reference-Guided Turn-Taking Style Transfer for Full-Duplex Spoken Language Models. [![arXiv-2610.20763](https://img.shields.io/badge/arXiv--2610.20763-b31b1b.svg)](https://arxiv.org/abs/2610.20763) [![Website-Link][im-web]](https://elpsykongloo.github.io/initiative-vector/) 📄
  - _识别晚期层主动性向量，无需重训即可调节发言占比与轮次风格。_
- **[2026-10]** **EchoChat** - EchoChat: Structured Cognitive Reasoning in Empathetic Spoken Dialogue. [![arXiv-2610.04826](https://img.shields.io/badge/arXiv--2610.04826-b31b1b.svg)](https://arxiv.org/abs/2610.04826) 📄
  - _结构化认知推理管线，使共情口语对话超越直接情绪到回复映射。_
- **[2026-10] [ACM MM 2026]** **EMODE** - EMODE: Dynamic Para-Semantic Experts for Emotion-Aware Speech Language Modeling. [![arXiv-2610.06956](https://img.shields.io/badge/arXiv--2610.06956-b31b1b.svg)](https://arxiv.org/abs/2610.06956) 📄
  - _动态副语义专家分解语义与副语言通路；提出双语 MEPA 基准。_
- **[2026-10]** **ELLSA 2** - Full-Duplex Interaction with Speech, Expressions and Gestures. [![arXiv-2610.21452](https://img.shields.io/badge/arXiv--2610.21452-b31b1b.svg)](https://arxiv.org/abs/2610.21452) [![Code-GitHub][im-code]](https://github.com/bytedance/SALMONN/tree/ELLSA2) [![HF-Model][im-hf]](https://huggingface.co/tsinghua-ee/ELLSA2) 🔓
  - _端到端全双工语音并流式生成手势与表情；公开独立生成器权重与 ELLSA2 分支代码。_
- **[2026-09]** **SteerDuplex** - SteerDuplex: Steerable Duplex Speech Dialogue Models. [![arXiv-2609.12623](https://img.shields.io/badge/arXiv--2609.12623-b31b1b.svg)](https://arxiv.org/abs/2609.12623) [![Website-Link][im-web]](https://github.com/Utkarsh4430/SteerDuplex) 📄
  - _可控 Moshi 系双工模型，可引导对话行为。_
- **[2026-08]** **JoyAI-Talker** - JoyAI-Talker: Full-Duplex Speech Interactive Large Model Built for Empathetic Voice Agents. [![arXiv-2608.01119](https://img.shields.io/badge/arXiv--2608.01119-b31b1b.svg)](https://arxiv.org/abs/2608.01119) [![Website-Link][im-web]](https://research.joyai.com/joyai-talker) 📄
  - _Joy-Duplex 用交互状态 token 控制轮次，Thinker 和 Talker 分别处理语义与表达性语音。该模型与 JoyAI-VL-Interaction 权重不同。_
- [⭐️] **[2026-02]** **PersonaPlex** - PersonaPlex: Voice and Role Control for Full Duplex Conversational Speech Models. [![arXiv-2602.06053](https://img.shields.io/badge/arXiv--2602.06053-b31b1b.svg)](https://arxiv.org/abs/2602.06053) [![Website-Link][im-web]](https://research.nvidia.com/labs/adlr/personaplex/) [![Code-GitHub][im-code]](https://github.com/NVIDIA/personaplex) [![HF-Model][im-hf]](https://huggingface.co/nvidia/personaplex-7b-v1) 🧩
  - _Moshi 式双通道对话，文本提示控制角色，音频提示指定音色。代码公开，获取 Hugging Face 权重需登录并接受 NVIDIA Open Model License。_
- **[2026-01] [ACL Findings'26]** **F-Actor** - F-Actor: Controllable Conversational Behaviour in Full-Duplex Models. [![arXiv-2601.11329](https://img.shields.io/badge/arXiv--2601.11329-b31b1b.svg)](https://arxiv.org/abs/2601.11329) [![Website-Link][im-web]](https://huggingface.co/JSALT2026-Conv-AI-Simulator/f-actor-mimi-behavior-sd) [![Code-GitHub][im-code]](https://github.com/MaikeZuefle/f-actor) [![HF-Model][im-hf]](https://huggingface.co/maikezu/f-actor) [![Docs-Link][im-docs]](https://arxiv.org/abs/2609.29418) 🔓
  - _指令控制谁先开口、附和与打断的频率。原版使用 NanoCodec，只支持离线推理；后续工作换用因果 Mimi 才支持流式推理。_
- **[2025-08]** **OSUM-EChat** - OSUM-EChat: Enhancing End-to-End Empathetic Spoken Chatbot via Understanding-Driven Spoken Dialogue. [![arXiv-2508.09600](https://img.shields.io/badge/arXiv--2508.09600-b31b1b.svg)](https://arxiv.org/abs/2508.09600) [![Code-GitHub][im-code]](https://github.com/ASLP-lab/OSUM/tree/main/OSUM-EChat) [![HF-Model][im-hf]](https://huggingface.co/ASLP-lab/OSUM-EChat) 🔓
  - _根据副语言线索生成共情回复，已发布的版本分别用自然语言或标签表示这些线索。_
- **[2025-07]** **OpenS2S** - OpenS2S: Advancing Fully Open-Source End-to-End Empathetic Large Speech Language Model. [![arXiv-2507.05177](https://img.shields.io/badge/arXiv--2507.05177-b31b1b.svg)](https://arxiv.org/abs/2507.05177) [![Code-GitHub][im-code]](https://github.com/CASIA-LM/OpenS2S) [![HF-Model][im-hf]](https://huggingface.co/CASIA-LM/OpenS2S) [![Data-Link][im-data]](https://huggingface.co/datasets/CASIA-LM/OpenS2S_Datasets) 🔓
  - _流式解码器根据语言模型的隐状态预测语音 token，再用单独发布的 GLM-4-Voice 解码器合成波形。_
- **[2025-01] [NeurIPS'25]** **OpenOmni** - OpenOmni: Advancing Open-Source Omnimodal Large Language Models with Progressive Multimodal Alignment and Real-Time Self-Aware Emotional Speech Synthesis. [![arXiv-2501.04561](https://img.shields.io/badge/arXiv--2501.04561-b31b1b.svg)](https://arxiv.org/abs/2501.04561) [![Code-GitHub][im-code]](https://github.com/RainBowLuoCS/OpenOmni) [![HF-Model][im-hf]](https://huggingface.co/Tongyi-ConvAI/OpenOmni) 🔓
  - _将图像与语音输入对齐到文本模型，合成带情感的语音。公开权重含 Qwen2、模态投影层与自回归语音生成器。_
- **[2025-01]** **LUCY** - LUCY: Linguistic Understanding and Control Yielding Early Stage of Her. [![arXiv-2501.16327](https://img.shields.io/badge/arXiv--2501.16327-b31b1b.svg)](https://arxiv.org/abs/2501.16327) [![Code-GitHub][im-code]](https://github.com/VITA-MLLM/LUCY) [![HF-Model][im-hf]](https://huggingface.co/VITA-MLLM/LUCY-Audio-Encoder-110kh) [![Data-Link][im-data]](https://huggingface.co/datasets/VITA-MLLM/Emotion_NaturalConv_FunctionCall) 🧩
  - _论文评测情感控制和函数调用。作者提供代码、训练数据和已对齐的音频编码器，未确认完整对话权重已发布。_
- **[2024-09]** **EMOVA** - EMOVA: Empowering Language Models to See, Hear and Speak with Vivid Emotions. [![arXiv-2409.18042](https://img.shields.io/badge/arXiv--2409.18042-b31b1b.svg)](https://arxiv.org/abs/2409.18042) [![Website-Link][im-web]](https://huggingface.co/Emova-ollm/emova_speech_tokenizer_hf) [![Code-GitHub][im-code]](https://github.com/emova-ollm/EMOVA) [![HF-Model][im-hf]](https://huggingface.co/Emova-ollm/emova-qwen-2-5-7b-hf) 🔓
  - _使用独立的语音分词器，支持在中英文语音回复中控制说话人、音高和情感。_

<a id="simul-s2st"></a>
### 8.4 同声传译（流式 S2ST）

- **[2026-12]** **Gemini 4 Live Translate** - Gemini 4 Live Translate for Streaming Speech-to-Speech Translation. [![Website-Link][im-web]](https://ai.google.dev/gemini-api/docs/changelog) [![Docs-Link][im-docs]](https://ai.google.dev/gemini-api/docs/models/gemini-4-live-translate) 🔒
  - _12 月 2 日发布的实时语音翻译专用模型。默认匹配原说话人音色，也可选预设音色；区别于对话型号 `gemini-4-live`。_
- **[2026-09]** **FAST-CAP** - All In Good Time: Causality-Aware Framework for LLM-Based Simultaneous Speech-to-Speech Translation. [![arXiv-2609.30416](https://img.shields.io/badge/arXiv--2609.30416-b31b1b.svg)](https://arxiv.org/abs/2609.30416) 📄
  - _因果感知 LLM 框架，用于同声语音翻译。_
- **[2026-06]** **Gemini 3.5 Live Translate Preview** - Gemini Live Speech Translation Preview. [![Docs-Link][im-docs]](https://ai.google.dev/gemini-api/docs/deprecations) 🔒
  - _Google 建议从 `gemini-3.5-live-translate-preview` 升级至 `gemini-4-live-translate`，尚未公布停服日期。_
- **[2026-05]** **GPT-Realtime-Translate** - OpenAI realtime speech translation SKU. [![Docs-Link][im-docs]](https://developers.openai.com/api/docs/models/gpt-realtime-translate) 🔒
  - _面向实时翻译的端点；不是通用双工闲聊模型。_
- **[2026-02]** **Hibiki-Zero** - Simultaneous Speech-to-Speech Translation Without Aligned Data. [![arXiv-2602.11072](https://img.shields.io/badge/arXiv--2602.11072-b31b1b.svg)](https://arxiv.org/abs/2602.11072) [![Code-GitHub][im-code]](https://github.com/kyutai-labs/hibiki-zero) [![HF-Model][im-hf]](https://huggingface.co/kyutai/hibiki-zero-3b-pytorch-bf16) [![Blog-Link][im-blog]](https://kyutai.org/blog/2026-02-12-hibiki-zero/) 🔓
  - _将法语、西班牙语、葡萄牙语或德语语音实时译为英语，训练时无需词级对齐。_
- **[2025-09]** **qwen3-livetranslate** - Qwen3 live speech translation model/API. [![Website-Link][im-web]](https://www.alibabacloud.com/en/notice/detail?id=2345) [![Docs-Link][im-docs]](https://www.alibabacloud.com/help/en/model-studio/model-depreciation) 🔒
  - _`qwen3-livetranslate-flash-realtime` 已于 2026-10-10 退役。`qwen3-livetranslate-flash` 及其 `-2025-12-01` 快照计划于 2027-03-01 停服。_
- **[2025-07]** **StreamUni** - StreamUni: Achieving Streaming Speech Translation with a Unified Large Speech-Language Model. [![arXiv-2507.07803](https://img.shields.io/badge/arXiv--2507.07803-b31b1b.svg)](https://arxiv.org/abs/2507.07803) 📄
  - _统一模型覆盖多方向流式语音翻译。_
- **[2025-07]** **Seed LiveInterpret 2.0** - Seed LiveInterpret 2.0: End-to-end Simultaneous Speech-to-speech Translation with Your Voice. [![arXiv-2507.17527](https://img.shields.io/badge/arXiv--2507.17527-b31b1b.svg)](https://arxiv.org/abs/2507.17527) [![Website-Link][im-web]](https://seed.bytedance.com/en/seed_liveinterpret) [![Blog-Link][im-blog]](https://seed.bytedance.com/en/blog/seed-liveinterpret-2-0-released-an-end-to-end-simultaneous-interpretation-model-featuring-ultra-high-accuracy-close-to-human-interpreters-low-latency-of-3-seconds-and-real-time-voice-cloning) 🔒
  - _字节跳动在火山引擎推出中英双向同声传译服务，可在播报译文时继续接收语音。_
- **[2025-06]** **Apple Live Translation** - Apple Intelligence Live Translation in Phone, FaceTime and Messages. [![Website-Link][im-web]](https://www.apple.com/newsroom/2025/06/apple-intelligence-gets-even-more-powerful-with-new-capabilities-across-apple-devices/) 🔒
  - _2025 年 6 月 9 日公布。端侧模型在电话中朗读译文，在 FaceTime 中显示翻译字幕，在信息中翻译文字。_
- **[2025-04]** **SimulS2S-LLM** - SimulS2S-LLM: Unlocking Simultaneous Inference of Speech LLMs for Speech-to-Speech Translation. [![arXiv-2504.15509](https://img.shields.io/badge/arXiv--2504.15509-b31b1b.svg)](https://arxiv.org/abs/2504.15509) 📄
  - _将语音 LLM 适配为同声语音到语音推理。_
- **[2025-03]** **InfiniSST** - InfiniSST: Simultaneous Translation of Unbounded Speech with Large Language Model. [![arXiv-2503.02969](https://img.shields.io/badge/arXiv--2503.02969-b31b1b.svg)](https://arxiv.org/abs/2503.02969) 📄
  - _面向无界/长语音流的同声翻译。_
- [⭐️] **[2025-02]** **Hibiki** - High-Fidelity Simultaneous Speech-To-Speech Translation. [![arXiv-2502.03382](https://img.shields.io/badge/arXiv--2502.03382-b31b1b.svg)](https://arxiv.org/abs/2502.03382) [![Code-GitHub][im-code]](https://github.com/kyutai-labs/hibiki) [![HF-Model][im-hf]](https://huggingface.co/kyutai/hibiki-2b-pytorch-bf16) [![Blog-Link][im-blog]](https://kyutai.org/blog/2025-02-10-hibiki/) 🔓
  - _在接收法语语音的同时，通过并行的输出流生成英语语音和对应文本。_
- **[2024-07]** **CLASI** - Towards Achieving Human Parity on End-to-end Simultaneous Speech Translation via LLM Agent. [![arXiv-2407.21646](https://img.shields.io/badge/arXiv--2407.21646-b31b1b.svg)](https://arxiv.org/abs/2407.21646) 📄
  - _端到端同声传译，目标逼近人类水平。_
- **[2024-06] [ACL'24]** **StreamSpeech** - StreamSpeech: Simultaneous Speech-to-Speech Translation with Multi-task Learning. [![arXiv-2406.03049](https://img.shields.io/badge/arXiv--2406.03049-b31b1b.svg)](https://arxiv.org/abs/2406.03049) [![Code-GitHub][im-code]](https://github.com/ictnlp/StreamSpeech) [![HF-Model][im-hf]](https://huggingface.co/ICTNLP/StreamSpeech_Models) 🔓
  - _结合流式识别、语音到文本翻译和语音到语音翻译。离线与同传权重均覆盖法语、德语和西班牙语到英语。_
- **[2023-12]** **SeamlessStreaming** - Seamless: Multilingual Expressive and Streaming Speech Translation. [![arXiv-2312.05187](https://img.shields.io/badge/arXiv--2312.05187-b31b1b.svg)](https://arxiv.org/abs/2312.05187) [![Code-GitHub][im-code]](https://github.com/facebookresearch/seamless_communication/tree/main/src/seamless_communication/cli/streaming) [![HF-Model][im-hf]](https://huggingface.co/facebook/seamless-streaming) [![Docs-Link][im-docs]](https://github.com/facebookresearch/seamless_communication/tree/main/docs/streaming) 🔓
  - _公开的流式同传权重支持 96 种语言的文本输出或 36 种语言的语音输出。另一个表达性同传模式需要申请声码器权重。_

<a id="multiparty"></a>
### 8.5 多方交互

- **[2026-12]** **MOSS-Live 1.1** - MOSS-Live 1.1 with Proactive Vision and Asynchronous Tasks. [![Website-Link][im-web]](https://www.moss.cn/en/models/moss-live) [![Blog-Link][im-blog]](https://www.moss.cn/blog/moss-live-1-1-upgrade-outperforms-gpt-doubao-interaction) [![Docs-Link][im-docs]](https://platform.moss.cn/docs/models/moss-live-1.1) 🔒
  - _12 月 14 日更新：选择何时插入多人对话，监看视觉线索并委派长任务。视频需用 WebSocket，WebRTC 仅语音。旧版 1.0 ID 现映射到 1.1。_
- **[2026-12]** **Duplex-Text-2** - Streaming Text Dialogue with Inline Reasoning and Asynchronous Tools. [![HF-Model][im-hf]](https://huggingface.co/Trelis/Duplex-text-2) 🔓
  - _在 80 ms 文本时间轴上交错处理带说话人标签的输入、静默推理块与异步工具结果。语音部署仍需流式 ASR 和 TTS。_
- **[2026-11]** **EMIP** - EMIP: Embodied Multi-Party Interaction Platform. [![arXiv-2611.29333](https://img.shields.io/badge/arXiv--2611.29333-b31b1b.svg)](https://arxiv.org/abs/2611.29333) [![Code-GitHub][im-code]](https://github.com/AI-Humans-Lab/EMIP-Embodied-Multi-Party-Interaction-Platform) 🧩
  - _支持多人和多个智能体边说边行动的共享虚拟环境。MCP 接口提供观测、动作与音频输入输出，发布的是实验平台而非机器人权重。_
- **[2026-10]** **SmoothConv / DuplexConv** - SmoothConv and DuplexConv: Complementary Mandarin Multi-Party Conversational Speech Corpora for Speech Interaction. [![arXiv-2610.11150](https://img.shields.io/badge/arXiv--2610.11150-b31b1b.svg)](https://arxiv.org/abs/2610.11150) [![Code-GitHub][im-code]](https://github.com/qualialabsAI/SmoothConv-DuplexConv) [![HF-Dataset][im-dataset]](https://huggingface.co/datasets/qualialabsAI/DuplexConv) [![Data-Link][im-data]](https://huggingface.co/datasets/qualialabsAI/SmoothConv) 🧩
  - _两至四人普通话对话，同步分轨录音。SmoothConv 含 100 小时人工核验标注，供评测使用；DuplexConv 含 2,000 小时自动标注语音，供训练使用。_
- **[2026-10]** **Jarvis (Multi-Party)** - Jarvis: A Proactive Speech Agent for Multi-Party Conversations. [![arXiv-2610.07506](https://img.shields.io/badge/arXiv--2610.07506-b31b1b.svg)](https://arxiv.org/abs/2610.07506) 📄
  - _文档 grounding 的多方主动语音智能体，在认知偏差时介入；与 Amphion 双系统 Jarvis Harness 不同。_
- **[2026-09]** **MultiTalk** - MultiTalk: Scaling Full-Duplex Speech Models to Long, Multi-Party, Bilingual Conversation. [![arXiv-2609.36903](https://img.shields.io/badge/arXiv--2609.36903-b31b1b.svg)](https://arxiv.org/abs/2609.36903) 📄
  - _将全双工语音模型扩展到长多方对话。_
- **[2025-07]** **Triadic VAP** - Triadic Multi-party Voice Activity Projection for Turn-taking in Spoken Dialogue Systems. [![arXiv-2507.07518](https://img.shields.io/badge/arXiv--2507.07518-b31b1b.svg)](https://arxiv.org/abs/2507.07518) 📄
  - _将 VAP 扩展到三方/多方轮次预测。_
- **[2025-05]** **DualTalk** - DualTalk: Dual-Speaker Interaction for 3D Talking Head Conversations. [![arXiv-2505.18096](https://img.shields.io/badge/arXiv--2505.18096-b31b1b.svg)](https://arxiv.org/abs/2505.18096) 📄
  - _双说话人头像交互，建模重叠对话行为。_

<a id="low-latency"></a>
### 8.6 低延迟解码与系统

- **[2026-12]** **Skydive-Neo** - Skydive-Neo: An Open-Source Native Full-Duplex Voice Computer-Use Agent. [![arXiv-2612.36607](https://img.shields.io/badge/arXiv--2612.36607-b31b1b.svg)](https://arxiv.org/abs/2612.36607) 📄
  - _通过因果音频适配器将语音与 GUI 观测接入冻结 VLM 以解码动作。论文的 OSWorld 测试使用合成语音；尚未核实公开代码与权重。_
- **[2026-11]** **Speculative Listening** - Decode Before You Hear: Speculative Listening for Chunk-Interleaved Full-Duplex Speech Language Models. [![arXiv-2611.06982](https://img.shields.io/badge/arXiv--2611.06982-b31b1b.svg)](https://arxiv.org/abs/2611.06982) 📄
  - _利用空闲算力假设下一块输入为静音，提前起草输出，待真实音频到达再验证。配套 TickTock-Bench 区分语音和工具调用的解码延迟。_
- **[2026-11]** **ReFrame** - ReFrame: Silence-Aware Compute Reclamation for Full-Duplex Speech Models. [![arXiv-2611.01835](https://img.shields.io/badge/arXiv--2611.01835-b31b1b.svg)](https://arxiv.org/abs/2611.01835) 📄
  - _在双方静默和稳定聆听时做帧级投机计算，将省下的 GPU 时间分给可暂停和恢复的检索与语言模型任务，及时注入结果。_
- **[2026-10]** **Heard Enough to Act** - Heard Enough to Act: Early Tool Calling in Spoken Dialogue Systems. [![arXiv-2610.34653](https://img.shields.io/badge/arXiv--2610.34653-b31b1b.svg)](https://arxiv.org/abs/2610.34653) 📄
  - _在合成对话中标注最早能确定工具及全部必填参数的语音前缀。分块策略判断何时信息足够，再由下游模块组装调用。_
- **[2026-10]** **Diffuplex** - Full-duplex Spoken Language Modeling with Discrete Diffusion. [![arXiv-2610.17780](https://img.shields.io/badge/arXiv--2610.17780-b31b1b.svg)](https://arxiv.org/abs/2610.17780) [![Website-Link][im-web]](https://cchen1436.github.io/diffuplex-website) 📄
  - _AR 交互策略加并行离散扩散生成回复内容；与首尔市立大学 DiffuPlex（滚动掩码扩散）不同。_
- **[2026-10]** **DiffuPlex** - DiffuPlex: Accelerating Full-Duplex Spoken Dialog Models via Rolling Masked Diffusion. [![arXiv-2610.12214](https://img.shields.io/badge/arXiv--2610.12214-b31b1b.svg)](https://arxiv.org/abs/2610.12214) [![Website-Link][im-web]](https://diffuplex.github.io/) 📄
  - _滚动掩码扩散在一次骨干前向中预测多帧用户/助手未来；与 NVIDIA Diffuplex（离散扩散）不同。_
- **[2026-06] [Interspeech'26]** **Endpoint Anticipation** - Endpoint Anticipation for Low-Latency Spoken Dialogue. [![arXiv-2606.13450](https://img.shields.io/badge/arXiv--2606.13450-b31b1b.svg)](https://arxiv.org/abs/2606.13450) [![Code-GitHub][im-code]](https://github.com/bloodraven66/EndpointAnticipation) [![HF-Model][im-hf]](https://huggingface.co/viks66/endpoint-anticipation) 🔓
  - _提前预测可能的轮末，让后台尽早生成草稿，等确认终点后再播放。_
- **[2026-05] [ICML'26]** **ProactiveLLM** - ProactiveLLM: Learning Active Interaction for Streaming Large Language Models. [![arXiv-2606.00523](https://img.shields.io/badge/arXiv--2606.00523-b31b1b.svg)](https://arxiv.org/abs/2606.00523) [![Website-Link][im-web]](https://icml.cc/virtual/2026/poster/61196) 📄
  - _根据增量输入判断应继续读取还是开始生成。这是一种读写调度策略，不代表存在独立推理流。_
- **[2025-09]** **Kyutai DSM** - Streaming Sequence-to-Sequence Learning with Delayed Streams Modeling. [![arXiv-2509.08753](https://img.shields.io/badge/arXiv--2509.08753-b31b1b.svg)](https://arxiv.org/abs/2509.08753) [![Website-Link][im-web]](https://huggingface.co/kyutai/tts-1.6b-en_fr) [![Code-GitHub][im-code]](https://github.com/kyutai-labs/delayed-streams-modeling) [![HF-Model][im-hf]](https://huggingface.co/kyutai/stt-1b-en_fr) 🔓
  - _让输出流相对输入流延迟。Kyutai 分别发布了流式语音识别和合成权重，并非对话模型。_
- **[2025-06]** **Stream-Omni** - Stream-Omni: Simultaneous Multimodal Interactions with Large Language-Vision-Speech Model. [![arXiv-2506.13642](https://img.shields.io/badge/arXiv--2506.13642-b31b1b.svg)](https://arxiv.org/abs/2506.13642) [![Code-GitHub][im-code]](https://github.com/ictnlp/Stream-Omni) [![HF-Model][im-hf]](https://huggingface.co/ICTNLP/stream-omni-8b) 🔓
  - _在语音交互中显示输入转写和回复文本。展示这些中间结果与边听边说是不同的能力。_
- **[2025-06]** **PredGen** - PredGen: Accelerated Inference of Large Language Models through Input-Time Speculation for Real-Time Speech Interaction. [![arXiv-2506.15556](https://img.shields.io/badge/arXiv--2506.15556-b31b1b.svg)](https://arxiv.org/abs/2506.15556) [![Code-GitHub][im-code]](https://github.com/jacklishufan/PredGen) 🧩
  - _在增量输入期间做投机计算以降低解码延迟。研究模拟流式输入，不是完整双工语音系统的评测。_
- **[2025-05]** **VITA-Audio** - VITA-Audio: Fast Interleaved Cross-Modal Token Generation for Efficient Large Speech-Language Model. [![arXiv-2505.03739](https://img.shields.io/badge/arXiv--2505.03739-b31b1b.svg)](https://arxiv.org/abs/2505.03739) [![Code-GitHub][im-code]](https://github.com/VITA-MLLM/VITA-Audio) [![HF-Model][im-hf]](https://huggingface.co/VITA-MLLM/VITA-Audio-Boost) 🔓
  - _交错跨模态 token，加速流式语音应答。_
- **[2025-04] [EMNLP'25]** **VocalNet** - VocalNet: Speech LLM with Multi-Token Prediction for Faster and High-Quality Generation. [![arXiv-2504.04060](https://img.shields.io/badge/arXiv--2504.04060-b31b1b.svg)](https://arxiv.org/abs/2504.04060) [![Code-GitHub][im-code]](https://github.com/SJTU-OmniAgent/VocalNet) [![HF-Model][im-hf]](https://huggingface.co/VocalNet/VocalNet-8B) 🔓
  - _语音解码器在每个推理步骤预测多个语音 token，加快回复生成。_
- **[2024-10]** **IntrinsicVoice** - IntrinsicVoice: Empowering LLMs with Intrinsic Real-time Voice Interaction Abilities. [![arXiv-2410.08035](https://img.shields.io/badge/arXiv--2410.08035-b31b1b.svg)](https://arxiv.org/abs/2410.08035) 📄
  - _GroupFormer 分组预测语音单元以缩短解码时间。延迟从用户说完后起算，并非同时听说的评测。_

<a id="industry"></a>
## 🏢 产业全景

按厂商整理的闭源 API、产品演示与开放权重发布（截至 2026-12-25）。宣布弃用不等于已停服；请核对具体模型 ID 与日期。

<a id="industry-openai"></a>
### OpenAI

- **[2026-12]** **Skydive** - OpenAI Skydive for Real-Time Desktop Control. [![Blog-Link][im-blog]](https://openai.com/index/meet-skydive/) [![Docs-Link][im-docs]](https://help.openai.com/en/articles/20001745-using-skydive-on-mac-and-windows) 🔒
  - _用户话未说完即可开始操作，执行中可继续接收纠正。官方展示的反馈是屏幕文字与标注，证明的是边听边做，不能据此推断同时听说。_
- [⭐️] **[2026-12]** **GPT-Live-1.2** - OpenAI GPT-Live-1.2 with Live Video Input and Audio-Aware Delegation. [![Website-Link][im-web]](https://developers.openai.com/api/docs/guides/live-delegation) [![Blog-Link][im-blog]](https://developers.openai.com/api/docs/changelog) [![Docs-Link][im-docs]](https://developers.openai.com/api/docs/models/gpt-live-1.2) 🔒
  - _新增 WebRTC 视频，`speech_eagerness` 在启动时设置。创建会话时可开启 `include_input_audio`（默认关闭），向 Responses 后台发送转写及用户最近一轮末尾最多 15 秒的可用原声。_
- [⭐️] **[2026-10]** **GPT-Live-1.1** - OpenAI GPT-Live-1.1 and GPT-Live-1.1 Quip. [![Website-Link][im-web]](https://deploymentsafety.openai.com/gpt-live-1-1) [![Blog-Link][im-blog]](https://developers.openai.com/api/docs/changelog) [![Docs-Link][im-docs]](https://developers.openai.com/api/docs/models/gpt-live-1.1) 🔒
  - _10 月开始在产品端推送；`gpt-live-1.1` 于 2026-11-19 上线 API，改善多语转写与口音一致性。WebRTC 待机可暂停推理，听到说话后恢复。_
- [⭐️] **[2026-07]** **gpt-realtime-2.1** - OpenAI GPT Realtime 2.1 / 2.1 mini. [![Website-Link][im-web]](https://developers.openai.com/api/docs/changelog) [![Docs-Link][im-docs]](https://developers.openai.com/api/docs/models/gpt-realtime-2.1) 🔒
  - _7 月 6 日在 `/v1/realtime` 上线，支持可配置推理与工具调用。与可委派后台的 GPT-Live 会话是不同接口。_
- **[2026-07]** **GPT-Live-1 mini** - OpenAI GPT-Live-1 mini for ChatGPT Voice. [![Blog-Link][im-blog]](https://openai.com/index/introducing-gpt-live/) [![Docs-Link][im-docs]](https://deploymentsafety.openai.com/gpt-live-1-1) 🔒
  - _7 月推出的 ChatGPT Voice 型号，后继为 GPT-Live-1.1 Quip。两者均为产品端名称，并非已公布的 Live API 模型 ID。_
- [⭐️] **[2026-07]** **GPT-Live-1** - GPT-Live 1: Native Full-Duplex Voice with Backend Delegation. [![Website-Link][im-web]](https://developers.openai.com/api/docs/deprecations) [![Blog-Link][im-blog]](https://developers.openai.com/api/docs/changelog) [![Docs-Link][im-docs]](https://developers.openai.com/api/docs/models/gpt-live-1) 🔒
  - _音频 / 文本前台，支持 Responses 或客户端委派。API 于 2026-09-10 正式可用；`gpt-live-1` 于 2026-12-01 宣布弃用，计划 2027-06-01 停服。_
- **[2026-05]** **GPT-Realtime-2** - GPT Realtime 2 series update. [![Website-Link][im-web]](https://developers.openai.com/api/docs/deprecations) [![Docs-Link][im-docs]](https://developers.openai.com/api/docs/models/gpt-realtime-2) 🔒
  - _支持可配置推理的语音到语音模型。`gpt-realtime-2` 于 2026-12-01 宣布弃用，计划 2027-06-01 停服，建议迁移至 `gpt-realtime-2.1`。_
- **[2026-05]** **GPT-Realtime-Translate** - OpenAI realtime speech translation SKU. [![Docs-Link][im-docs]](https://developers.openai.com/api/docs/models/gpt-realtime-translate) 🔒
  - _面向实时翻译的端点；不是通用双工闲聊模型。_
- **[2026-02]** **GPT Audio 1.5** - OpenAI GPT Audio 1.5 family. [![Docs-Link][im-docs]](https://developers.openai.com/api/docs/models/gpt-audio-1.5) 🔒
  - _Chat Completions 音频问答/生成——不是全双工 Live/Realtime。_
- **[2025-08]** **gpt-realtime** - gpt-realtime GA / model family notes. [![Website-Link][im-web]](https://developers.openai.com/api/docs/deprecations) [![Docs-Link][im-docs]](https://developers.openai.com/api/docs/models/gpt-realtime) 🔒
  - _`gpt-realtime` 与 `gpt-realtime-mini` 于 2026-07-20 宣布弃用，计划 2027-01-20 停服。官方建议迁移至对应的 2.1 型号。_
- **[2024-09]** **Advanced Voice Mode** - ChatGPT Advanced Voice Mode with GPT-4o. [![Blog-Link][im-blog]](https://openai.com/index/introducing-gpt-live/) [![Docs-Link][im-docs]](https://help.openai.com/en/articles/9624314-model-release-notes) 🔒
  - _高级语音模式使用 GPT-4o 原生音频能力，仍按话轮交互。它不同于早期的三模型级联语音系统，也不同于 2026 年推出的全双工 GPT-Live。_

<a id="industry-google"></a>
### Google DeepMind

- [⭐️] **[2026-12]** **Gemini Live Duplex 1** - Gemini Live Duplex 1 for Full-Duplex Audio and Video. [![Website-Link][im-web]](https://ai.google.dev/gemini-api/docs/changelog) [![Blog-Link][im-blog]](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-live-duplex-1/) [![Docs-Link][im-docs]](https://ai.google.dev/gemini-api/docs/live-api/duplex) 🔒
  - _仅通过 Live Interactions API（`v1beta`）提供。说话时持续处理 200 ms 音频帧和每秒一帧的视频，由内置后台模型推理、调用工具。区别于轮次式 `gemini-live-1`。_
- **[2026-12]** **Gemini Live 1** - Gemini Live 1 for Turn-Based Realtime Audio and Video. [![Website-Link][im-web]](https://ai.google.dev/gemini-api/docs/models/gemini-live-1) [![Blog-Link][im-blog]](https://ai.google.dev/gemini-api/docs/changelog) [![Docs-Link][im-docs]](https://ai.google.dev/gemini-api/docs/live-api) 🔒
  - _12 月 16 日正式支持 Live Interactions 与 BidiGenerateContent。支持 VAD、打断、主动视频和后台推理期间的语音进度播报；对话仍按轮次组织。_
- **[2026-12]** **Gemini 4 Live Translate** - Gemini 4 Live Translate for Streaming Speech-to-Speech Translation. [![Website-Link][im-web]](https://ai.google.dev/gemini-api/docs/changelog) [![Docs-Link][im-docs]](https://ai.google.dev/gemini-api/docs/models/gemini-4-live-translate) 🔒
  - _12 月 2 日发布的实时语音翻译专用模型。默认匹配原说话人音色，也可选预设音色；区别于对话型号 `gemini-4-live`。_
- **[2026-12]** **Gemini 4 Live** - Gemini 4 Live with Background Reasoning and Proactive Video. [![Website-Link][im-web]](https://ai.google.dev/gemini-api/docs/changelog) [![Docs-Link][im-docs]](https://ai.google.dev/gemini-api/docs/models/gemini-4-live) 🔒
  - _12 月 2 日发布：同一接口可选快速应答或带异步工具的后台推理。Proactive Video 可在摄像头或共享屏幕发生变化时主动发言。_
- **[2026-09]** **Gemini 3.8 Live** - Introducing Gemini 3.8 Live and 3.8 Live Extended Thinking. [![Blog-Link][im-blog]](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-3-8-live-gemini-3-8-live-extended-thinking/) [![Docs-Link][im-docs]](https://ai.google.dev/gemini-api/docs/models/gemini-3.8-live) 🔒
  - _两款模型同时正式发布，均支持异步工具调用；其中 Extended Thinking 版可配置推理强度。_
- [⭐️] **[2026-09]** **Gemini 3.8 Live Extended Thinking** - Gemini 3.8 Live with Extended Thinking. [![Website-Link][im-web]](https://ai.google.dev/gemini-api/docs/changelog) [![Docs-Link][im-docs]](https://ai.google.dev/gemini-api/docs/live-api/tools) 🔒
  - _2026 年 9 月 15 日与 `gemini-3.8-live` 一同发布的独立型号。`gemini-3.8-live-extended-thinking` 可在后台推理时继续对话，仅支持异步函数调用；3 月的 `gemini-3.1-flash-live-preview` 仅支持同步调用。_
- **[2026-06]** **Gemini 3.5 Live Translate Preview** - Gemini Live Speech Translation Preview. [![Docs-Link][im-docs]](https://ai.google.dev/gemini-api/docs/deprecations) 🔒
  - _Google 建议从 `gemini-3.5-live-translate-preview` 升级至 `gemini-4-live-translate`，尚未公布停服日期。_
- **[2026-03]** **Gemini 3.1 Flash Live** - Build real-time conversational agents with Gemini 3.1 Flash Live. [![Blog-Link][im-blog]](https://blog.google/innovation-and-ai/technology/developers-tools/build-with-gemini-3-1-flash-live/) [![Docs-Link][im-docs]](https://ai.google.dev/gemini-api/docs/models/gemini-3.1-flash-live-preview) 🔒
  - _谷歌发布面向实时语音与视觉智能体的 `gemini-3.1-flash-live-preview`。该预览版仅支持同步函数调用。_
- **[2025-05]** **Gemini 2.5 Flash Native Audio** - Gemini 2.5 Flash Native Audio in the Live API. [![Website-Link][im-web]](https://ai.google.dev/gemini-api/docs/deprecations) [![Blog-Link][im-blog]](https://developers.googleblog.com/en/google-io-2025-developer-keynote-recap/) [![Docs-Link][im-docs]](https://ai.google.dev/gemini-api/docs/changelog) 🔒
  - _首个原生音频预览版于 2025-05-20 发布。Google 列出的 `gemini-2.5-flash-native-audio-preview-12-2025` 最早停服日期为 2027-03-31，建议迁移至 `gemini-live-1`；这不是确定的停服日。_

<a id="industry-alibaba"></a>
### 阿里 / 通义千问

- [⭐️] **[2026-11]** **Qwen-Audio-3.1-Live** - Qwen-Audio-3.1-Live with Interleaved Speech States and Asynchronous Delegation. [![Website-Link][im-web]](https://help.aliyun.com/zh/model-studio/qwen-audio-live) [![Blog-Link][im-blog]](https://qwenaudio.github.io/blog/qwen-audio-3-1-live/) [![Docs-Link][im-docs]](https://www.alibabacloud.com/help/en/model-studio/qwen-audio-live-client-events) 🔒
  - _`qwen-audio-3.1-live` 是服务 ID。双工前台交错处理音频与助手状态（`session.model=qwen-audio-4.0-realtime-preview`，`turn_detection.type=duplex`）。Client 模式由应用按 `delegation_id` 回传进展与结果，Responses 模式则由服务端投递。_
- **[2026-09]** **Qwen3.8-Omni-Flash-Realtime** - Qwen3.8-Omni: Towards Native Omni-Modal Agents. [![arXiv-2609.25611](https://img.shields.io/badge/arXiv--2609.25611-b31b1b.svg)](https://arxiv.org/abs/2609.25611) [![Code-GitHub][im-code]](https://github.com/QwenLM/Qwen-Live-Harness) [![Docs-Link][im-docs]](https://www.alibabacloud.com/help/en/model-studio/qwen3-8-omni-flash-realtime) 🔒
  - _流式接收音频与图像帧，支持打断、函数调用和 MCP 工具，输出音频与文本。普通 `qwen3.8-omni-flash` 端点只输出文本。_
- [⭐️] **[2026-09]** **Qwen-Audio-3.1-Realtime** - Qwen-Audio-3.1-Realtime: Towards Reliable Agentic Voice Interaction. [![arXiv-2609.25176](https://img.shields.io/badge/arXiv--2609.25176-b31b1b.svg)](https://arxiv.org/abs/2609.25176) [![Website-Link][im-web]](https://qwenaudio.github.io/qwen-audio-3.1-realtime/) [![Blog-Link][im-blog]](https://qwenaudio.github.io/blog/qwen-audio-3-1-realtime/) [![Docs-Link][im-docs]](https://www.alibabacloud.com/help/en/model-studio/qwen-audio-3-1-realtime-flash) 🔒
  - _Plus 与 2026-10-27 新增的 Flash 将轮次控制与回复生成分开。报告中的持续任务 Harness 原型使用 3.0 前台；内置委派见 3.1 Live。_
- **[2026-07]** **Qwen-Audio 3.0** - Qwen-Audio 3.0 Realtime Plus / Flash. [![Docs-Link][im-docs]](https://www.alibabacloud.com/help/en/model-studio/qwen-audio-realtime-model-access) 🔒
  - _前代实时音频系列，支持函数调用与搜索。_
- **[2026-03]** **Qwen3.5-Omni-Plus-Realtime** - Qwen3.5 Omni Plus Realtime API. [![Code-GitHub][im-code]](https://github.com/QwenAudio/qwen-audio-agent) [![Docs-Link][im-docs]](https://www.alibabacloud.com/help/en/model-studio/qwen3-5-omni-plus-realtime) 🔒
  - _Plus 档实时 Omni API；与开源 Omni 权重不是同一交付物。_
- **[2025-09]** **qwen3-livetranslate** - Qwen3 live speech translation model/API. [![Website-Link][im-web]](https://www.alibabacloud.com/en/notice/detail?id=2345) [![Docs-Link][im-docs]](https://www.alibabacloud.com/help/en/model-studio/model-depreciation) 🔒
  - _`qwen3-livetranslate-flash-realtime` 已于 2026-10-10 退役。`qwen3-livetranslate-flash` 及其 `-2025-12-01` 快照计划于 2027-03-01 停服。_
- **[2025-09]** **Qwen3-Omni-Flash / Realtime** - Qwen3-Omni-Flash and Realtime Cloud APIs. [![Website-Link][im-web]](https://www.alibabacloud.com/en/notice/detail?id=2345) [![Docs-Link][im-docs]](https://www.alibabacloud.com/help/en/model-studio/qwen-omni) 🔒
  - _`qwen3-omni-flash` 和 `qwen3-omni-flash-realtime-2025-09-15` 快照计划于 2027-03-01 停服；公告不涉及全部 Realtime 版本或公开的 30B-A3B 权重。_
- [⭐️] **[2025-09]** **Qwen3-Omni** - Qwen3-Omni Technical Report. [![arXiv-2509.17765](https://img.shields.io/badge/arXiv--2509.17765-b31b1b.svg)](https://arxiv.org/abs/2509.17765) [![Code-GitHub][im-code]](https://github.com/QwenLM/Qwen3-Omni) [![HF-Model][im-hf]](https://huggingface.co/Qwen/Qwen3-Omni-30B-A3B-Instruct) [![Docs-Link][im-docs]](https://github.com/QwenLM/Qwen3-Omni/blob/main/cookbooks/audio_function_call.ipynb) 🔓
  - _Instruct 模型流式生成文本和语音。语音函数调用示例输出结构化调用请求，由应用执行。_

<a id="industry-bytedance"></a>
### 字节跳动 / Seed

- [⭐️] **[2026-08]** **SeedRealtime / Doubao-Seed-Realtime-1.0** - SeedRealtime: An Audio-Visual Full-Duplex LLM. [![Website-Link][im-web]](https://docs.volcengine.com/docs/doubao-voice/product-dynamics-1?lang=zh) [![Blog-Link][im-blog]](https://seed.bytedance.com/en/seedrealtime) [![Docs-Link][im-docs]](https://docs.volcengine.com/docs/doubao-voice/seedrealtime?lang=zh) 🔒
  - _8 月 5 日发布，11 月列入火山引擎产品动态。`session.model=1.3.0.0` 在双工语音上增加摄像头或屏幕画面（最高 2 FPS），支持视觉触发与工具调用。_
- [⭐️] **[2026-04]** **Seeduplex** - Doubao Seeduplex: Native Full-Duplex Speech Interaction Model. [![Blog-Link][im-blog]](https://research.doubao.com/en/seeduplex) 🔒
  - _字节原生全双工语音模型，支持连续双向对话。_
- **[2025-12]** **Doubao O2.0** - Doubao O2.0 omni / voice product line. [![Website-Link][im-web]](https://docs.volcengine.com/docs/doubao-voice/end-to-endreal-time-speech-large-model-api-access-document?lang=zh) [![Docs-Link][im-docs]](https://docs.volcengine.com/docs/real-time-communication/integrate-end-to-end-real-time-speech-llm?lang=zh) 🔒
  - _2025 年 12 月 17 日的 API 更新推出 O2.0（`1.2.1.1`）和 SC2.0（`2.2.0.0`）。旧版 RTC 接入不支持视觉输入。_
- **[2025-07]** **Seed LiveInterpret 2.0** - Seed LiveInterpret 2.0: End-to-end Simultaneous Speech-to-speech Translation with Your Voice. [![arXiv-2507.17527](https://img.shields.io/badge/arXiv--2507.17527-b31b1b.svg)](https://arxiv.org/abs/2507.17527) [![Website-Link][im-web]](https://seed.bytedance.com/en/seed_liveinterpret) [![Blog-Link][im-blog]](https://seed.bytedance.com/en/blog/seed-liveinterpret-2-0-released-an-end-to-end-simultaneous-interpretation-model-featuring-ultra-high-accuracy-close-to-human-interpreters-low-latency-of-3-seconds-and-real-time-voice-cloning) 🔒
  - _字节跳动在火山引擎推出中英双向同声传译服务，可在播报译文时继续接收语音。_
- **[2025-01]** **Seed Realtime Voice 2025** - Seed realtime voice model (2025). [![Website-Link][im-web]](https://seed.bytedance.com/en/realtime_voice) 🔒
  - _2025 官方实时语音谱系，早于 Seeduplex 研究发布。_

<a id="industry-others"></a>
### 其他厂商

- **[2026-12]** **Muse Realtime Voice** - Meta Muse Realtime Voice with Client or Server Delegation. [![Blog-Link][im-blog]](https://dev.meta.ai/resources/blog/introducing-muse-realtime-voice) [![Docs-Link][im-docs]](https://dev.meta.ai/docs/muse-realtime-voice) 🔒
  - _`muse-realtime-voice-1.0` 使用离散语音轮次。开启委派后，客户端智能体或服务端 Muse 模型可在后台执行任务，前台对话继续。_
- [⭐️] **[2026-12]** **MiniCPM-o 5.5** - MiniCPM-o 5.5 Full-Duplex Omni Agent with OmniAgent-Flow. [![Website-Link][im-web]](https://github.com/OpenBMB/MiniCPM-o) [![Docs-Link][im-docs]](https://platform.modelbest.cn/console/docs/api/o5_5) 🔒
  - _OmniAgent-Flow 用时分复用交错调度语音、推理与工具调用。需显式开启 `fc_duplex: true` 才支持工具和外部事件。12 月 23 日发布的是 API，另有开放运行时 CPM-o Desktop。_
- **[2026-12]** **MOSS-Live 1.1** - MOSS-Live 1.1 with Proactive Vision and Asynchronous Tasks. [![Website-Link][im-web]](https://www.moss.cn/en/models/moss-live) [![Blog-Link][im-blog]](https://www.moss.cn/blog/moss-live-1-1-upgrade-outperforms-gpt-doubao-interaction) [![Docs-Link][im-docs]](https://platform.moss.cn/docs/models/moss-live-1.1) 🔒
  - _12 月 14 日更新：选择何时插入多人对话，监看视觉线索并委派长任务。视频需用 WebSocket，WebRTC 仅语音。旧版 1.0 ID 现映射到 1.1。_
- [⭐️] **[2026-12]** **Inkling Interaction** - Thinking Machines Lab Inkling Interaction. [![Blog-Link][im-blog]](https://thinkingmachines.ai/news/inkling-interaction/) 🔒
  - _每个 200 ms 微轮次都可分出并行解码分支，直接调工具或管理多个后台会话，结果并回实时流。美国区体验开放，API 仅向部分合作方预览。_
- **[2026-12]** **Higgs Realtime 1.5** - Boson Higgs Realtime 1.5 with Asynchronous Tools and Visual Input. [![Blog-Link][im-blog]](https://www.boson.ai/blog/higgs-realtime-1-5) [![Docs-Link][im-docs]](https://docs.boson.ai/models/higgs-realtime/overview) 🔒
  - _12 月 3 日 API 更新：边说边自适应推理、流式摄像头画面与可取消的后台调用。取消待处理请求无法撤销工具已经完成的操作。_
- **[2026-12]** **HY Realtime** - Tencent Hunyuan End-to-End Voice Interaction via TRTC. [![Website-Link][im-web]](https://cloud.tencent.com/document/product/647/142547) [![Docs-Link][im-docs]](https://cloud.tencent.com/document/product/647/140385) 🔒
  - _12 月 21 日 TRTC 文档：`trtc-hy` 支持语义断句、边听边预推理、搜索和函数调用。MCP 服务由应用方提供，该 S2S 模式不含视频。_
- **[2026-12]** **Fish Audio Realtime1-Mini** - Realtime1-Mini Audio Reasoning and Tool Calling with Streaming Turn Detection. [![Code-GitHub][im-code]](https://github.com/fishaudio/fish-realtime) [![HF-Model][im-hf]](https://huggingface.co/fishaudio/realtime1-mini-thinker) [![Blog-Link][im-blog]](https://fish.audio/blog/fish-audio-realtime1-mini/) 🔓
  - _开放的 Thinker 直接读取音频，输出文本或工具调用。自部署需配合 ATD 和流式 TTS，托管语音系统则使用独立的 Live 3 模型。_
- **[2026-11]** **Resia Fullplex-1 / 1.1** - Resia Fullplex Voice Sessions with Asynchronous Delegation. [![Blog-Link][im-blog]](https://www.resia.ai/blog/fullplex-1) [![Docs-Link][im-docs]](https://docs.resia.ai/concepts/fullplex) 🔒
  - _Fullplex-1 于 11 月 19 日发布。两版均可委派给客户端代码或后台助手。1.1 通过独立 Jev 模型读取近期转写并决定轮次，必要时回退到 v1 控制器。_
- **[2026-11]** **MAI Realtime 1** - Microsoft MAI Realtime 1 Speech-to-Speech Model. [![Website-Link][im-web]](https://microsoft.ai/models/mai-realtime-1/) [![Blog-Link][im-blog]](https://microsoft.ai/news/introducing-mai-realtime-1/) 🔒
  - _快速对话系统处理附和与打断，按需调用更强的推理引擎。11 月 17 日公布，可通过 MAI Labs 或 Foundry 限量预览体验。_
- **[2026-11]** **Higgs Realtime Duplex** - Higgs Realtime Duplex: Face to Face, Working in the Background. [![Website-Link][im-web]](https://www.boson.ai/higgs-realtime-duplex) [![Blog-Link][im-blog]](https://www.boson.ai/blog/higgs-realtime-duplex) 📄
  - _技术预览，并非 1.5 API。前台按 160 ms 分块对齐语音和视觉事件，既能直接调用工具，也可选择将复杂请求委派给后台。_
- **[2026-11]** **Fish Audio Live 3** - Fish Audio Live 3 Full-Duplex Voice Interaction Layer. [![Website-Link][im-web]](https://docs.fish.audio/developer-guide/getting-started/changelog) [![Blog-Link][im-blog]](https://fish.audio/blog/introducing-live-3/) [![Docs-Link][im-docs]](https://docs.fish.audio/features/duplex-api) 🔒
  - _11 月 10 日发布，Duplex API 于 12 月 7 日正式可用。`live-3` 管理接话、发声与打断后播报进度的回传，应用端负责回复文本、对话策略和工具。_
- **[2026-10]** **Sesame Agents (Oct 2026)** - Sesame Agentic Voice Assistants with Updated Conversational Speech Model. [![Website-Link][im-web]](https://link.sesame.com/docs/) [![Blog-Link][im-blog]](https://www.sesame.com/journal/a-new-form-of-eyewear) [![Docs-Link][im-docs]](https://link.sesame.com/docs/changelog/) 🔒
  - _10 月的语音助手增加电脑操作与日历工具。11 月 14 日的 Sesame Link v0.1.43 实验性支持用语音跟进、打断与审批 Hermes 和 OpenCode 会话。_
- **[2026-10]** **Rime Prism** - Rime Prism Speech-to-Speech Model with Editable Intermediate Text. [![Blog-Link][im-blog]](https://www.rime.ai/resources/prism-first-speech-to-speech-for-enterprise) [![Docs-Link][im-docs]](https://docs.rime.ai/docs/changelog) 🔒
  - _工具调用可与说话并行。发声前保留可检查的中间文本，应用可在播报前审核或改写即将说出的内容。_
- **[2026-10]** **Phonic-1 / 1.1** - Phonic Speech-to-Speech Agents with Early Tool Execution. [![Website-Link][im-web]](https://phonic.ai/blog/phonic-1) [![Blog-Link][im-blog]](https://phonic.ai/blog/phonic-1-1) 🔒
  - _10 月 29 日发布的 Phonic-1 可在用户说完前发起工具调用。11 月 23 日的 1.1 更新针对犹豫停顿和背景人声改进接话。_
- **[2026-10]** **Nova 2.5 Sonic** - Amazon Nova 2.5 Sonic. [![Website-Link][im-web]](https://aws.amazon.com/about-aws/whats-new/2026/10/amazon-nova-2.5-Sonic/) [![Docs-Link][im-docs]](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-nova-2-5-sonic.html) 🔒
  - _`amazon.nova-2-5-sonic` 通过 Bedrock 双向流式接口提供可配置的打断控制。工具可在后台异步执行，对话仍可继续。_
- **[2026-10]** **MAI-Voice-2.1** - Microsoft MAI-Voice-2.1 and MAI-Voice-2.1-Flash. [![Blog-Link][im-blog]](https://microsoft.ai/news/our-first-streaming-transcription-model/) [![Docs-Link][im-docs]](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/mai-voices) 🔒
  - _两款模型均支持 23 种语言，即时声音克隆需获准使用。Flash 可通过 Azure Speech 和 Voice Live 接入，微软称其生成 45 秒音频的延迟为 150 毫秒。_
- **[2026-10]** **MAI-Transcribe-2-Streaming** - Microsoft MAI-Transcribe-2-Streaming. [![Blog-Link][im-blog]](https://microsoft.ai/news/our-first-streaming-transcription-model/) [![Docs-Link][im-docs]](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/mai-transcribe-2-streaming) 🔒
  - _Azure 公开预览版，支持 60 种语言的流式转写。微软在 10 月 1 日发布时称，首个中间转写结果的延迟略高于 100 毫秒。_
- [⭐️] **[2026-10]** **Grok Voice 3.0** - xAI Grok Voice 3.0. [![Website-Link][im-web]](https://docs.grok.com/developers/release-notes) [![Blog-Link][im-blog]](https://grok.com/news/grok-voice-3) [![Docs-Link][im-docs]](https://docs.grok.com/developers/model-capabilities/audio/speech-to-speech) 🔒
  - _复现实验请固定 `grok-voice-3.0`。`grok-voice-latest` 目前指向该版本；`grok-voice-2.0` 标为弃用，并非已停服。_
- **[2026-10]** **Eleven Realtime v1 Mini / Max** - ElevenLabs Realtime Speech-to-Speech Models. [![Blog-Link][im-blog]](https://elevenlabs.io/blog/realtime) [![Docs-Link][im-docs]](https://elevenlabs.io/docs/changelog/2026/11/2) 🔒
  - _一个模型 ID 封装调优后的 ASR、轮次控制、LLM 和 TTS 级联。11 月 2 日向所有工作区开放，可用 ElevenAgents 或兼容 Realtime 的 WebSocket。_
- **[2026-10]** **Deepgram Think-Live** - Deepgram Voice Agent with Parallel Conversation and Reasoning Models. [![Blog-Link][im-blog]](https://deepgram.com/blog/voice-agents-that-keep-the-thread) [![Docs-Link][im-docs]](https://developers.deepgram.com/docs/voice-agent-think-live) 🔒
  - _在 STT–LLM–TTS 级联中，`think_live` 负责附和、静默处理与等待时的短句，`think` 同时负责推理与函数调用。_
- **[2026-09]** **StepAudio 3 Realtime** - StepAudio 3 Realtime Technical Report. [![arXiv-2609.14005](https://img.shields.io/badge/arXiv--2609.14005-b31b1b.svg)](https://arxiv.org/abs/2609.14005) [![Website-Link][im-web]](https://platform.stepfun.ai/docs/en/announcements/stepaudio-3-release) [![Blog-Link][im-blog]](https://static.stepfun.com/blog/stepaudio3/realtime/) [![Docs-Link][im-docs]](https://platform.stepfun.ai/docs/en/guides/models/stepaudio-3-realtime) 🔒
  - _双路语音、边说边推理与异步任务执行。`stepaudio-3-realtime` 于 2026-12-18 正式上线，`-preview` 旧 ID 计划于 2026-12-31（UTC+8）停用。_
- **[2026-09]** **NemotronLabs VoiceChat 11B** - NemotronLabs VoiceChat: An Open Full-duplex Speech-to-Speech Model with Tool Calling Capabilities. [![arXiv-2609.21967](https://img.shields.io/badge/arXiv--2609.21967-b31b1b.svg)](https://arxiv.org/abs/2609.21967) [![Code-GitHub][im-code]](https://github.com/NVIDIA-NeMo/Speech/tree/nemotron-labs-voicechat) [![HF-Model][im-hf]](https://huggingface.co/nvidia/NVIDIA-NemotronLabs-VoiceChat-11B) 🔓
  - _流式编码器连接并行的助手文本头与函数调用头；辅助 RNN-T 转写用户语音，流式 TTS 合成回复。_
- **[2026-08]** **JoyAI-Talker** - JoyAI-Talker: Full-Duplex Speech Interactive Large Model Built for Empathetic Voice Agents. [![arXiv-2608.01119](https://img.shields.io/badge/arXiv--2608.01119-b31b1b.svg)](https://arxiv.org/abs/2608.01119) [![Website-Link][im-web]](https://research.joyai.com/joyai-talker) 📄
  - _Joy-Duplex 用交互状态 token 控制轮次，Thinker 和 Talker 分别处理语义与表达性语音。该模型与 JoyAI-VL-Interaction 权重不同。_
- **[2026-07]** **Grok Voice 2.0 (Think Fast)** - Grok Voice Reasoning While Speaking. [![Blog-Link][im-blog]](https://spacexsi.com/news/grok-voice-think-fast-2) [![Docs-Link][im-docs]](https://docs.grok.com/developers/release-notes) 🔒
  - _7 月 29 日公告描述了边说边推理和提前调用工具的行为，未披露独立后台推理器。2.0 于 10 月 14 日宣布弃用。_
- **[2026-05]** **TML-Interaction-Small** - Interaction Models: A Scalable Approach to Human-AI Collaboration. [![Blog-Link][im-blog]](https://thinkingmachines.ai/blog/interaction-models/) 🔒
  - _5 月 11 日的研究预览介绍了时间对齐的微轮次和后台推理模型。区别于 12 月的 Inkling Interaction。_
- [⭐️] **[2026-04]** **MiniCPM-o 4.5** - MiniCPM-o 4.5: Towards Real-Time Full-Duplex Omni-Modal Interaction. [![arXiv-2604.27393](https://img.shields.io/badge/arXiv--2604.27393-b31b1b.svg)](https://arxiv.org/abs/2604.27393) [![Code-GitHub][im-code]](https://github.com/OpenBMB/MiniCPM-o) [![HF-Model][im-hf]](https://huggingface.co/openbmb/MiniCPM-o-4_5) 🔓
  - _9B Omni 模型，端侧时分复用音视频与输出流。_
- **[2026-02]** **Voxtral Realtime** - Mistral Voxtral Realtime streaming speech recognition. [![HF-Model][im-hf]](https://huggingface.co/mistralai/Voxtral-Mini-4B-Realtime-2602) [![Blog-Link][im-blog]](https://mistral.ai/news/voxtral-transcribe-2) 🔓
  - _2026 年 2 月 4 日发布的 4B 流式转写模型，支持调节延迟；区别于批量转写型号 Voxtral Mini Transcribe V2。_
- [⭐️] **[2026-02]** **PersonaPlex** - PersonaPlex: Voice and Role Control for Full Duplex Conversational Speech Models. [![arXiv-2602.06053](https://img.shields.io/badge/arXiv--2602.06053-b31b1b.svg)](https://arxiv.org/abs/2602.06053) [![Website-Link][im-web]](https://research.nvidia.com/labs/adlr/personaplex/) [![Code-GitHub][im-code]](https://github.com/NVIDIA/personaplex) [![HF-Model][im-hf]](https://huggingface.co/nvidia/personaplex-7b-v1) 🧩
  - _Moshi 式双通道对话，文本提示控制角色，音频提示指定音色。代码公开，获取 Hugging Face 权重需登录并接受 NVIDIA Open Model License。_
- **[2026-01]** **LFM2.5-Audio** - Liquid LFM2.5-Audio model. [![Code-GitHub][im-code]](https://github.com/Liquid4All/liquid-audio) [![HF-Model][im-hf]](https://huggingface.co/LiquidAI/LFM2.5-Audio-1.5B) [![Blog-Link][im-blog]](https://www.liquid.ai/blog/introducing-lfm2-5-the-next-generation-of-on-device-ai) 🔓
  - _2026 年 1 月 5 日发布。LFM2.5-Audio-1.5B 在对话中交错生成文本与语音，识别和合成则采用顺序生成。_
- **[2025-12]** **Nova 2 Sonic** - Amazon Nova 2 Sonic: Bidirectional Speech with Async Tools. [![Website-Link][im-web]](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-nova-2-sonic.html) [![Docs-Link][im-docs]](https://docs.aws.amazon.com/nova/latest/nova2-userguide/sonic-async-tools.html) 🔒
  - _用户改口不会自动取消未完成的工具调用。结果仍送回模型，由模型判断是否继续采用。Bedrock 仍将该版本列为可用。_
- **[2025-12]** **Grok Voice Agent / grok-voice-latest** - Grok Voice Agent / grok-voice-latest. [![Docs-Link][im-docs]](https://docs.grok.com/developers/model-capabilities/audio/speech-to-speech) 🔒
  - _latest 是可变别名，现指向 grok-voice-3.0；grok-voice-2.0 已弃用。未找到对应开放语音权重，不可套用 Grok 文本模型历史开放状态。_
- **[2025-11]** **ERNIE 5.0** - Baidu ERNIE 5.0 multimodal / voice capabilities. [![Blog-Link][im-blog]](https://ernie.baidu.com/research/posts/ernie5.0/) [![Docs-Link][im-docs]](https://cloud.baidu.com/doc/qianfan/s/Kmh4stnjp) 🔒
  - _百度报告了统一模型的音频理解和语音合成能力。千帆 11 月 13 日上线的预览版列出的是文本生成和视觉理解，并非实时语音对话。_
- **[2025-07]** **Hume EVI 3 / 4 mini** - Hume Empathic Voice Interface 3 and 4 mini APIs. [![Blog-Link][im-blog]](https://www.hume.ai/blog/announcing-evi-3-api) [![Docs-Link][im-docs]](https://dev.hume.ai/home/support/retired-voice-apis) 🔒
  - _已停服：2026-11-13 起，托管的 EVI 3、EVI 4 mini 与 Octave TTS API 均已对新老接入方停止服务。_
- **[2025-06]** **TalkingMachines** - TalkingMachines: Real-Time Audio-Driven FaceTime-Style Video via Autoregressive Diffusion Models. [![arXiv-2506.03099](https://img.shields.io/badge/arXiv--2506.03099-b31b1b.svg)](https://arxiv.org/abs/2506.03099) [![Blog-Link][im-blog]](https://blog.character.ai/character-ais-real-time-video-breakthrough/) 📄
  - _研究演示使用独立音频大模型生成的语音驱动虚拟角色视频流。Character.AI 明确说明这是研究成果，并非产品发布。_
- **[2025-06]** **Cartesia Line** - Cartesia Line Voice Agent SDK. [![Code-GitHub][im-code]](https://github.com/cartesia-ai/line) [![Docs-Link][im-docs]](https://docs.cartesia.ai/line/sdk/overview) 🧩
  - _SDK：后台工具在语音打断后仍可继续。_
- **[2025-06]** **Apple Live Translation** - Apple Intelligence Live Translation in Phone, FaceTime and Messages. [![Website-Link][im-web]](https://www.apple.com/newsroom/2025/06/apple-intelligence-gets-even-more-powerful-with-new-capabilities-across-apple-devices/) 🔒
  - _2025 年 6 月 9 日公布。端侧模型在电话中朗读译文，在 FaceTime 中显示翻译字幕，在信息中翻译文字。_
- **[2025-05]** **Unmute** - Kyutai Unmute: Low-Latency Modular Speech Interaction Stack. [![Website-Link][im-web]](https://kyutai.org/unmute/) [![Code-GitHub][im-code]](https://github.com/kyutai-labs/unmute) [![Blog-Link][im-blog]](https://kyutai.org/blog/2025-07-03-tts-unmute-open-source/) 🧩
  - _流式语音识别判断用户何时交出话轮，文本大模型尚未生成完回复时即可开始语音合成。2025 年 5 月 22 日公布，7 月 3 日开放代码。_
- **[2025-05]** **Claude Voice Mode** - Anthropic Claude voice mode. [![Docs-Link][im-docs]](https://support.claude.com/en/articles/11101966-using-voice-mode-on-claude-mobile-apps) 🔒
  - _Claude 应用语音模式；级联 vs 原生双工细节未完全公开。_
- **[2025-04]** **Nova Sonic** - Introducing Amazon Nova Sonic: Human-like voice conversations for generative AI applications. [![Website-Link][im-web]](https://docs.aws.amazon.com/bedrock/latest/userguide/model-lifecycle-legacy.html) [![Blog-Link][im-blog]](https://aws.amazon.com/blogs/aws/introducing-amazon-nova-sonic-human-like-voice-conversations-for-generative-ai-applications/) 🔒
  - _初代 `amazon.nova-sonic-v1:0` 已于 2026-09-14 退役。该日期不适用于 Nova 2 或 2.5 Sonic。_
- **[2025-03]** **Baidu Speech LLM** - Baidu Qianfan / speech LLM realtime offerings. [![Website-Link][im-web]](https://ai.baidu.com/tech/speech/chatbot) [![Docs-Link][im-docs]](https://ai.baidu.com/ai-doc/SPEECH/nmcytnwei) 🔒
  - _百度云语音大模型/实时语音产品。_
- **[2025-02]** **Sesame Maya / Miles** - Sesame conversational voice personas Maya and Miles. [![Website-Link][im-web]](https://www.sesame.com/faq) [![Blog-Link][im-blog]](https://www.sesame.com/journal/crossing-the-uncanny-valley-of-voice) 🔒
  - _展示 Sesame 对话语音技术的产品人设。_
- [⭐️] **[2025-02]** **Hibiki** - High-Fidelity Simultaneous Speech-To-Speech Translation. [![arXiv-2502.03382](https://img.shields.io/badge/arXiv--2502.03382-b31b1b.svg)](https://arxiv.org/abs/2502.03382) [![Code-GitHub][im-code]](https://github.com/kyutai-labs/hibiki) [![HF-Model][im-hf]](https://huggingface.co/kyutai/hibiki-2b-pytorch-bf16) [![Blog-Link][im-blog]](https://kyutai.org/blog/2025-02-10-hibiki/) 🔓
  - _在接收法语语音的同时，通过并行的输出流生成英语语音和对应文本。_
- **[2025-02]** **Baichuan-Audio** - Baichuan-Audio: A Unified Framework for End-to-End Speech Interaction. [![arXiv-2502.17239](https://img.shields.io/badge/arXiv--2502.17239-b31b1b.svg)](https://arxiv.org/abs/2502.17239) [![Code-GitHub][im-code]](https://github.com/baichuan-inc/Baichuan-Audio) [![HF-Model][im-hf]](https://huggingface.co/baichuan-inc/Baichuan-Audio-Instruct) 🔓
  - _交错生成对齐的文本与音频 token，采用独立的音频预测头和流匹配解码器。_
- **[2025-01]** **GLM-Realtime** - Zhipu GLM-Realtime audiovisual API. [![Docs-Link][im-docs]](https://docs.bigmodel.cn/cn/guide/models/sound-and-video/glm-realtime) 🔒
  - _WebSocket 接口接收音频和视频帧，支持函数调用及服务端或客户端 VAD。仅凭可打断不能认定原生语音全双工。_
- **[2024-11]** **ElevenAgents** - ElevenLabs conversational / agent platform. [![Docs-Link][im-docs]](https://elevenlabs.io/docs/eleven-agents/overview) 🔒
  - _ElevenLabs 对话式语音 Agent 平台。_
- **[2024-10]** **GLM-4-Voice** - GLM-4-Voice: Towards Intelligent and Human-Like End-to-End Spoken Chatbot. [![arXiv-2412.02612](https://img.shields.io/badge/arXiv--2412.02612-b31b1b.svg)](https://arxiv.org/abs/2412.02612) [![Code-GitHub][im-code]](https://github.com/zai-org/GLM-4-Voice) [![HF-Model][im-hf]](https://huggingface.co/zai-org/glm-4-voice-9b) 🔓
  - _9B 对话模型交错生成回复的文本和语音 token，再由独立的流式解码器合成音频。_
- [⭐️] **[2024-09] [ICLR'25]** **Moshi** - Moshi: a speech-text foundation model for real-time dialogue. [![arXiv-2410.00037](https://img.shields.io/badge/arXiv--2410.00037-b31b1b.svg)](https://arxiv.org/abs/2410.00037) [![Website-Link][im-web]](https://moshi-chat.kyutai.org/) [![Code-GitHub][im-code]](https://github.com/kyutai-labs/moshi) [![HF-Model][im-hf]](https://huggingface.co/kyutai/moshiko-pytorch-bf16) [![Blog-Link][im-blog]](https://kyutai.org/blog/2024-09-18-moshi-release/) 🔓
  - _分层 RQ-Transformer 并行用户/系统音频流，原生全双工；以 Moshiko（男声）与 Moshika（女声）两个权重发布。_
- **[2024-09]** **Meta AI Voice** - Meta AI voice / conversational speech features. [![Website-Link][im-web]](https://about.fb.com/news/2024/09/metas-ai-product-news-connect/) [![Blog-Link][im-blog]](https://about.fb.com/news/2024/09/ray-ban-meta-glasses-new-ai-features-and-partner-integrations/) 🔒
  - _Meta AI 助手在多应用/设备上的语音体验。_
- **[2024-09]** **Deepgram Voice Agent** - Deepgram Voice Agent API. [![Website-Link][im-web]](https://deepgram.com/blog/voice-agent-api-generally-available) [![Blog-Link][im-blog]](https://deepgram.com/blog/introducing-ai-voice-agent-api) [![Docs-Link][im-docs]](https://developers.deepgram.com/docs/voice-agent-llm-models) 🔒
  - _2024 年 9 月 19 日开放抢先体验，2025 年 6 月 16 日正式可用。STT–LLM–TTS 流水线支持托管大模型或自定义推理端点。_
- **[2024-08]** **iFlytek SparkOS** - iFlytek SparkOS voice agent OS / runtime. [![Website-Link][im-web]](https://www.xfyun.cn/solutions/sparkos_interactive) [![Docs-Link][im-docs]](https://www.xfyun.cn/doc/spark/sparkos_interactive.html) 🔒
  - _科大讯飞星火方向的语音 OS / Agent 运行时。_
- **[2024-07]** **SenseNova 5o / V6 Omni** - SenseTime SenseNova omni realtime models. [![Website-Link][im-web]](https://www.sensetime.com/cn/news/51169319) 🔒
  - _商汤 SenseNova Omni/实时产品线（5o / V6 命名）。_
- **[2024-06]** **Ultravox** - Ultravox speech-aware LLM (understanding). [![Code-GitHub][im-code]](https://github.com/fixie-ai/ultravox) [![HF-Model][im-hf]](https://huggingface.co/fixie-ai/ultravox-v0_2) 🔓
  - _语音→文本 LLM，常外接 TTS。_

<a id="benchmarks"></a>
## 📊 评测基准

按交互层组织的评测基准。务必核对评测使用真人录音、TTS、半双工 S2T，还是真正的全双工流式设置。

<a id="bench-timing"></a>
### 时机与发言权

- **[2026-12]** **AV-DuplexBench** - AV-DuplexBench: Benchmarking Interaction Dynamics in Full-Duplex Audio-Visual Dialogue. [![arXiv-2612.11004](https://img.shields.io/badge/arXiv--2612.11004-b31b1b.svg)](https://arxiv.org/abs/2612.11004) [![Website-Link][im-web]](https://seerray-lab.github.io/AV-DuplexBench/) [![Code-GitHub][im-code]](https://github.com/SeerRay-Lab/AV-DuplexBench) [![Data-Link][im-data]](https://huggingface.co/datasets/SeerRay-Lab/AV_DuplexBench) 🧩
  - _回放 845 段叠加合成用户语音的视听片段。九项任务配对考察应当改变与应当维持行为的线索，覆盖助手发言和静默两种状态。_
- **[2026-10]** **People Conversation Bench** - People Making Conversation: Evaluating How Naturally Speech Models Converse. [![arXiv-2610.12802](https://img.shields.io/badge/arXiv--2610.12802-b31b1b.svg)](https://arxiv.org/abs/2610.12802) [![Code-GitHub][im-code]](https://github.com/People-Make-Things/people-conversation-bench) 🧩
  - _在 Seamless Interaction 的 176 段对话中，对照真人行为评估实时系统在 427 次停顿和 482 个话轮末的表现。已公开标注、评测代码与输出。_
- **[2026-10]** **DyaFDB** - Conversation Is a Two-Body Problem: Dyadic Evaluation of Full-Duplex Dialogue Models. [![arXiv-2610.08125](https://img.shields.io/badge/arXiv--2610.08125-b31b1b.svg)](https://arxiv.org/abs/2610.08125) [![Website-Link][im-web]](https://dyafdb.github.io/) [![Code-GitHub][im-code]](https://github.com/sungnyun/dyafdb) 🧩
  - _两个全双工模型在给定角色下直接对话，双方均接受评分。主实验在 140 个场景中记录了 7,560 段对话。_
- **[2026-10]** **DuplexAct** - DuplexAct: How Interactive Are Frontier Full-Duplex Spoken Language Models? [![arXiv-2610.17738](https://img.shields.io/badge/arXiv--2610.17738-b31b1b.svg)](https://arxiv.org/abs/2610.17738) [![Data-Link][im-data]](https://huggingface.co/datasets/LincolnD/DuplexAct) 🧩
  - _4,691 个案例覆盖八类交互动作。受限发布中含 3,456 条音频及其余 1,235 条的重建脚本，重建需另获 CANDOR 许可。与 DuplexAct-Bench 是不同工作。_
- **[2026-09]** **TACT** - Neither Silence nor Overlap Is Failure: Intent-Conditioned Evaluation of Turn-Taking in Full-Duplex Spoken Dialogue Models. [![arXiv-2609.27372](https://img.shields.io/badge/arXiv--2609.27372-b31b1b.svg)](https://arxiv.org/abs/2609.27372) 📄
  - _在 9,728 个片段中依据说话意图评估回复时机，允许符合语境的静默或提前接话。_
- **[2026-09]** **DuplexAct-Bench** - DuplexAct-Bench: Broadening Full-Duplex Speech Evaluation toward Proactive Interaction across Diverse Behavioral Requirements. [![arXiv-2609.39446](https://img.shields.io/badge/arXiv--2609.39446-b31b1b.svg)](https://arxiv.org/abs/2609.39446) [![Code-GitHub][im-code]](https://github.com/Alita-xky/DuplexAct-Bench) [![Data-Link][im-data]](https://huggingface.co/datasets/KeyueXing/DuplexAct-Bench) 🧩
  - _双语流式主动交互评测。12 月公开了论文 1,290 个试例中的 1,240 个，不含 50 个中文附和试例。与 DuplexAct 是不同工作。_
- **[2026-09]** **DSB-IFEval** - DuplexSpeechBench-IFEval: Evaluating Implicit Instruction Following in Full-Duplex Voice Agents. [![arXiv-2609.03423](https://img.shields.io/badge/arXiv--2609.03423-b31b1b.svg)](https://arxiv.org/abs/2609.03423) [![Data-Link][im-data]](https://huggingface.co/datasets/puneetUMD/DSB-IFEval) 🧩
  - _基于 240 段语音交互构造 1,038 个案例，评测智能体能否推断并执行角色隐含的接话要求。_
- **[2026-08]** **TurnBench** - TurnBench: A Multi-Domain Benchmark for Turn-Taking Dynamics in Spoken Dialogue. [![arXiv-2608.25218](https://img.shields.io/badge/arXiv--2608.25218-b31b1b.svg)](https://arxiv.org/abs/2608.25218) [![Website-Link][im-web]](https://turnbench.sesame.com/#scoring-notice) [![Code-GitHub][im-code]](https://github.com/SesameAILabs/turnbench) [![HF-Dataset][im-dataset]](https://huggingface.co/datasets/mundo-ai/turn-benchmark-test) [![Blog-Link][im-blog]](https://www.sesame.com/journal/turnbench) [![Data-Link][im-data]](https://huggingface.co/datasets/mundo-ai/turn-benchmark-dev) 🧩
  - _约 30 小时棚录双通道对话，下载需接受访问条件。12 月的 v2 在说话人停下或听者开口后 200 ms 的隐藏决策点按 AUC 排名，不可直接对比 v1 的事件召回率。_
- **[2026-04]** **HumDial-FDBench** - Full-Duplex Interaction in Spoken Dialogue Systems: A Comprehensive Study from the ICASSP 2026 HumDial Challenge. [![arXiv-2604.21406](https://img.shields.io/badge/arXiv--2604.21406-b31b1b.svg)](https://arxiv.org/abs/2604.21406) [![Data-Link][im-data]](https://huggingface.co/datasets/ASLP-lab/HumDial-FDBench) 🧩
  - _ICASSP 2026 HumDial 全双工赛道采用真人双通道录音，在八种场景下评测打断与拒识。_
- **[2025-11] [Findings of ACL 2026]** **MTR-DuplexBench** - MTR-DuplexBench: Towards a Comprehensive Evaluation of Multi-Round Conversations for Full-Duplex Speech Language Models. [![arXiv-2511.10262](https://img.shields.io/badge/arXiv--2511.10262-b31b1b.svg)](https://arxiv.org/abs/2511.10262) [![HF-Dataset][im-dataset]](https://huggingface.co/datasets/betterup/candor-mtr-duplexbench) [![Data-Link][im-data]](https://huggingface.co/datasets/Jeff0918/MTR-DuplexBench) 🧩
  - _多轮评测交互行为、指令遵循、安全性与对话质量。对话质量部分的 CANDOR 录音需单独申请。_
- **[2025-10]** **Full-Duplex-Bench v2** - Full-Duplex-Bench-v2: A Multi-Turn Evaluation Framework for Duplex Dialogue Systems with an Automated Examiner. [![arXiv-2510.07838](https://img.shields.io/badge/arXiv--2510.07838-b31b1b.svg)](https://arxiv.org/abs/2510.07838) [![Code-GitHub][im-code]](https://github.com/DanielLin94144/Full-Duplex-Bench) 🧩
  - _实时 WebRTC/WebSocket 编排，AI 考官对考生的多轮评测。_
- **[2025-09]** **Game-Time** - Game-Time: Evaluating Temporal Dynamics in Spoken Language Models. [![arXiv-2509.26388](https://img.shields.io/badge/arXiv--2509.26388-b31b1b.svg)](https://arxiv.org/abs/2509.26388) [![Data-Link][im-data]](https://huggingface.co/datasets/gametime-benchmark/gametime) 🧩
  - _对比普通语音指令遵循与需要跟随节拍、同步发声的任务。_
- **[2025-09]** **FLEXI** - FLEXI: Benchmarking Full-duplex Human-LLM Speech Interaction. [![arXiv-2509.22243](https://img.shields.io/badge/arXiv--2509.22243-b31b1b.svg)](https://arxiv.org/abs/2509.22243) [![Code-GitHub][im-code]](https://github.com/ChristineCHEN274/FLEXI) [![Data-Link][im-data]](https://huggingface.co/datasets/qibai/FLEXI) 🧩
  - _通过六种模拟语音场景评测时延和回复质量，包括模型能否在紧急情况下主动打断。_
- **[2025-09]** **Easy Turn Testset** - Easy Turn: Integrating Acoustic and Linguistic Modalities for Robust Turn-Taking in Full-Duplex Spoken Dialogue Systems. [![arXiv-2509.23938](https://img.shields.io/badge/arXiv--2509.23938-b31b1b.svg)](https://arxiv.org/abs/2509.23938) [![Code-GitHub][im-code]](https://github.com/ASLP-lab/Easy-Turn) [![Data-Link][im-data]](https://huggingface.co/datasets/ASLP-lab/Easy-Turn-Testset) 🧩
  - _800 条人工标注样本，真人录音与合成语音各半，覆盖完整、未完、附和与等待四种状态。_
- **[2025-07]** **Full-Duplex-Bench v1.5** - Full-Duplex-Bench v1.5: Evaluating Overlap Handling for Full-Duplex Speech Models. [![arXiv-2507.23159](https://img.shields.io/badge/arXiv--2507.23159-b31b1b.svg)](https://arxiv.org/abs/2507.23159) [![Code-GitHub][im-code]](https://github.com/DanielLin94144/Full-Duplex-Bench) 🧩
  - _增加重叠处理指标（停说/响应时延、RESPOND/RESUME）。_
- **[2025-07]** **FD-Bench** - FD-Bench: A Full-Duplex Benchmarking Pipeline Designed for Full Duplex Spoken Dialogue Systems. [![arXiv-2507.19040](https://img.shields.io/badge/arXiv--2507.19040-b31b1b.svg)](https://arxiv.org/abs/2507.19040) [![Code-GitHub][im-code]](https://github.com/pengyizhou/FD-Bench) [![HF-Dataset][im-dataset]](https://huggingface.co/datasets/pengyizhou/FD-Bench-Audio-Output) [![Data-Link][im-data]](https://huggingface.co/datasets/pengyizhou/FD-Bench-Audio-Input) 🧩
  - _通过 293 段含 1,200 次打断的模拟对话评测打断处理、时延与抗噪能力。_
- **[2025-03]** **Talking Turns** - Talking Turns: Benchmarking Audio Foundation Models on Turn-Taking Dynamics. [![arXiv-2503.01174](https://img.shields.io/badge/arXiv--2503.01174-b31b1b.svg)](https://arxiv.org/abs/2503.01174) 📄
  - _利用 Switchboard 样本及在真人对话上训练的评判模型，考察模型理解、预测与执行话轮转换的能力。_
- [⭐️] **[2025-03]** **Full-Duplex-Bench v1** - Full-Duplex-Bench: A Benchmark to Evaluate Full-duplex Spoken Dialogue Models on Turn-taking Capabilities. [![arXiv-2503.04721](https://img.shields.io/badge/arXiv--2503.04721-b31b1b.svg)](https://arxiv.org/abs/2503.04721) [![Code-GitHub][im-code]](https://github.com/DanielLin94144/Full-Duplex-Bench) [![Data-Link][im-data]](https://huggingface.co/datasets/betterup/candor-full-duplex-bench) 🧩
  - _离线评测停顿、附和、接话与打断。下载所链接的 CANDOR 子集需接受许可条款。_

<a id="bench-state"></a>
### 状态更新与恢复

- **[2026-12]** **SHINE / Talk2Switch** - Speak, Plan, Switch: A Benchmark and Interactive Agent Harness for Acting on Evolving User Intent. [![arXiv-2612.37610](https://img.shields.io/badge/arXiv--2612.37610-b31b1b.svg)](https://arxiv.org/abs/2612.37610) [![Website-Link][im-web]](https://geyi-fan.github.io/Talk2Switch/) 📄
  - _用户口头改动要求后，带版本的任务管理器拒绝过期计划。Talk2Switch 测试机器人能否从先前动作留下的物理状态切换目标，无需重置环境。_
- **[2026-12]** **DuplexCUA-Bench** - DuplexCUA-Bench: Benchmarking Full-Duplex Voice Agents for Computer Use. [![arXiv-2612.32416](https://img.shields.io/badge/arXiv--2612.32416-b31b1b.svg)](https://arxiv.org/abs/2612.32416) [![Website-Link][im-web]](https://lab.cybopal.com/full-duplex-cua-bench) [![Code-GitHub][im-code]](https://github.com/cybopal/full-duplex-cua-bench) [![Data-Link][im-data]](https://huggingface.co/datasets/cybopal/full-duplex-cua-bench) 🧩
  - _将真人录音及合成语音与 15 个 Web 和 14 个 macOS 应用中的 GUI 操作对齐，检查改目标、旁人说话或要求停止后的应用状态。数据需接受访问条件。_
- **[2026-12]** **Cekura Bench** - Cekura Bench: Benchmarking Realtime Voice Agents Under Cue-Anchored Perturbations. [![arXiv-2612.12131](https://img.shields.io/badge/arXiv--2612.12131-b31b1b.svg)](https://arxiv.org/abs/2612.12131) [![Code-GitHub][im-code]](https://github.com/cekura-ai/cekura-bench) [![Data-Link][im-data]](https://huggingface.co/datasets/cekura/s2s-agent-bench) 🧩
  - _82 个实时通话场景中，合成用户按对话线索而非固定时间点引入停顿、噪声和打断。模拟工具后端可精确核对参数。_
- **[2026-12]** **AsyncVoiceBench** - Streaming Speech Evaluation for Concurrent Dialogue and Background Tasks. [![Website-Link][im-web]](https://hengtaowu.github.io/xlive/) [![Code-GitHub][im-code]](https://github.com/HengtaoWu/xlive) [![Data-Link][im-data]](https://huggingface.co/datasets/HengtaoWu/AsyncVoiceBench) 🧩
  - _X-Live 配套的 100 个英文场景使用 456 条录音。任务可能乱序完成或在用户说话时返回，考察追问、选择性取消与延后播报。_
- **[2026-11]** **Joi-Bench-Task** - Joi-Bench-Task: Benchmarking Task Coordination in Full-duplex Voice Agents through Interactive Simulation. [![arXiv-2611.12118](https://img.shields.io/badge/arXiv--2611.12118-b31b1b.svg)](https://arxiv.org/abs/2611.12118) 📄
  - _60 个场景下的 140 个案例检查用户变更请求后智能体能否保留其余任务，以及被打断后能否补报未说完的结果。_
- **[2026-10]** **DuplexLedger** - DuplexLedger: Benchmarking Transactional Memory in Full-Duplex Speech Agents. [![arXiv-2610.27581](https://img.shields.io/badge/arXiv--2610.27581-b31b1b.svg)](https://arxiv.org/abs/2610.27581) [![Code-GitHub][im-code]](https://github.com/lyx-researcher/DuplexLedger) [![Data-Link][im-data]](https://huggingface.co/datasets/dontdef/DuplexLedger) 🧩
  - _在 1,094 段中英合成会话中，检查打断、附和及旁人交谈时哪些事实应写入、更新、忽略或保留。_
- **[2026-06]** **IHBench** - IHBench: Evaluating Post-Interruption Recovery in Voice Agents with Structured Workflows. [![arXiv-2606.19595](https://img.shields.io/badge/arXiv--2606.19595-b31b1b.svg)](https://arxiv.org/abs/2606.19595) [![Data-Link][im-data]](https://huggingface.co/datasets/bosonai/IHBench) 🧩
  - _检查智能体能否回应打断并从正确步骤继续，避免重复用户已听到的信息。_
- **[2026-04]** **FDB-v3** - Full-Duplex-Bench-v3: Benchmarking Tool Use for Full-Duplex Voice Agents Under Real-World Disfluency. [![arXiv-2604.04847](https://img.shields.io/badge/arXiv--2604.04847-b31b1b.svg)](https://arxiv.org/abs/2604.04847) [![Website-Link][im-web]](https://daniellin94144.github.io/FDB-v3-demo/) [![Code-GitHub][im-code]](https://github.com/DanielLin94144/Full-Duplex-Bench) 🧩
  - _100 个真人录音场景评测不流利语音下的工具调用，其中 21 个场景要求智能体根据用户话语中的自我修正更新工具参数。_
- **[2026-04]** **EchoChain** - EchoChain: A Full-Duplex Benchmark for State-Update Reasoning Under Interruptions. [![arXiv-2604.16456](https://img.shields.io/badge/arXiv--2604.16456-b31b1b.svg)](https://arxiv.org/abs/2604.16456) [![Website-Link][im-web]](https://labelbox.com/leaderboards/echochain/) 📄
  - _在助手开始回复后按固定时差插入打断，检查它能否更新任务状态并保留原始目标。_
- **[2025-12]** **Audio MultiChallenge** - Audio MultiChallenge: A Multi-Turn Evaluation of Spoken Dialogue Systems on Natural Human Interaction. [![arXiv-2512.14865](https://img.shields.io/badge/arXiv--2512.14865-b31b1b.svg)](https://arxiv.org/abs/2512.14865) [![Data-Link][im-data]](https://huggingface.co/datasets/ScaleAI/audiomc) 🧩
  - _对 452 段多轮对话的最终回复按 1,712 条细则评分，考察记忆、指令保持、前后一致性与口头修正。_

<a id="bench-multiparty"></a>
### 多方

- **[2026-12] [NeurIPS 2026]** **SitCom** - SitCom: Scaling Egocentric Multi-Party Spoken Dialogue for Situated Communication Assistance. [![arXiv-2612.11378](https://img.shields.io/badge/arXiv--2612.11378-b31b1b.svg)](https://arxiv.org/abs/2612.11378) [![Website-Link][im-web]](https://hs-yn.github.io/SitCom/) [![Code-GitHub][im-code]](https://github.com/HS-YN/SitCom) [![Data-Link][im-data]](https://huggingface.co/datasets/yhytoto12/SitCom-Bench) 🧩
  - _15,816 小时空间渲染合成对话配合 144 小时真实录音。SitCom-Bench 含 4,173 道人工核验问题，其中部分仅基于提问前已发生的对话作答。_
- **[2026-11]** **μ-Bench** - μ-Bench: Benchmarking Multi-User Task Completion in Shared Interaction Voice Agents. [![arXiv-2611.34920](https://img.shields.io/badge/arXiv--2611.34920-b31b1b.svg)](https://arxiv.org/abs/2611.34920) [![Code-GitHub][im-code]](https://github.com/lqh1106/mu-bench) [![Data-Link][im-data]](https://huggingface.co/datasets/linqihao/mu-bench) 🧩
  - _多名模拟用户在同一全双工会话中动态回应。100 个场景各有八个变体，共 800 个基础案例，在有无工具两种设置下考察共同任务、各用户权限与隐私边界。_
- **[2026-10]** **SmoothConv / DuplexConv** - SmoothConv and DuplexConv: Complementary Mandarin Multi-Party Conversational Speech Corpora for Speech Interaction. [![arXiv-2610.11150](https://img.shields.io/badge/arXiv--2610.11150-b31b1b.svg)](https://arxiv.org/abs/2610.11150) [![Code-GitHub][im-code]](https://github.com/qualialabsAI/SmoothConv-DuplexConv) [![HF-Dataset][im-dataset]](https://huggingface.co/datasets/qualialabsAI/DuplexConv) [![Data-Link][im-data]](https://huggingface.co/datasets/qualialabsAI/SmoothConv) 🧩
  - _两至四人普通话对话，同步分轨录音。SmoothConv 含 100 小时人工核验标注，供评测使用；DuplexConv 含 2,000 小时自动标注语音，供训练使用。_
- **[2026-10]** **MultiPartyTurnBench** - MultiPartyTurnBench: Benchmarking Floor Control in Multi-Party Spoken Dialogue. [![arXiv-2610.20172](https://img.shields.io/badge/arXiv--2610.20172-b31b1b.svg)](https://arxiv.org/abs/2610.20172) [![Data-Link][im-data]](https://huggingface.co/datasets/puneetUMD/MultiPartyTurnBench) 🧩
  - _240 段 2–5 人分轨合成对话，评测停顿是否意味着话轮结束，以及打断是否真正取得话语权。下载需接受访问条件。_
- **[2026-09]** **MP-Bench** - MP-Bench: Evaluating Voice Agents as a Multiparty Conversation Participant. [![arXiv-2609.13076](https://img.shields.io/badge/arXiv--2609.13076-b31b1b.svg)](https://arxiv.org/abs/2609.13076) [![Code-GitHub][im-code]](https://github.com/atosystem/MP-Bench) 🧩
  - _927 项仅供评测的任务，考察在多人讨论或轮流游戏中能否分清谁说了什么、何时接话以及回复是否恰当。_
- **[2026-09]** **Duplex-MPE** - Duplex-MPE: Benchmarking Multi-Party Interaction in Full-Duplex Dialogue. [![arXiv-2609.31948](https://img.shields.io/badge/arXiv--2609.31948-b31b1b.svg)](https://arxiv.org/abs/2609.31948) [![Data-Link][im-data]](https://huggingface.co/datasets/ChengqianMa/Duplex-MPE) 🧩
  - _在三至四人参与的对话中评测全双工助手何时应回答、保持静默或停止说话。_

<a id="bench-content"></a>
### 口语内容质量

- **[2026-10]** **People Conversation Bench** - People Making Conversation: Evaluating How Naturally Speech Models Converse. [![arXiv-2610.12802](https://img.shields.io/badge/arXiv--2610.12802-b31b1b.svg)](https://arxiv.org/abs/2610.12802) [![Code-GitHub][im-code]](https://github.com/People-Make-Things/people-conversation-bench) 🧩
  - _在 Seamless Interaction 的 176 段对话中，对照真人行为评估实时系统在 427 次停顿和 482 个话轮末的表现。已公开标注、评测代码与输出。_
- **[2026-03]** **TiCo / TiCo-Bench** - TiCo: Time-Controllable Spoken Dialogue Model. [![arXiv-2603.22267](https://img.shields.io/badge/arXiv--2603.22267-b31b1b.svg)](https://arxiv.org/abs/2603.22267) [![HF-Model][im-hf]](https://huggingface.co/TiCo-sdm/TiCo-Qwen3-Omni-30B) [![Data-Link][im-data]](https://huggingface.co/datasets/WeiChihChen/TiCo-Bench) 🔓
  - _用不播报的时间标记控制回答长度，TiCo-Bench 评测时长指令遵循而非接话时机。所附适配器基于 Qwen3-Omni-30B，原论文实验基于 Qwen2.5-Omni-7B。_
- **[2025-12]** **Audio MultiChallenge** - Audio MultiChallenge: A Multi-Turn Evaluation of Spoken Dialogue Systems on Natural Human Interaction. [![arXiv-2512.14865](https://img.shields.io/badge/arXiv--2512.14865-b31b1b.svg)](https://arxiv.org/abs/2512.14865) [![Data-Link][im-data]](https://huggingface.co/datasets/ScaleAI/audiomc) 🧩
  - _对 452 段多轮对话的最终回复按 1,712 条细则评分，考察记忆、指令保持、前后一致性与口头修正。_
- **[2025-08]** **MTalk-Bench** - MTalk-Bench: Evaluating Speech-to-Speech Models in Multi-Turn Dialogues via Arena-style and Rubrics Protocols. [![arXiv-2508.18240](https://img.shields.io/badge/arXiv--2508.18240-b31b1b.svg)](https://arxiv.org/abs/2508.18240) [![Data-Link][im-data]](https://huggingface.co/datasets/FreedomIntelligence/MTalk-Bench) 🧩
  - _多轮语音到语音评测，结合成对比较和评分细则考察语义、副语言线索与环境声。_
- **[2025-07] [EMNLP 2025]** **C3** - C3: A Bilingual Benchmark for Spoken Dialogue Models Exploring Challenges in Complex Conversations. [![arXiv-2507.22968](https://img.shields.io/badge/arXiv--2507.22968-b31b1b.svg)](https://arxiv.org/abs/2507.22968) [![Data-Link][im-data]](https://huggingface.co/datasets/ChengqianMa/C3) 🧩
  - _中英文对话测试覆盖歧义、省略、停顿、声调、重音与语调。_
- **[2025-06]** **WildSpeech-Bench** - WildSpeech-Bench: Benchmarking End-to-End SpeechLLMs in the Wild. [![arXiv-2506.21875](https://img.shields.io/badge/arXiv--2506.21875-b31b1b.svg)](https://arxiv.org/abs/2506.21875) [![Data-Link][im-data]](https://huggingface.co/datasets/tencent/WildSpeech-Bench) 🧩
  - _强调噪声、口音与真实语音条件。_
- **[2025-06] [ICLR 2026]** **MMSU** - MMSU: A Massive Multi-task Spoken Language Understanding and Reasoning Benchmark. [![arXiv-2506.04779](https://img.shields.io/badge/arXiv--2506.04779-b31b1b.svg)](https://arxiv.org/abs/2506.04779) [![Data-Link][im-data]](https://huggingface.co/datasets/ddwang2000/MMSU) 🧩
  - _47 项子任务考察口语理解与推理，涵盖语音、韵律和修辞。_
- **[2025-05]** **VocalBench** - VocalBench: Benchmarking the Vocal Conversational Abilities for Speech Interaction Models. [![arXiv-2505.15727](https://img.shields.io/badge/arXiv--2505.15727-b31b1b.svg)](https://arxiv.org/abs/2505.15727) [![Data-Link][im-data]](https://huggingface.co/datasets/VocalNet/VocalBench) 🧩
  - _较广的口语交互能力评测。_
- **[2025-05]** **Spoken-MQA** - Towards Spoken Mathematical Reasoning: Benchmarking Speech-based Models over Multi-faceted Math Problems. [![arXiv-2505.15000](https://img.shields.io/badge/arXiv--2505.15000-b31b1b.svg)](https://arxiv.org/abs/2505.15000) [![Data-Link][im-data]](https://huggingface.co/datasets/amao0o0/spoken-mqa) 🧩
  - _口头数学问答，考察根据语音输入完成算术、单步与多步应用题及数学知识推理的能力。_
- **[2025-05]** **Speech-IFEval** - Speech-IFEval: Evaluating Instruction-Following and Quantifying Catastrophic Forgetting in Speech-Aware Language Models. [![arXiv-2505.19037](https://img.shields.io/badge/arXiv--2505.19037-b31b1b.svg)](https://arxiv.org/abs/2505.19037) [![Data-Link][im-data]](https://huggingface.co/datasets/kehanlu/Speech-IFEval) 🧩
  - _将语音感知与指令遵循分开评测，衡量语音训练对原有文本能力的影响。_
- **[2025-02]** **URO-Bench** - URO-Bench: Towards Comprehensive Evaluation for End-to-End Spoken Dialogue Models. [![arXiv-2502.17810](https://img.shields.io/badge/arXiv--2502.17810-b31b1b.svg)](https://arxiv.org/abs/2502.17810) [![Data-Link][im-data]](https://huggingface.co/datasets/Honggao/URO-Bench) 🧩
  - _语音到语音评测，考察理解、推理与口语对话。基础和进阶两条赛道各含 20 个测试集，覆盖多语言、多轮对话及副语言任务。_
- **[2025-02]** **Talk Arena** - Mind the Gap! Static and Interactive Evaluations of Large Audio Models. [![arXiv-2502.15919](https://img.shields.io/badge/arXiv--2502.15919-b31b1b.svg)](https://arxiv.org/abs/2502.15919) [![Code-GitHub][im-code]](https://github.com/SALT-NLP/talk-arena) [![Blog-Link][im-blog]](https://huggingface.co/blog/WillHeld/talk-arena) 🧩
  - _用户提交语音，比较匿名模型的文本回复。论文将 7,500 次成对偏好投票与静态评测排名相比较。_
- **[2025-01]** **VoxEval** - VoxEval: Benchmarking the Knowledge Understanding Capabilities of End-to-End Spoken Language Models. [![arXiv-2501.04962](https://img.shields.io/badge/arXiv--2501.04962-b31b1b.svg)](https://arxiv.org/abs/2501.04962) [![Data-Link][im-data]](https://huggingface.co/datasets/qqjz/VoxEval) 🧩
  - _通过语音提问与语音作答评测知识理解能力。_
- **[2024-12]** **Big Bench Audio** - Audio extension of BIG-bench style tasks. [![Data-Link][im-data]](https://huggingface.co/datasets/ArtificialAnalysis/big_bench_audio) 🧩
  - _1,000 道口头推理题，覆盖形式谬误、导航、物体计数和谎言追踪。_
- **[2024-12]** **ADU-Bench** - Benchmarking Open-ended Audio Dialogue Understanding for Large Audio-Language Models. [![arXiv-2412.05167](https://img.shields.io/badge/arXiv--2412.05167-b31b1b.svg)](https://arxiv.org/abs/2412.05167) [![Data-Link][im-data]](https://huggingface.co/datasets/KuofengGao/ADU-Bench) 🧩
  - _多样技能上的音频对话理解评测。_
- **[2024-10] [ICLR 2025]** **VoxDialogue** - Can spoken dialogue systems understand information beyond words? [![Website-Link][im-web]](https://voxdialogue.github.io/) [![Code-GitHub][im-code]](https://github.com/Exgc/VoxDialogue) [![Data-Link][im-data]](https://huggingface.co/datasets/Exgc/VoxDialogue) 🧩
  - _在多轮口语中评测 12 类超越文本的声学属性，下载数据需接受访问条件。_
- [⭐️] **[2024-10]** **VoiceBench** - VoiceBench: Benchmarking LLM-Based Voice Assistants. [![arXiv-2410.17196](https://img.shields.io/badge/arXiv--2410.17196-b31b1b.svg)](https://arxiv.org/abs/2410.17196) [![Code-GitHub][im-code]](https://github.com/MatthewCYM/VoiceBench) [![Data-Link][im-data]](https://huggingface.co/datasets/hlt-lab/voicebench) 🧩
  - _语音助手内容能力里程碑基准，覆盖多技能与声音条件。_
- **[2024-06]** **SD-Eval** - SD-Eval: A Benchmark Dataset for Spoken Dialogue Understanding Beyond Words. [![arXiv-2406.13340](https://img.shields.io/badge/arXiv--2406.13340-b31b1b.svg)](https://arxiv.org/abs/2406.13340) [![Data-Link][im-data]](https://huggingface.co/datasets/Amphion/SD-Eval) 🧩
  - _用 7,303 条语音考察口语对话系统能否利用情感、口音、年龄与背景声音信息。_

<a id="bench-paraling"></a>
### 副语言、共情与角色扮演

- **[2026-10]** **τ-i18n** - τ-i18n: Evaluation across languages and beyond task completion. [![Website-Link][im-web]](https://taubench.com/) [![Code-GitHub][im-code]](https://github.com/sierra-research/tau2-bench) [![Blog-Link][im-blog]](https://sierra.ai/blog/tau-i18n) 🧩
  - _将 τ-Voice 扩展至含普通话在内的六种语言，对齐任务、工具和规则，分开报告完成度、交互表现与口语生成质量。_
- **[2026-10] [ACM MM 2026]** **EMODE** - EMODE: Dynamic Para-Semantic Experts for Emotion-Aware Speech Language Modeling. [![arXiv-2610.06956](https://img.shields.io/badge/arXiv--2610.06956-b31b1b.svg)](https://arxiv.org/abs/2610.06956) 📄
  - _动态副语义专家分解语义与副语言通路；提出双语 MEPA 基准。_
- **[2025-11] [ICLR 2026]** **ParaS2SBench** - ParaS2S: Benchmarking and Aligning Spoken Language Models for Paralinguistic-aware Speech-to-Speech Interaction. [![arXiv-2511.08723](https://img.shields.io/badge/arXiv--2511.08723-b31b1b.svg)](https://arxiv.org/abs/2511.08723) [![Website-Link][im-web]](https://paras2sbench.github.io/) 📄
  - _考察回复内容与说话风格能否同时契合情绪或讽刺等线索。项目页提供音频示例。_
- **[2025-10]** **EchoMind** - EchoMind: An Interrelated Multi-level Benchmark for Evaluating Empathetic Speech Language Models. [![arXiv-2510.22758](https://img.shields.io/badge/arXiv--2510.22758-b31b1b.svg)](https://arxiv.org/abs/2510.22758) [![Data-Link][im-data]](https://huggingface.co/datasets/hlt-cuhksz/EchoMind) 🧩
  - _测试语音中的情绪理解与共情回复。_
- **[2025-09]** **VoxRole** - VoxRole: A Comprehensive Benchmark for Evaluating Speech-Based Role-Playing Agents. [![arXiv-2509.03940](https://img.shields.io/badge/arXiv--2509.03940-b31b1b.svg)](https://arxiv.org/abs/2509.03940) 📄
  - _利用 261 部电影中的 13,335 段多轮对话，评测语音角色扮演智能体能否保持人设一致。_
- **[2025-09]** **VStyle** - VStyle: A Benchmark for Voice Style Adaptation with Spoken Instructions. [![arXiv-2509.09716](https://img.shields.io/badge/arXiv--2509.09716-b31b1b.svg)](https://arxiv.org/abs/2509.09716) [![Data-Link][im-data]](https://huggingface.co/datasets/zhanjun/VStyle) 🧩
  - _考察模型能否根据中英文口头指令调整声学属性与角色风格，并回应隐含的共情需求。_
- **[2025-08]** **SpeechRole** - SpeechRole: A Large-Scale Dataset and Benchmark for Evaluating Speech Role-Playing Agents. [![arXiv-2508.02013](https://img.shields.io/badge/arXiv--2508.02013-b31b1b.svg)](https://arxiv.org/abs/2508.02013) [![Data-Link][im-data]](https://huggingface.co/datasets/yuhui1038/SpeechRole-Eval) 🧩
  - _SpeechRole-Eval 直接从生成语音评测交互能力、语音表现力与角色还原度。_
- **[2025-08] [ASRU 2025]** **EMO-Reasoning** - EMO-Reasoning: Benchmarking Emotional Reasoning Capabilities in Spoken Dialogue Systems. [![arXiv-2508.17623](https://img.shields.io/badge/arXiv--2508.17623-b31b1b.svg)](https://arxiv.org/abs/2508.17623) [![Website-Link][im-web]](https://berkeley-speech-group.github.io/emo-reasoning/) 📄
  - _结合情绪类别及效价、唤醒度、支配度的连续变化，评测多轮对话中的情绪连贯性。_
- **[2025-08]** **EChat-eval** - OSUM-EChat: Enhancing End-to-End Empathetic Spoken Chatbot via Understanding-Driven Spoken Dialogue. [![arXiv-2508.09600](https://img.shields.io/badge/arXiv--2508.09600-b31b1b.svg)](https://arxiv.org/abs/2508.09600) 📄
  - _评测语音回复能否恰当回应副语言线索。作者报告每项任务 280 个样本，数据集页面尚未提供评测文件。_
- **[2025-07]** **StepEval-Audio-Paralinguistic** - StepFun audio paralinguistic evaluation track. [![Data-Link][im-data]](https://huggingface.co/datasets/stepfun-ai/StepEval-Audio-Paralinguistic) 🧩
  - _550 道单轮语音到语音问答题，考察音高、音色、节奏、情感等 11 个维度。_
- **[2025-03] [ACL 2026]** **S2S-Arena** - S2S-Arena: Evaluating Paralinguistic Instruction Following in Speech-to-Speech Models. [![arXiv-2503.05085](https://img.shields.io/badge/arXiv--2503.05085-b31b1b.svg)](https://arxiv.org/abs/2503.05085) [![Data-Link][im-data]](https://huggingface.co/datasets/FreedomIntelligence/S2S-Arena) 🧩
  - _直接成对比较语音回复，重点考察韵律、情感及说话人特征等副语言指令遵循，同时评估语义准确性。_
- **[2025-02]** **URO-Bench** - URO-Bench: Towards Comprehensive Evaluation for End-to-End Spoken Dialogue Models. [![arXiv-2502.17810](https://img.shields.io/badge/arXiv--2502.17810-b31b1b.svg)](https://arxiv.org/abs/2502.17810) [![Data-Link][im-data]](https://huggingface.co/datasets/Honggao/URO-Bench) 🧩
  - _语音到语音评测，考察理解、推理与口语对话。基础和进阶两条赛道各含 20 个测试集，覆盖多语言、多轮对话及副语言任务。_
- **[2024-10] [ICLR 2025]** **VoxDialogue** - Can spoken dialogue systems understand information beyond words? [![Website-Link][im-web]](https://voxdialogue.github.io/) [![Code-GitHub][im-code]](https://github.com/Exgc/VoxDialogue) [![Data-Link][im-data]](https://huggingface.co/datasets/Exgc/VoxDialogue) 🧩
  - _在多轮口语中评测 12 类超越文本的声学属性，下载数据需接受访问条件。_
- **[2024-06]** **SD-Eval** - SD-Eval: A Benchmark Dataset for Spoken Dialogue Understanding Beyond Words. [![arXiv-2406.13340](https://img.shields.io/badge/arXiv--2406.13340-b31b1b.svg)](https://arxiv.org/abs/2406.13340) [![Data-Link][im-data]](https://huggingface.co/datasets/Amphion/SD-Eval) 🧩
  - _用 7,303 条语音考察口语对话系统能否利用情感、口音、年龄与背景声音信息。_

<a id="bench-agent"></a>
### 语音 Agent 与工具调用

- **[2026-12]** **DuplexWorld-Omni** - DuplexWorld-Omni: Live benchmarking of full-duplex audio-visual agents on everyday tasks. [![arXiv-2612.14354](https://img.shields.io/badge/arXiv--2612.14354-b31b1b.svg)](https://arxiv.org/abs/2612.14354) [![Website-Link][im-web]](https://duplexworld.github.io/omni/) [![Code-GitHub][im-code]](https://github.com/duplexworld/duplexworld-benchmark/tree/main/omni) [![Data-Link][im-data]](https://huggingface.co/datasets/CentificResearchLab/duplex-world-omni) 🧩
  - _模拟用户与五个可响应的视听环境构成 360 个三阶段任务。智能体的操作会改变接下来看到和听到的内容，有别于固定视频回放。_
- **[2026-12]** **DuplexCUA-Bench** - DuplexCUA-Bench: Benchmarking Full-Duplex Voice Agents for Computer Use. [![arXiv-2612.32416](https://img.shields.io/badge/arXiv--2612.32416-b31b1b.svg)](https://arxiv.org/abs/2612.32416) [![Website-Link][im-web]](https://lab.cybopal.com/full-duplex-cua-bench) [![Code-GitHub][im-code]](https://github.com/cybopal/full-duplex-cua-bench) [![Data-Link][im-data]](https://huggingface.co/datasets/cybopal/full-duplex-cua-bench) 🧩
  - _将真人录音及合成语音与 15 个 Web 和 14 个 macOS 应用中的 GUI 操作对齐，检查改目标、旁人说话或要求停止后的应用状态。数据需接受访问条件。_
- **[2026-12]** **Cekura Bench** - Cekura Bench: Benchmarking Realtime Voice Agents Under Cue-Anchored Perturbations. [![arXiv-2612.12131](https://img.shields.io/badge/arXiv--2612.12131-b31b1b.svg)](https://arxiv.org/abs/2612.12131) [![Code-GitHub][im-code]](https://github.com/cekura-ai/cekura-bench) [![Data-Link][im-data]](https://huggingface.co/datasets/cekura/s2s-agent-bench) 🧩
  - _82 个实时通话场景中，合成用户按对话线索而非固定时间点引入停顿、噪声和打断。模拟工具后端可精确核对参数。_
- **[2026-12]** **AsyncVoiceBench** - Streaming Speech Evaluation for Concurrent Dialogue and Background Tasks. [![Website-Link][im-web]](https://hengtaowu.github.io/xlive/) [![Code-GitHub][im-code]](https://github.com/HengtaoWu/xlive) [![Data-Link][im-data]](https://huggingface.co/datasets/HengtaoWu/AsyncVoiceBench) 🧩
  - _X-Live 配套的 100 个英文场景使用 456 条录音。任务可能乱序完成或在用户说话时返回，考察追问、选择性取消与延后播报。_
- **[2026-11]** **μ-Bench** - μ-Bench: Benchmarking Multi-User Task Completion in Shared Interaction Voice Agents. [![arXiv-2611.34920](https://img.shields.io/badge/arXiv--2611.34920-b31b1b.svg)](https://arxiv.org/abs/2611.34920) [![Code-GitHub][im-code]](https://github.com/lqh1106/mu-bench) [![Data-Link][im-data]](https://huggingface.co/datasets/linqihao/mu-bench) 🧩
  - _多名模拟用户在同一全双工会话中动态回应。100 个场景各有八个变体，共 800 个基础案例，在有无工具两种设置下考察共同任务、各用户权限与隐私边界。_
- **[2026-11]** **Joi-Bench-Task** - Joi-Bench-Task: Benchmarking Task Coordination in Full-duplex Voice Agents through Interactive Simulation. [![arXiv-2611.12118](https://img.shields.io/badge/arXiv--2611.12118-b31b1b.svg)](https://arxiv.org/abs/2611.12118) 📄
  - _60 个场景下的 140 个案例检查用户变更请求后智能体能否保留其余任务，以及被打断后能否补报未说完的结果。_
- **[2026-10]** **τ-i18n** - τ-i18n: Evaluation across languages and beyond task completion. [![Website-Link][im-web]](https://taubench.com/) [![Code-GitHub][im-code]](https://github.com/sierra-research/tau2-bench) [![Blog-Link][im-blog]](https://sierra.ai/blog/tau-i18n) 🧩
  - _将 τ-Voice 扩展至含普通话在内的六种语言，对齐任务、工具和规则，分开报告完成度、交互表现与口语生成质量。_
- **[2026-09]** **τ-Entity (τ-Elicitation)** - τ-Elicitation: Benchmarking multi-turn entity extraction in voice agents. [![arXiv-2609.13602](https://img.shields.io/badge/arXiv--2609.13602-b31b1b.svg)](https://arxiv.org/abs/2609.13602) [![Code-GitHub][im-code]](https://github.com/sierra-research/tau2-bench) [![Blog-Link][im-blog]](https://sierra.ai/blog/tau-entity-can-voice-agents-get-the-details-right) [![Docs-Link][im-docs]](https://github.com/sierra-research/tau2-bench/blob/main/docs/elicitation.md) 🧩
  - _以 τ-Entity 名称发布。200 项任务覆盖十类实体，考察智能体能否向来电者询问、核实并准确记录缺失字段。_
- **[2026-08] [ACM MM 2026]** **SFC-Bench** - Spoken Function Calling: A New Perspective on Spoken Language Understanding for Large Audio Language Models. [![arXiv-2608.05126](https://img.shields.io/badge/arXiv--2608.05126-b31b1b.svg)](https://arxiv.org/abs/2608.05126) [![Code-GitHub][im-code]](https://github.com/QwenAudio/FunResearch/tree/main/SpokenFC) [![Blog-Link][im-blog]](https://qwenaudio.github.io/en/blog/spokenfc/) 🧩
  - _7,078 条样本覆盖 300 种工具，包括单轮与多轮、单意图与多意图请求。测试包含训练未见的 68 种工具。_
- **[2026-07]** **VAmoS Bench** - VAmoS Bench: Voice Agent Simulation Bench. [![arXiv-2607.27453](https://img.shields.io/badge/arXiv--2607.27453-b31b1b.svg)](https://arxiv.org/abs/2607.27453) [![Website-Link][im-web]](https://veris.ai/leaderboard/vamos) [![Code-GitHub][im-code]](https://github.com/veris-ai/riley-agent) 🧩
  - _Veris 在 100 个模拟信用卡客服场景中检查工具调用与数据库变更。公开代码实现的是参考智能体 Riley。_
- **[2026-05] [TMLR]** **ToolVoice** - From Text to Voice: A Reproducible and Verifiable Framework for Evaluating Tool Calling LLM Agents. [![arXiv-2605.15104](https://img.shields.io/badge/arXiv--2605.15104-b31b1b.svg)](https://arxiv.org/abs/2605.15104) [![Code-GitHub][im-code]](https://github.com/talkiq/dialpad-ai-research/tree/main/toolvoice) 🧩
  - _将 Confetti 和 When2Call 转为合成语音，保留工具定义与参考标签，进行文本和音频的配对比较。_
- **[2026-05]** **EVA-Bench** - EVA-Bench: A New End-to-end Framework for Evaluating Voice Agents. [![arXiv-2605.13841](https://img.shields.io/badge/arXiv--2605.13841-b31b1b.svg)](https://arxiv.org/abs/2605.13841) [![Data-Link][im-data]](https://huggingface.co/datasets/ServiceNow-AI/eva-bench) 🧩
  - _通过两个智能体之间的模拟语音对话，同时评估任务准确性与交互体验。_
- **[2026-04]** **FDB-v3** - Full-Duplex-Bench-v3: Benchmarking Tool Use for Full-Duplex Voice Agents Under Real-World Disfluency. [![arXiv-2604.04847](https://img.shields.io/badge/arXiv--2604.04847-b31b1b.svg)](https://arxiv.org/abs/2604.04847) [![Website-Link][im-web]](https://daniellin94144.github.io/FDB-v3-demo/) [![Code-GitHub][im-code]](https://github.com/DanielLin94144/Full-Duplex-Bench) 🧩
  - _100 个真人录音场景评测不流利语音下的工具调用，其中 21 个场景要求智能体根据用户话语中的自我修正更新工具参数。_
- **[2026-04]** **Audio2Tool** - Audio2Tool: Speak, Call, Act -- A Dataset for Benchmarking Speech Tool Use. [![arXiv-2604.22821](https://img.shields.io/badge/arXiv--2604.22821-b31b1b.svg)](https://arxiv.org/abs/2604.22821) [![Website-Link][im-web]](https://audio2tool.github.io/) [![Data-Link][im-data]](https://huggingface.co/datasets/RVtech/Audio2Tool) 🧩
  - _在汽车、智能家居和可穿戴设备场景评测语音工具调用，改变噪声、意图数量与请求复杂度。_
- [⭐️] **[2026-03]** **τ-Voice** - τ-Voice: Benchmarking Full-Duplex Voice Agents on Real-World Domains. [![arXiv-2603.13686](https://img.shields.io/badge/arXiv--2603.13686-b31b1b.svg)](https://arxiv.org/abs/2603.13686) [![Code-GitHub][im-code]](https://github.com/sierra-research/tau2-bench) [![Blog-Link][im-blog]](https://sierra.ai/blog/tau-voice-benchmarking-real-time-voice-agents-on-real-world-tasks) 🧩
  - _可响应的 TTS 模拟用户与智能体以 200 ms 为步长双向交换音频，可叠加噪声与电话链路效果。在 278 个服务任务中依据数据库终态判定成败。_
- **[2025-10]** **VoiceAgentBench** - VoiceAgentBench: Are Voice Assistants ready for agentic tasks? [![arXiv-2510.07978](https://img.shields.io/badge/arXiv--2510.07978-b31b1b.svg)](https://arxiv.org/abs/2510.07978) [![Code-GitHub][im-code]](https://github.com/ola-krutrim/VoiceAgentBench) [![Data-Link][im-data]](https://huggingface.co/datasets/krutrim-ai-labs/VoiceAgentBench) 🧩
  - _评测语音智能体能否根据口头请求推理并调用合适的工具。_
- **[2025-10]** **AudioCRAG** - Stream RAG: Instant and Accurate Spoken Dialogue Systems with Streaming Tool Usage. [![arXiv-2510.02044](https://img.shields.io/badge/arXiv--2510.02044-b31b1b.svg)](https://arxiv.org/abs/2510.02044) 📄
  - _Stream RAG 基于 CRAG 构造 1,862 条合成语音和 618 条真人录音查询，评测语音检索增强问答。_
- **[2025-08] [ICML 2026]** **BFCL Audio** - BFCL Audio: An Audio Function Calling Evaluation for Large Language Models. [![Website-Link][im-web]](https://icml.cc/virtual/2026/poster/61489) [![Code-GitHub][im-code]](https://github.com/ShishirPatil/gorilla) [![Blog-Link][im-blog]](https://www.salesforce.com/blog/bfcl-audio-benchmark/) 🧩
  - _ICML 论文在约 6,200 项任务中，分别用 ASR 转写或直接音频输入评测函数名与参数的准确性。_
- **[2025-07]** **StepEval-Audio-Toolcall** - StepFun audio tool-calling evaluation. [![Data-Link][im-data]](https://huggingface.co/datasets/stepfun-ai/StepEval-Audio-Toolcall) 🧩
  - _通过中文多轮对话的正负例，评测是否应调用工具、能否从四类工具中选对工具并传入正确参数。_

<a id="bench-proactive"></a>
### 主动性

- **[2026-11]** **Omni-Life** - Omni-Life: Benchmarking Omnimodal Real-Time AI Assistants in People's Daily Lives. [![arXiv-2611.02835](https://img.shields.io/badge/arXiv--2611.02835-b31b1b.svg)](https://arxiv.org/abs/2611.02835) [![Code-GitHub][im-code]](https://github.com/todayai-labs/omni-life) [![Data-Link][im-data]](https://huggingface.co/datasets/mengze-hong/omni-life) 🧩
  - _400 段真实与合成视频中有 103 段要求全程静默。流式主动介入时机与双语轮次问答分开计分。_
- **[2026-10]** **P3IBench** - From Perception to Prediction and Intervention: Benchmarking Proactive Video Assistants in Real-Life Scenarios. [![arXiv-2610.21568](https://img.shields.io/badge/arXiv--2610.21568-b31b1b.svg)](https://arxiv.org/abs/2610.21568) [![Data-Link][im-data]](https://huggingface.co/datasets/AstroCuibing/P3IBench) 🧩
  - _评测流式视频中的感知、风险预测与介入时机。作者使用额外数据训练了 P3I-Assistant-4B。_
- **[2026-10]** **Jarvis (Multi-Party)** - Jarvis: A Proactive Speech Agent for Multi-Party Conversations. [![arXiv-2610.07506](https://img.shields.io/badge/arXiv--2610.07506-b31b1b.svg)](https://arxiv.org/abs/2610.07506) 📄
  - _文档 grounding 的多方主动语音智能体，在认知偏差时介入；与 Amphion 双系统 Jarvis Harness 不同。_
- **[2026-10]** **InteractionBench** - InteractionBench: A Real-Time Interaction Benchmark for Streaming Video Systems. [![arXiv-2610.05775](https://img.shields.io/badge/arXiv--2610.05775-b31b1b.svg)](https://arxiv.org/abs/2610.05775) [![Website-Link][im-web]](https://www.enxinsong.com/projects/interactionbench/) [![Code-GitHub][im-code]](https://github.com/Espere-1119-Song/InteractionBench) [![Data-Link][im-data]](https://huggingface.co/datasets/InteractionBench/InteractionBench) 🧩
  - _812 段视频上的 1,060 个测试项考察回复内容、时机和静默行为，其中 69 项要求全程静默。_
- **[2026-09]** **LiveProBench** - LiveProBench: Can Streaming Video Models Really Interact Like Humans? [![arXiv-2609.12658](https://img.shields.io/badge/arXiv--2609.12658-b31b1b.svg)](https://arxiv.org/abs/2609.12658) [![Data-Link][im-data]](https://huggingface.co/datasets/v0yager33/LiveProBench) 🧩
  - _六项流式视频子任务考察模型能否持续遵循先前请求，在合适时机回应、其余时间保持静默。公开测试集含 911 个样本。_
- **[2026-09]** **DuplexAct-Bench** - DuplexAct-Bench: Broadening Full-Duplex Speech Evaluation toward Proactive Interaction across Diverse Behavioral Requirements. [![arXiv-2609.39446](https://img.shields.io/badge/arXiv--2609.39446-b31b1b.svg)](https://arxiv.org/abs/2609.39446) [![Code-GitHub][im-code]](https://github.com/Alita-xky/DuplexAct-Bench) [![Data-Link][im-data]](https://huggingface.co/datasets/KeyueXing/DuplexAct-Bench) 🧩
  - _双语流式主动交互评测。12 月公开了论文 1,290 个试例中的 1,240 个，不含 50 个中文附和试例。与 DuplexAct 是不同工作。_
- **[2026-05]** **OmniPro** - OmniPro: A Comprehensive Benchmark for Omni-Proactive Streaming Video Understanding. [![arXiv-2605.18577](https://img.shields.io/badge/arXiv--2605.18577-b31b1b.svg)](https://arxiv.org/abs/2605.18577) [![Data-Link][im-data]](https://huggingface.co/datasets/RuixiangZhao/OmniPro) 🧩
  - _检查模型能否持续监测视频流，并在满足指定条件时主动回应。_
- **[2026-04]** **ProVoice-Bench** - From Reactive to Proactive: Assessing the Proactivity of Voice Agents via ProVoice-Bench. [![arXiv-2604.15037](https://img.shields.io/badge/arXiv--2604.15037-b31b1b.svg)](https://arxiv.org/abs/2604.15037) [![Data-Link][im-data]](https://huggingface.co/datasets/overji/ProVoice-Bench) 🧩
  - _在 1,182 个案例中结合音频与数字上下文，评测隐含工具调用意图识别、话题触发、对照记录核实事实及环境声感知。_
- **[2025-07]** **ProactiveVideoQA** - ProactiveVideoQA: A Comprehensive Benchmark Evaluating Proactive Interactions in Video Large Language Models. [![arXiv-2507.09313](https://img.shields.io/badge/arXiv--2507.09313-b31b1b.svg)](https://arxiv.org/abs/2507.09313) [![Data-Link][im-data]](https://huggingface.co/datasets/wangyueqian/ProactiveVideoQA) 🧩
  - _需要适时主动回复的视频问答。_

<a id="bench-omni"></a>
### Omni 与流式视频

- **[2026-12]** **DuplexWorld-Omni** - DuplexWorld-Omni: Live benchmarking of full-duplex audio-visual agents on everyday tasks. [![arXiv-2612.14354](https://img.shields.io/badge/arXiv--2612.14354-b31b1b.svg)](https://arxiv.org/abs/2612.14354) [![Website-Link][im-web]](https://duplexworld.github.io/omni/) [![Code-GitHub][im-code]](https://github.com/duplexworld/duplexworld-benchmark/tree/main/omni) [![Data-Link][im-data]](https://huggingface.co/datasets/CentificResearchLab/duplex-world-omni) 🧩
  - _模拟用户与五个可响应的视听环境构成 360 个三阶段任务。智能体的操作会改变接下来看到和听到的内容，有别于固定视频回放。_
- **[2026-12]** **AV-DuplexBench** - AV-DuplexBench: Benchmarking Interaction Dynamics in Full-Duplex Audio-Visual Dialogue. [![arXiv-2612.11004](https://img.shields.io/badge/arXiv--2612.11004-b31b1b.svg)](https://arxiv.org/abs/2612.11004) [![Website-Link][im-web]](https://seerray-lab.github.io/AV-DuplexBench/) [![Code-GitHub][im-code]](https://github.com/SeerRay-Lab/AV-DuplexBench) [![Data-Link][im-data]](https://huggingface.co/datasets/SeerRay-Lab/AV_DuplexBench) 🧩
  - _回放 845 段叠加合成用户语音的视听片段。九项任务配对考察应当改变与应当维持行为的线索，覆盖助手发言和静默两种状态。_
- **[2026-11]** **Omni-Life** - Omni-Life: Benchmarking Omnimodal Real-Time AI Assistants in People's Daily Lives. [![arXiv-2611.02835](https://img.shields.io/badge/arXiv--2611.02835-b31b1b.svg)](https://arxiv.org/abs/2611.02835) [![Code-GitHub][im-code]](https://github.com/todayai-labs/omni-life) [![Data-Link][im-data]](https://huggingface.co/datasets/mengze-hong/omni-life) 🧩
  - _400 段真实与合成视频中有 103 段要求全程静默。流式主动介入时机与双语轮次问答分开计分。_
- **[2026-10]** **P3IBench** - From Perception to Prediction and Intervention: Benchmarking Proactive Video Assistants in Real-Life Scenarios. [![arXiv-2610.21568](https://img.shields.io/badge/arXiv--2610.21568-b31b1b.svg)](https://arxiv.org/abs/2610.21568) [![Data-Link][im-data]](https://huggingface.co/datasets/AstroCuibing/P3IBench) 🧩
  - _评测流式视频中的感知、风险预测与介入时机。作者使用额外数据训练了 P3I-Assistant-4B。_
- **[2026-10]** **InteractionBench** - InteractionBench: A Real-Time Interaction Benchmark for Streaming Video Systems. [![arXiv-2610.05775](https://img.shields.io/badge/arXiv--2610.05775-b31b1b.svg)](https://arxiv.org/abs/2610.05775) [![Website-Link][im-web]](https://www.enxinsong.com/projects/interactionbench/) [![Code-GitHub][im-code]](https://github.com/Espere-1119-Song/InteractionBench) [![Data-Link][im-data]](https://huggingface.co/datasets/InteractionBench/InteractionBench) 🧩
  - _812 段视频上的 1,060 个测试项考察回复内容、时机和静默行为，其中 69 项要求全程静默。_
- **[2026-09]** **LiveProBench** - LiveProBench: Can Streaming Video Models Really Interact Like Humans? [![arXiv-2609.12658](https://img.shields.io/badge/arXiv--2609.12658-b31b1b.svg)](https://arxiv.org/abs/2609.12658) [![Data-Link][im-data]](https://huggingface.co/datasets/v0yager33/LiveProBench) 🧩
  - _六项流式视频子任务考察模型能否持续遵循先前请求，在合适时机回应、其余时间保持静默。公开测试集含 911 个样本。_
- **[2026-05]** **VideoFDB** - VideoFDB: Evaluating Full-Duplex Vision-Speech Capabilities in Conversational Agents. [![arXiv-2605.30256](https://img.shields.io/badge/arXiv--2605.30256-b31b1b.svg)](https://arxiv.org/abs/2605.30256) [![Data-Link][im-data]](https://huggingface.co/datasets/nvidia/video-full-duplex-benchmark) 🧩
  - _180 段不同的视频通话片段覆盖 11 类言语、非言语及混合交互模式。数据需经 NVIDIA 审批，仅供非商业评测。_
- **[2026-05]** **OmniPro** - OmniPro: A Comprehensive Benchmark for Omni-Proactive Streaming Video Understanding. [![arXiv-2605.18577](https://img.shields.io/badge/arXiv--2605.18577-b31b1b.svg)](https://arxiv.org/abs/2605.18577) [![Data-Link][im-data]](https://huggingface.co/datasets/RuixiangZhao/OmniPro) 🧩
  - _检查模型能否持续监测视频流，并在满足指定条件时主动回应。_
- **[2026-05]** **OmniInteract** - OmniInteract: Benchmarking Real-World Streaming Interaction for Real-Time Omnimodal Assistants. [![arXiv-2605.26485](https://img.shields.io/badge/arXiv--2605.26485-b31b1b.svg)](https://arxiv.org/abs/2605.26485) [![Data-Link][im-data]](https://huggingface.co/datasets/lucky-lance/OmniInteract) 🧩
  - _在无法预看未来内容的连续音视频流中，智能体须根据语音请求和事件决定是否、何时及如何回应。_
- **[2025-10]** **OmniVideoBench** - OmniVideoBench: Towards Audio-Visual Understanding Evaluation for Omni MLLMs. [![arXiv-2510.10689](https://img.shields.io/badge/arXiv--2510.10689-b31b1b.svg)](https://arxiv.org/abs/2510.10689) [![Data-Link][im-data]](https://huggingface.co/datasets/NJU-LINK/OmniVideoBench) 🧩
  - _评测视频中的音画联合推理能力。下载数据需接受访问条件。_
- **[2025-07]** **ProactiveVideoQA** - ProactiveVideoQA: A Comprehensive Benchmark Evaluating Proactive Interactions in Video Large Language Models. [![arXiv-2507.09313](https://img.shields.io/badge/arXiv--2507.09313-b31b1b.svg)](https://arxiv.org/abs/2507.09313) [![Data-Link][im-data]](https://huggingface.co/datasets/wangyueqian/ProactiveVideoQA) 🧩
  - _需要适时主动回复的视频问答。_
- **[2025-05]** **RTV-Bench** - RTV-Bench: Benchmarking MLLM Continuous Perception, Understanding and Reasoning through Real-Time Video. [![arXiv-2505.02064](https://img.shields.io/badge/arXiv--2505.02064-b31b1b.svg)](https://arxiv.org/abs/2505.02064) [![Data-Link][im-data]](https://huggingface.co/datasets/RTVBench/RTV-Bench) 🧩
  - _实时视频助手的时机与内容评测。_
- **[2025-05]** **Daily-Omni** - Daily-Omni: Towards Audio-Visual Reasoning with Temporal Alignment across Modalities. [![arXiv-2505.17862](https://img.shields.io/badge/arXiv--2505.17862-b31b1b.svg)](https://arxiv.org/abs/2505.17862) [![Data-Link][im-data]](https://huggingface.co/datasets/liarliar/Daily-Omni) 🧩
  - _面向日常场景的音视频助手评测。_
- **[2025-03] [CVPR 2025]** **OmniMMI** - OmniMMI: A Comprehensive Multi-modal Interaction Benchmark in Streaming Video Contexts. [![arXiv-2503.22952](https://img.shields.io/badge/arXiv--2503.22952-b31b1b.svg)](https://arxiv.org/abs/2503.22952) [![Website-Link][im-web]](https://omnimmi.github.io/) [![Data-Link][im-data]](https://huggingface.co/datasets/bigai-nlco/OmniMMI) 🧩
  - _CVPR 2025：状态接地、规划、告警与轮次。_
- **[2025-02]** **WorldSense** - WorldSense: Evaluating Real-world Omnimodal Understanding for Multimodal LLMs. [![arXiv-2502.04326](https://img.shields.io/badge/arXiv--2502.04326-b31b1b.svg)](https://arxiv.org/abs/2502.04326) [![Data-Link][im-data]](https://huggingface.co/datasets/honglyhly/WorldSense) 🧩
  - _考察模型能否整合真实场景视频中的视觉与听觉证据。_
- **[2025-02] [ICLR 2025]** **SVBench** - SVBench: A Benchmark with Temporal Multi-Turn Dialogues for Streaming Video Understanding. [![arXiv-2502.10810](https://img.shields.io/badge/arXiv--2502.10810-b31b1b.svg)](https://arxiv.org/abs/2502.10810) [![Data-Link][im-data]](https://huggingface.co/datasets/yzy666/SVBench) 🧩
  - _将不同时间点的问题串成多轮问答，考察流式视频的长上下文理解能力。_
- **[2025-01] [CVPR 2025]** **OVO-Bench** - OVO-Bench: How Far is Your Video-LLMs from Real-World Online Video Understanding? [![arXiv-2501.05510](https://img.shields.io/badge/arXiv--2501.05510-b31b1b.svg)](https://arxiv.org/abs/2501.05510) [![Data-Link][im-data]](https://huggingface.co/datasets/JoeLeelyf/OVO-Bench) 🧩
  - _带时间约束的在线视频理解评测。_
- **[2024-12]** **AV-Odyssey** - AV-Odyssey Bench: Can Your Multimodal LLMs Really Understand Audio-Visual Information? [![arXiv-2412.02611](https://img.shields.io/badge/arXiv--2412.02611-b31b1b.svg)](https://arxiv.org/abs/2412.02611) [![Data-Link][im-data]](https://huggingface.co/datasets/AV-Odyssey/AV_Odyssey_Bench) 🧩
  - _高难度音视频推理评测集。_
- **[2024-11]** **StreamingBench** - StreamingBench: Assessing the Gap for MLLMs to Achieve Streaming Video Understanding. [![arXiv-2411.03628](https://img.shields.io/badge/arXiv--2411.03628-b31b1b.svg)](https://arxiv.org/abs/2411.03628) [![Data-Link][im-data]](https://huggingface.co/datasets/mjuicem/StreamingBench) 🧩
  - _因果流式视频理解基准。_
- **[2024-09]** **OmniBench** - OmniBench: Towards The Future of Universal Omni-Language Models. [![arXiv-2409.15272](https://img.shields.io/badge/arXiv--2409.15272-b31b1b.svg)](https://arxiv.org/abs/2409.15272) [![Data-Link][im-data]](https://huggingface.co/datasets/m-a-p/OmniBench) 🧩
  - _考察对视觉、声音和文本输入的联合推理能力。_

<a id="bench-leaderboards"></a>
### Arena 与排行榜

- **[2026-08]** **TurnBench** - TurnBench: A Multi-Domain Benchmark for Turn-Taking Dynamics in Spoken Dialogue. [![arXiv-2608.25218](https://img.shields.io/badge/arXiv--2608.25218-b31b1b.svg)](https://arxiv.org/abs/2608.25218) [![Website-Link][im-web]](https://turnbench.sesame.com/#scoring-notice) [![Code-GitHub][im-code]](https://github.com/SesameAILabs/turnbench) [![HF-Dataset][im-dataset]](https://huggingface.co/datasets/mundo-ai/turn-benchmark-test) [![Blog-Link][im-blog]](https://www.sesame.com/journal/turnbench) [![Data-Link][im-data]](https://huggingface.co/datasets/mundo-ai/turn-benchmark-dev) 🧩
  - _约 30 小时棚录双通道对话，下载需接受访问条件。12 月的 v2 在说话人停下或听者开口后 200 ms 的隐藏决策点按 AUC 排名，不可直接对比 v1 的事件召回率。_
- **[2026-08]** **AA Speech Agent Arena** - Artificial Analysis Speech Agent Arena. [![Website-Link][im-web]](https://artificialanalysis.ai/speech-to-speech/arena) [![Blog-Link][im-blog]](https://artificialanalysis.ai/articles/announcing-the-speech-agent-arena) 🔒
  - _真人实时语音对话盲测产生偏好 Elo 分数，涉及工具调用的场景另报任务成功率。_
- **[2026-06]** **AA S2S Index** - Artificial Analysis Speech to Speech Index. [![Website-Link][im-web]](https://artificialanalysis.ai/speech-to-speech) [![Blog-Link][im-blog]](https://artificialanalysis.ai/articles/announcing-the-artificial-analysis-speech-to-speech-index) [![Docs-Link][im-docs]](https://artificialanalysis.ai/methodology/speech-to-speech-benchmarking) 🔒
  - _12 月的评分方法对语音推理、智能体表现、竞技场偏好与任务成功率赋予相同权重。_
- **[2026-01] [ICASSP 2026]** **HumDial** - The ICASSP 2026 HumDial Challenge: Benchmarking Human-like Spoken Dialogue Systems in the LLM Era. [![arXiv-2601.05564](https://img.shields.io/badge/arXiv--2601.05564-b31b1b.svg)](https://arxiv.org/abs/2601.05564) [![Website-Link][im-web]](https://aslp-lab.github.io/HumDial-Challenge/) [![Code-GitHub][im-code]](https://github.com/ASLP-lab/Hum-Dial) 🧩
  - _介绍情感智能与全双工交互两个赛道的任务、数据与比赛结果。_
- **[2025-12]** **Scale AudioMC** - Scale AI Audio MultiChallenge leaderboard. [![Website-Link][im-web]](https://labs.scale.com/leaderboard/audiomc) 🔒
  - _与 Audio MultiChallenge 相关的托管排行榜。_
- **[2025-03] [ACL 2026]** **S2S-Arena** - S2S-Arena: Evaluating Paralinguistic Instruction Following in Speech-to-Speech Models. [![arXiv-2503.05085](https://img.shields.io/badge/arXiv--2503.05085-b31b1b.svg)](https://arxiv.org/abs/2503.05085) [![Data-Link][im-data]](https://huggingface.co/datasets/FreedomIntelligence/S2S-Arena) 🧩
  - _直接成对比较语音回复，重点考察韵律、情感及说话人特征等副语言指令遵循，同时评估语义准确性。_
- **[2025-02]** **Talk Arena** - Mind the Gap! Static and Interactive Evaluations of Large Audio Models. [![arXiv-2502.15919](https://img.shields.io/badge/arXiv--2502.15919-b31b1b.svg)](https://arxiv.org/abs/2502.15919) [![Code-GitHub][im-code]](https://github.com/SALT-NLP/talk-arena) [![Blog-Link][im-blog]](https://huggingface.co/blog/WillHeld/talk-arena) 🧩
  - _用户提交语音，比较匿名模型的文本回复。论文将 7,500 次成对偏好投票与静态评测排名相比较。_
- **[2024-06] [NAACL 2025]** **AudioBench Leaderboard** - AudioBench: A Universal Benchmark for Audio Large Language Models. [![arXiv-2406.16020](https://img.shields.io/badge/arXiv--2406.16020-b31b1b.svg)](https://arxiv.org/abs/2406.16020) [![Website-Link][im-web]](https://huggingface.co/spaces/MERaLiON/AudioBench-Leaderboard) [![Code-GitHub][im-code]](https://github.com/AudioLLMs/AudioBench) 🧩
  - _对比语音、声音场景与副语言理解能力。原始基准覆盖 26 个数据集的八项任务。_

<a id="bench-method"></a>
### 评测方法论

- **[2026-12]** **TurnBench Scoring Study** - TurnBench (v1) Can Be Solved Without Predicting Turn-Taking: Lessons for Turn-Taking Benchmarks. [![arXiv-2612.05869](https://img.shields.io/badge/arXiv--2612.05869-b31b1b.svg)](https://arxiv.org/abs/2612.05869) [![Website-Link][im-web]](https://turnbench.sesame.com/#scoring-notice) [![Code-GitHub][im-code]](https://github.com/gabriel-skantze/turnbench-shortcuts) 🧩
  - _过长的计分窗口可能奖励「事后检测到换人」。固定决策时刻，对正负样本采用相同过滤规则，才能区分预测与事后反应。_
- **[2026-10]** **Two-Resolution Context** - Diagnosing and Mitigating Long-Session Degradation in Full-Duplex Speech Models. [![arXiv-2610.34991](https://img.shields.io/badge/arXiv--2610.34991-b31b1b.svg)](https://arxiv.org/abs/2610.34991) [![Website-Link][im-web]](https://kimjunho333.github.io/dmlsd-fdsm/) [![Code-GitHub][im-code]](https://github.com/KIMJUNHO333/dmlsd-fdsm-code) 🧩
  - _完整保留近期语音并压缩较早的上下文，利用闭环模拟器追踪长会话中的响应性、口语内容和音色一致性。_
- **[2026-10]** **SteerablePlex** - SteerablePlex: Can We Steer Full-Duplex Models? [![arXiv-2610.12201](https://img.shields.io/badge/arXiv--2610.12201-b31b1b.svg)](https://arxiv.org/abs/2610.12201) 📄
  - _Actor-Director Harness 支持在线指令注入与 GDPO；提出 SimIF-Bench 评测模拟器指令遵循。_
- **[2026-10]** **DyaFDB** - Conversation Is a Two-Body Problem: Dyadic Evaluation of Full-Duplex Dialogue Models. [![arXiv-2610.08125](https://img.shields.io/badge/arXiv--2610.08125-b31b1b.svg)](https://arxiv.org/abs/2610.08125) [![Website-Link][im-web]](https://dyafdb.github.io/) [![Code-GitHub][im-code]](https://github.com/sungnyun/dyafdb) 🧩
  - _两个全双工模型在给定角色下直接对话，双方均接受评分。主实验在 140 个场景中记录了 7,560 段对话。_
- **[2026-09]** **RTVA-Eval** - Evaluating Real-Time Voice Agents: A Survey from Component Quality to Grounded Outcomes. [![arXiv-2609.30798](https://img.shields.io/badge/arXiv--2609.30798-b31b1b.svg)](https://arxiv.org/abs/2609.30798) [![Code-GitHub][im-code]](https://github.com/shivamnegi92/voice-agent-eval-corpus) [![Data-Link][im-data]](https://github.com/shivamnegi92/voice-agent-eval-corpus/releases/tag/v1.2.0) 🧩
  - _覆盖时机、恢复、多方行为及可验证的任务结果。11 月发布的 v1.2.0 包含标注文献库、报告模板与校验器。_

<a id="datasets"></a>
## 💾 数据集

交互语音的训练与评测语料：真实双通道对话、合成双工数据、S2S 指令集与预处理管线。

<a id="data-real"></a>
### 真实语音与对话语料

- **[2026-12] [NeurIPS 2026]** **SitCom** - SitCom: Scaling Egocentric Multi-Party Spoken Dialogue for Situated Communication Assistance. [![arXiv-2612.11378](https://img.shields.io/badge/arXiv--2612.11378-b31b1b.svg)](https://arxiv.org/abs/2612.11378) [![Website-Link][im-web]](https://hs-yn.github.io/SitCom/) [![Code-GitHub][im-code]](https://github.com/HS-YN/SitCom) [![Data-Link][im-data]](https://huggingface.co/datasets/yhytoto12/SitCom-Bench) 🧩
  - _15,816 小时空间渲染合成对话配合 144 小时真实录音。SitCom-Bench 含 4,173 道人工核验问题，其中部分仅基于提问前已发生的对话作答。_
- **[2026-12]** **Manushya-7B / SAIL** - Manushya-7B: Full-Duplex Spoken Dialogue in Hindi. [![arXiv-2612.40799](https://img.shields.io/badge/arXiv--2612.40799-b31b1b.svg)](https://arxiv.org/abs/2612.40799) [![HF-Model][im-hf]](https://huggingface.co/LingoIITGN/Manushya-7B) [![Data-Link][im-data]](https://huggingface.co/datasets/LingoIITGN/SAIL) 🔓
  - _Moshi 式印地语对话模型。SAIL 公开了 16,503 小时训练语料中的 1,000 小时；来自真实网络对话的说话人分离，并非独立麦克风分轨录制。_
- **[2026-10]** **SmoothConv / DuplexConv** - SmoothConv and DuplexConv: Complementary Mandarin Multi-Party Conversational Speech Corpora for Speech Interaction. [![arXiv-2610.11150](https://img.shields.io/badge/arXiv--2610.11150-b31b1b.svg)](https://arxiv.org/abs/2610.11150) [![Code-GitHub][im-code]](https://github.com/qualialabsAI/SmoothConv-DuplexConv) [![HF-Dataset][im-dataset]](https://huggingface.co/datasets/qualialabsAI/DuplexConv) [![Data-Link][im-data]](https://huggingface.co/datasets/qualialabsAI/SmoothConv) 🧩
  - _两至四人普通话对话，同步分轨录音。SmoothConv 含 100 小时人工核验标注，供评测使用；DuplexConv 含 2,000 小时自动标注语音，供训练使用。_
- **[2026-08] [ACM MM 2026]** **WildTurn** - Enabling Proactive Spoken Turns via a Generalized Style-Aware Full-Duplex Framework. [![arXiv-2608.28630](https://img.shields.io/badge/arXiv--2608.28630-b31b1b.svg)](https://arxiv.org/abs/2608.28630) [![Blog-Link][im-blog]](https://qwenaudio.github.io/en/blog/turn-taking/) 📄
  - _约 2,981 小时英语语音，标注了接话与附和风格，以面对面交谈和电话录音为主，另含少量合成数据。_
- **[2025-12]** **otoSpeech 280h** - otoSpeech-full-duplex-280h: Full-Duplex Conversational Speech Dataset. [![Data-Link][im-data]](https://huggingface.co/datasets/otoearth/otoSpeech-full-duplex-280h) 🧩
  - _280 小时双人英语分轨对话，采用 CC BY 4.0 许可，下载需申请访问。_
- **[2025-11] [Findings of EMNLP 2025]** **InteractSpeech** - InteractSpeech: A Speech Dialogue Interaction Corpus for Spoken Dialogue Model. [![Website-Link][im-web]](https://aclanthology.org/2025.findings-emnlp.424/) [![Docs-Link][im-docs]](https://interactspeech.github.io/) [![Data-Link][im-data]](https://huggingface.co/datasets/1f/interactspeech) 🧩
  - _语料包含约 112 小时合成英语对话和 38 小时真实语音。公开数据集含文本、时间戳与交互标注，不含音频。_
- **[2025-09]** **MagicHub Dual-Track Conversations** - Open-Source Full-Duplex Conversational Datasets for Natural and Interactive Speech Synthesis. [![arXiv-2509.04093](https://img.shields.io/badge/arXiv--2509.04093-b31b1b.svg)](https://arxiv.org/abs/2509.04093) [![Website-Link][im-web]](https://magichub.com/datasets/multi-stream-spontaneous-conversation-training-datasets_chinese/) [![Data-Link][im-data]](https://magichub.com/datasets/multi-stream-spontaneous-conversation-training-datasets_english/) 🧩
  - _两套语料共 15 小时中英文自然对话，每位说话人独立录音并保留分轨。_
- **[2025-09]** **Easy Turn Trainset** - Easy Turn: Integrating Acoustic and Linguistic Modalities for Robust Turn-Taking in Full-Duplex Spoken Dialogue Systems. [![arXiv-2509.23938](https://img.shields.io/badge/arXiv--2509.23938-b31b1b.svg)](https://arxiv.org/abs/2509.23938) [![Code-GitHub][im-code]](https://github.com/ASLP-lab/Easy-Turn) [![Data-Link][im-data]](https://huggingface.co/datasets/ASLP-lab/Easy-Turn-Trainset) 🧩
  - _约 1,145 小时真人录音与合成语音，含转写及完整、未完、附和、等待四类轮次标签。_
- **[2025-08]** **EChat-200K** - OSUM-EChat: Enhancing End-to-End Empathetic Spoken Chatbot via Understanding-Driven Spoken Dialogue. [![arXiv-2508.09600](https://img.shields.io/badge/arXiv--2508.09600-b31b1b.svg)](https://arxiv.org/abs/2508.09600) 📄
  - _OSUM-EChat 使用约 20 万段共情对话，输入以合成语音为主，也包含真人录音。数据集页面尚未提供训练文件。_
- **[2025-06]** **Seamless Interaction** - Seamless Interaction: Dyadic Audiovisual Motion Modeling and Large-Scale Dataset. [![arXiv-2506.22554](https://img.shields.io/badge/arXiv--2506.22554-b31b1b.svg)](https://arxiv.org/abs/2506.22554) [![Data-Link][im-data]](https://huggingface.co/datasets/facebook/seamless-interaction) 🧩
  - _超过 4,000 小时的面对面交互录像，同时记录语音与非言语行为。_
- **[2024-07] [LREC 2026]** **J-CHAT** - J-CHAT: Japanese Large-scale Spoken Dialogue Corpus for Spoken Dialogue Language Modeling. [![arXiv-2407.15828](https://img.shields.io/badge/arXiv--2407.15828-b31b1b.svg)](https://arxiv.org/abs/2407.15828) [![Website-Link][im-web]](https://aclanthology.org/2026.lrec-1.444/) [![Data-Link][im-data]](https://huggingface.co/datasets/sarulab-speech/J-CHAT) 🧩
  - _来自 YouTube 与播客的 7.6 万小时日语对话。访问需同意仅作符合日本《著作权法》第 30 条之 4 的非商业用途。_
- **[2024-07] [SLT 2024]** **Emilia** - Emilia: An Extensive, Multilingual, and Diverse Speech Dataset for Large-Scale Speech Generation. [![arXiv-2407.05361](https://img.shields.io/badge/arXiv--2407.05361-b31b1b.svg)](https://arxiv.org/abs/2407.05361) [![Code-GitHub][im-code]](https://github.com/open-mmlab/Amphion) [![Data-Link][im-data]](https://huggingface.co/datasets/Amphion/Emilia-Dataset) 🧩
  - _原版 Emilia 含六种语言、超过 10.1 万小时的真实场景录音，由 Emilia-Pipe 筛选。下载需接受访问条款。_
- **[2023-08]** **Expresso** - EXPRESSO: A Benchmark and Analysis of Discrete Expressive Speech Resynthesis. [![arXiv-2308.05725](https://img.shields.io/badge/arXiv--2308.05725-b31b1b.svg)](https://arxiv.org/abs/2308.05725) [![Data-Link][im-data]](https://speechbot.github.io/expresso/) 🧩
  - _四位演员录制表现力朗读语音和涵盖 26 种风格的双通道即兴对话，数据采用 CC BY-NC 4.0 许可。_
- **[2023-03] [Science Advances]** **CANDOR** - The CANDOR corpus: Insights from a large multimodal dataset of naturalistic conversation. [![HF-Dataset][im-dataset]](https://huggingface.co/datasets/betterup/candor-tabular) [![Data-Link][im-data]](https://huggingface.co/datasets/betterup/candor-raw) 🧩
  - _陌生人之间的双人即兴视频通话。原始音视频和表格数据均需经 BetterUp 审批。_
- **[2022-07]** **DailyTalk** - DailyTalk: Spoken Dialogue Dataset for Conversational Text-to-Speech. [![arXiv-2207.01063](https://img.shields.io/badge/arXiv--2207.01063-b31b1b.svg)](https://arxiv.org/abs/2207.01063) [![Code-GitHub][im-code]](https://github.com/keonlee9420/DailyTalk) 🧩
  - _两位演员录制了由 DailyDialog 改编的 2,541 段对话，保留情感、对话行为与话题标注。_
- **[2022-03]** **MagicData-RAMC** - Open Source MagicData-RAMC: A Rich Annotated Mandarin Conversational(RAMC) Speech Dataset. [![arXiv-2203.16844](https://img.shields.io/badge/arXiv--2203.16844-b31b1b.svg)](https://arxiv.org/abs/2203.16844) [![Data-Link][im-data]](https://www.openslr.org/123/) 🧩
  - _663 位说话人的 180 小时普通话自发对话，含人工转写，采用 CC BY-NC-ND 4.0 许可。_
- **[2005-01]** **AMI** - AMI Meeting Corpus. [![Website-Link][im-web]](https://groups.inf.ed.ac.uk/ami/corpus/) [![Data-Link][im-data]](https://groups.inf.ed.ac.uk/ami/download/) 🧩
  - _带标注的多方会议音视频语料。_
- **[2004-12]** **Fisher** - Fisher English Training Speech. [![Website-Link][im-web]](https://catalog.ldc.upenn.edu/LDC2005S13) [![Data-Link][im-data]](https://catalog.ldc.upenn.edu/LDC2004S13) 🧩
  - _两部分共含 11,699 段双通道英语电话对话，需取得 LDC 许可。_
- **[1997-08]** **Switchboard** - Switchboard-1 Release 2. [![Data-Link][im-data]](https://catalog.ldc.upenn.edu/LDC97S62) 🧩
  - _约 2,400 段英语电话对话，两位说话人分轨录制，需取得 LDC 许可。_

<a id="data-synthetic"></a>
### 合成双工与 S2S 数据

- **[2026-12] [NeurIPS 2026]** **SitCom** - SitCom: Scaling Egocentric Multi-Party Spoken Dialogue for Situated Communication Assistance. [![arXiv-2612.11378](https://img.shields.io/badge/arXiv--2612.11378-b31b1b.svg)](https://arxiv.org/abs/2612.11378) [![Website-Link][im-web]](https://hs-yn.github.io/SitCom/) [![Code-GitHub][im-code]](https://github.com/HS-YN/SitCom) [![Data-Link][im-data]](https://huggingface.co/datasets/yhytoto12/SitCom-Bench) 🧩
  - _15,816 小时空间渲染合成对话配合 144 小时真实录音。SitCom-Bench 含 4,173 道人工核验问题，其中部分仅基于提问前已发生的对话作答。_
- **[2026-12]** **EmiliaDuplex** - Multilingual Two-Channel Speech and Asynchronous Delegation Data for AmphionLive. [![Website-Link][im-web]](https://emiliaduplex.github.io/) [![HF-Dataset][im-dataset]](https://huggingface.co/datasets/AmphionLive/EmiliaDuplex-Compact) [![Data-Link][im-data]](https://huggingface.co/datasets/AmphionLive/EmiliaDuplex) 🧩
  - _约合成 5.58 万小时，过滤后保留 4.65 万小时用于训练。十种语言的委派会话将双轨语音与粘贴文本、工具调用和进度消息对齐。Compact 版仅保留用户侧音频。_
- **[2026-08] [ACM MM 2026]** **WildTurn** - Enabling Proactive Spoken Turns via a Generalized Style-Aware Full-Duplex Framework. [![arXiv-2608.28630](https://img.shields.io/badge/arXiv--2608.28630-b31b1b.svg)](https://arxiv.org/abs/2608.28630) [![Blog-Link][im-blog]](https://qwenaudio.github.io/en/blog/turn-taking/) 📄
  - _约 2,981 小时英语语音，标注了接话与附和风格，以面对面交谈和电话录音为主，另含少量合成数据。_
- **[2025-11] [Findings of EMNLP 2025]** **InteractSpeech** - InteractSpeech: A Speech Dialogue Interaction Corpus for Spoken Dialogue Model. [![Website-Link][im-web]](https://aclanthology.org/2025.findings-emnlp.424/) [![Docs-Link][im-docs]](https://interactspeech.github.io/) [![Data-Link][im-data]](https://huggingface.co/datasets/1f/interactspeech) 🧩
  - _语料包含约 112 小时合成英语对话和 38 小时真实语音。公开数据集含文本、时间戳与交互标注，不含音频。_
- **[2025-10]** **UltraVoice** - UltraVoice: Scaling Fine-Grained Style-Controlled Speech Conversations for Spoken Dialogue Models. [![arXiv-2510.22588](https://img.shields.io/badge/arXiv--2510.22588-b31b1b.svg)](https://arxiv.org/abs/2510.22588) [![Data-Link][im-data]](https://huggingface.co/datasets/tutu0604/UltraVoice) 🧩
  - _超过 830 小时合成语音，包含情感、语速、音量、口音、语言及组合风格的控制指令。_
- **[2025-09]** **Easy Turn Trainset** - Easy Turn: Integrating Acoustic and Linguistic Modalities for Robust Turn-Taking in Full-Duplex Spoken Dialogue Systems. [![arXiv-2509.23938](https://img.shields.io/badge/arXiv--2509.23938-b31b1b.svg)](https://arxiv.org/abs/2509.23938) [![Code-GitHub][im-code]](https://github.com/ASLP-lab/Easy-Turn) [![Data-Link][im-data]](https://huggingface.co/datasets/ASLP-lab/Easy-Turn-Trainset) 🧩
  - _约 1,145 小时真人录音与合成语音，含转写及完整、未完、附和、等待四类轮次标签。_
- **[2025-08]** **EChat-200K** - OSUM-EChat: Enhancing End-to-End Empathetic Spoken Chatbot via Understanding-Driven Spoken Dialogue. [![arXiv-2508.09600](https://img.shields.io/badge/arXiv--2508.09600-b31b1b.svg)](https://arxiv.org/abs/2508.09600) 📄
  - _OSUM-EChat 使用约 20 万段共情对话，输入以合成语音为主，也包含真人录音。数据集页面尚未提供训练文件。_
- **[2025-04] [NAACL 2025]** **Behavior-SD** - Behavior-SD: Behaviorally Aware Spoken Dialogue Generation with Large Language Models. [![Website-Link][im-web]](https://aclanthology.org/2025.naacl-long.484/) [![Data-Link][im-data]](https://huggingface.co/datasets/yhytoto12/behavior-sd) 🧩
  - _2,164 小时合成对话，标注了接话、打断、填充词与附和。_
- **[2024-09]** **VoiceAssistant-400K** - VoiceAssistant-400K speech question-answering dataset. [![Data-Link][im-data]](https://huggingface.co/datasets/gpt-omni/VoiceAssistant-400K) 🧩
  - _已发布的训练集含 470,054 条样本，提供问题音频、文本与 SNAC 编码的回答。_
- **[2024-09]** **InstructS2S-200K** - LLaMA-Omni: Seamless Speech Interaction with Large Language Models. [![arXiv-2409.06666](https://img.shields.io/badge/arXiv--2409.06666-b31b1b.svg)](https://arxiv.org/abs/2409.06666) [![Data-Link][im-data]](https://huggingface.co/datasets/ICTNLP/InstructS2S-200K) 🧩
  - _LLaMA-Omni 使用基于 Alpaca 和 UltraChat 合成的 20 万条语音指令样本。供 LLaMA-Omni 和 LLaMA-Omni 2 使用的公开版本也包含多轮对话。_

<a id="data-pipelines"></a>
### 数据处理管线

- **[2026-03]** **Sommelier** - Sommelier: Scalable Open Multi-turn Audio Pre-processing for Full-duplex Speech Language Models. [![arXiv-2603.25750](https://img.shields.io/badge/arXiv--2603.25750-b31b1b.svg)](https://arxiv.org/abs/2603.25750) [![Code-GitHub][im-code]](https://github.com/naver-ai/sommelier) 🧩
  - _通过说话人分离、重叠处理和多套 ASR 系统的集成，整理适合双工训练的多轮语音。_
- **[2024-04] [NeurIPS 2024]** **CoVoMix** - CoVoMix: Advancing Zero-Shot Speech Generation for Human-like Multi-talker Conversations. [![arXiv-2404.06690](https://img.shields.io/badge/arXiv--2404.06690-b31b1b.svg)](https://arxiv.org/abs/2404.06690) [![Code-GitHub][im-code]](https://github.com/vivian556123/NeurIPS2024-CoVoMix) 🧩
  - _将对话文本转为各说话人的语义令牌，再通过流匹配声学模型合成含重叠的语音。已发布代码，未提供训练权重。_

<a id="building-blocks"></a>
## 🧱 底层组件（边界区）

交互系统依赖的组件——本身不是完整交互模型。便于导航；不做穷尽收录。

<a id="bb-codec"></a>
### 语音 Tokenizer 与 Codec

- **[2026-01]** **Qwen3-TTS-Tokenizer** - Qwen3 TTS speech tokenizer. [![Code-GitHub][im-code]](https://github.com/QwenLM/Qwen3-TTS) [![HF-Model][im-hf]](https://huggingface.co/Qwen/Qwen3-TTS-Tokenizer-12Hz) 🔓
  - _`Qwen3-TTS-Tokenizer-12Hz` 使用 16 个码本，以每秒 12.5 帧的速率编码语音。_
- **[2025-03]** **BiCodec** - BiCodec single-stream speech codec for Spark-TTS. [![Code-GitHub][im-code]](https://github.com/SparkAudio/Spark-TTS) [![HF-Model][im-hf]](https://huggingface.co/SparkAudio/Spark-TTS-0.5B/tree/main/BiCodec) 🔓
  - _Spark-TTS 使用单流编码，包含两类 token：语义 token 表示内容，定长全局 token 表示说话人属性。_
- **[2025-02]** **X-Codec2** - X-Codec2 speech codec. [![HF-Model][im-hf]](https://huggingface.co/HKUSTAudio/xcodec2) 🔓
  - _改进的 X-Codec 族 tokenizer，用于 SLM。_
- **[2024-10]** **GLM-4-Voice tokenizer** - Tokenizer stack from GLM-4-Voice. [![Code-GitHub][im-code]](https://github.com/THUDM/GLM-4-Voice) [![HF-Model][im-hf]](https://huggingface.co/zai-org/glm-4-voice-tokenizer) 🔓
  - _随 GLM-4-Voice 发布的语音 tokenizer。_
- [⭐️] **[2024-09]** **Mimi** - Moshi: a speech-text foundation model for real-time dialogue. [![arXiv-2410.00037](https://img.shields.io/badge/arXiv--2410.00037-b31b1b.svg)](https://arxiv.org/abs/2410.00037) [![Code-GitHub][im-code]](https://github.com/kyutai-labs/moshi) [![HF-Model][im-hf]](https://huggingface.co/kyutai/mimi) 🔓
  - _所引 Moshi 技术报告介绍了配套的 Mimi 因果流式音频编解码器，每秒处理 12.5 帧。_
- **[2024-08]** **WavTokenizer** - Acoustic codec / tokenizer for speech LMs. [![Code-GitHub][im-code]](https://github.com/jishengpeng/WavTokenizer) [![HF-Model][im-hf]](https://huggingface.co/novateur/WavTokenizer) 🔓
  - _面向生成式语音模型的紧凑 wav tokenizer。_
- **[2024-07]** **CosyVoice S3** - CosyVoice S3 speech tokenizer / codec. [![Code-GitHub][im-code]](https://github.com/FunAudioLLM/CosyVoice) [![HF-Model][im-hf]](https://huggingface.co/FunAudioLLM/CosyVoice-300M) 🔓
  - _CosyVoice TTS 谱系中的 tokenizer 组件。_
- **[2024-06]** **DASB** - DASB - Discrete Audio and Speech Benchmark. [![arXiv-2406.14294](https://img.shields.io/badge/arXiv--2406.14294-b31b1b.svg)](https://arxiv.org/abs/2406.14294) [![Website-Link][im-web]](https://poonehmousavi.github.io/DASB-website/) [![Code-GitHub][im-code]](https://github.com/speechbrain/benchmarks) 🧩
  - _基于 SpeechBrain 的评测代码与排行榜，用于比较离散 token 在语音、音乐和通用音频任务中的表现。_
- **[2024-02]** **SNAC** - Multi-scale neural audio codec. [![Code-GitHub][im-code]](https://github.com/hubertsiuzdak/snac) [![HF-Model][im-hf]](https://huggingface.co/hubertsiuzdak/snac_24khz) 🔓
  - _多分辨率 codec，常见于开源 TTS/SLM 栈。_
- **[2024-02]** **Codec-SUPERB** - Codec-SUPERB: An In-Depth Analysis of Sound Codec Models. [![arXiv-2402.13071](https://img.shields.io/badge/arXiv--2402.13071-b31b1b.svg)](https://arxiv.org/abs/2402.13071) [![Code-GitHub][im-code]](https://github.com/voidful/Codec-SUPERB) 🧩
  - _比较语音 codec/tokenizer 的评测套件。_
- **[2023-08]** **SpeechTokenizer** - SpeechTokenizer: Unified Speech Tokenizer for Speech Large Language Models. [![arXiv-2308.16692](https://img.shields.io/badge/arXiv--2308.16692-b31b1b.svg)](https://arxiv.org/abs/2308.16692) [![Code-GitHub][im-code]](https://github.com/ZhangXInFD/SpeechTokenizer) [![HF-Model][im-hf]](https://huggingface.co/OpenMOSS-Team/SpeechTokenizer) 🔓
  - _监督语义 token + 声学残差 tokenization。_
- **[2023-06]** **DAC** - Descript Audio Codec. [![Code-GitHub][im-code]](https://github.com/descriptinc/descript-audio-codec) [![HF-Model][im-hf]](https://huggingface.co/descript/dac_24khz) 🔓
  - _Descript 高质量神经音频 codec。_
- **[2022-10]** **EnCodec** - High Fidelity Neural Audio Compression. [![arXiv-2210.13438](https://img.shields.io/badge/arXiv--2210.13438-b31b1b.svg)](https://arxiv.org/abs/2210.13438) [![Code-GitHub][im-code]](https://github.com/facebookresearch/encodec) [![HF-Model][im-hf]](https://huggingface.co/facebook/encodec_24khz) 🔓
  - _广泛使用的 RVQ 音频 codec 基线。_

<a id="bb-tts"></a>
### 流式 TTS

- **[2026-10]** **MAI-Voice-2.1** - Microsoft MAI-Voice-2.1 and MAI-Voice-2.1-Flash. [![Blog-Link][im-blog]](https://microsoft.ai/news/our-first-streaming-transcription-model/) [![Docs-Link][im-docs]](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/mai-voices) 🔒
  - _两款模型均支持 23 种语言，即时声音克隆需获准使用。Flash 可通过 Azure Speech 和 Voice Live 接入，微软称其生成 45 秒音频的延迟为 150 毫秒。_
- **[2026-03]** **Voxtral TTS** - Voxtral TTS. [![arXiv-2603.25551](https://img.shields.io/badge/arXiv--2603.25551-b31b1b.svg)](https://arxiv.org/abs/2603.25551) [![HF-Model][im-hf]](https://huggingface.co/mistralai/Voxtral-4B-TTS-2603) [![Docs-Link][im-docs]](https://docs.mistral.ai/studio/audio/overview) 🔓
  - _文本转语音组件，区别于负责实时转写的 Voxtral Realtime。开放权重限非商业用途。_
- **[2026-01]** **Qwen3-TTS** - Qwen3 text-to-speech models. [![Code-GitHub][im-code]](https://github.com/QwenLM/Qwen3-TTS) [![HF-Model][im-hf]](https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base) [![Blog-Link][im-blog]](https://qwen.ai/blog?id=qwen3tts-0115) 🔓
  - _2026 年 1 月发布 0.6B 和 1.7B 流式模型权重。1.7B 的 CustomVoice 和 VoiceDesign 版本支持通过指令控制声音。_
- **[2025-12]** **VibeVoice-Realtime** - VibeVoice realtime TTS. [![Code-GitHub][im-code]](https://github.com/microsoft/VibeVoice) [![HF-Model][im-hf]](https://huggingface.co/microsoft/VibeVoice-Realtime-0.5B) 🔓
  - _VibeVoice-Realtime-0.5B 接收流式文本，仅合成单人语音，区别于支持多人的长音频版本。_
- **[2025-09]** **FireRedTTS-2** - FireRedTeam TTS 2. [![Code-GitHub][im-code]](https://github.com/FireRedTeam/FireRedTTS2) [![HF-Model][im-hf]](https://huggingface.co/FireRedTeam/FireRedTTS2) 🔓
  - _FireRedChat 全双工栈中的 TTS 组件。_
- **[2025-07]** **Kyutai TTS** - Kyutai streaming TTS models. [![Website-Link][im-web]](https://kyutai.org/next/tts) [![Code-GitHub][im-code]](https://github.com/kyutai-labs/delayed-streams-modeling) [![HF-Model][im-hf]](https://huggingface.co/kyutai/tts-1.6b-en_fr) 🔓
  - _英法双语模型让音频流相对文本流延后，因此无需等到全文到齐即可开始合成语音。_
- **[2025-05]** **EAR-TTS** - EAR TTS Streaming Synthesis for Duplex Pipelines. [![Code-GitHub][im-code]](https://github.com/NVIDIA/NeMo) [![Docs-Link][im-docs]](https://docs.nvidia.com/nemo/speech/nightly/speechlm2/models.html) 🧩
  - _NeMo 双工语音流水线中的流式 TTS 组件。_
- **[2025-03]** **Spark-TTS** - Spark-TTS: An Efficient LLM-Based Text-to-Speech Model with Single-Stream Decoupled Speech Tokens. [![arXiv-2503.01710](https://img.shields.io/badge/arXiv--2503.01710-b31b1b.svg)](https://arxiv.org/abs/2503.01710) [![Code-GitHub][im-code]](https://github.com/SparkAudio/Spark-TTS) [![HF-Model][im-hf]](https://huggingface.co/SparkAudio/Spark-TTS-0.5B) 🔓
  - _Spark-TTS 结合 BiCodec 和 Qwen2.5，公开权重仅限非商业使用。_
- **[2025-03]** **Sesame CSM** - Sesame Conversational Speech Model. [![Code-GitHub][im-code]](https://github.com/SesameAILabs/csm) [![HF-Model][im-hf]](https://huggingface.co/sesame/csm-1b) [![Blog-Link][im-blog]](https://www.sesame.com/journal/crossing-the-uncanny-valley-of-voice) 🧩
  - _CSM-1B 于 2025 年 3 月 13 日发布。代码公开；权重需登录 Hugging Face 并同意共享账户信息后方可自动获准下载。_
- **[2025-03]** **Orpheus** - Orpheus TTS / speech LM. [![Code-GitHub][im-code]](https://github.com/canopyai/Orpheus-TTS) [![HF-Model][im-hf]](https://huggingface.co/canopylabs/orpheus-3b-0.1-ft) 🧩
  - _推理代码公开。Orpheus 3B 的预训练和微调权重均需在 Hugging Face 申请访问，申请自动获批。_
- **[2024-12]** **CosyVoice 2/3** - FunAudioLLM CosyVoice 2 and 3 streaming TTS. [![Code-GitHub][im-code]](https://github.com/FunAudioLLM/CosyVoice) [![HF-Model][im-hf]](https://huggingface.co/FunAudioLLM/CosyVoice2-0.5B) 🔓
  - _强力开源流式/零样本 TTS 谱系。_
- **[2024-10]** **F5-TTS** - F5-TTS flow-matching TTS. [![Code-GitHub][im-code]](https://github.com/SWivid/F5-TTS) [![HF-Model][im-hf]](https://huggingface.co/SWivid/F5-TTS) 🔓
  - _流行的开源非自回归 TTS 基线。_

<a id="bb-asr"></a>
### 流式 ASR

- **[2026-10]** **MAI-Transcribe-2-Streaming** - Microsoft MAI-Transcribe-2-Streaming. [![Blog-Link][im-blog]](https://microsoft.ai/news/our-first-streaming-transcription-model/) [![Docs-Link][im-docs]](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/mai-transcribe-2-streaming) 🔒
  - _Azure 公开预览版，支持 60 种语言的流式转写。微软在 10 月 1 日发布时称，首个中间转写结果的延迟略高于 100 毫秒。_
- **[2026-02]** **Voxtral Realtime** - Mistral Voxtral Realtime streaming speech recognition. [![HF-Model][im-hf]](https://huggingface.co/mistralai/Voxtral-Mini-4B-Realtime-2602) [![Blog-Link][im-blog]](https://mistral.ai/news/voxtral-transcribe-2) 🔓
  - _2026 年 2 月 4 日发布的 4B 流式转写模型，支持调节延迟；区别于批量转写型号 Voxtral Mini Transcribe V2。_
- **[2026-02]** **Moonshine v2** - Useful Sensors Moonshine v2 efficient ASR. [![Code-GitHub][im-code]](https://github.com/usefulsensors/moonshine) [![HF-Model][im-hf]](https://huggingface.co/moonshine-ai/moonshine-streaming-small) 🔓
  - _面向端侧的开源 ASR。_
- **[2026-01]** **Qwen3-ASR** - Qwen3 automatic speech recognition. [![Code-GitHub][im-code]](https://github.com/QwenLM/Qwen3-ASR) [![HF-Model][im-hf]](https://huggingface.co/Qwen/Qwen3-ASR-1.7B) [![Blog-Link][im-blog]](https://qwen.ai/blog?id=qwen3asr) 🔓
  - _0.6B 和 1.7B 两款模型均支持流式与离线语音识别，覆盖 30 种语言和 22 种中文方言。_
- **[2026-01]** **Nemotron Speech Streaming** - NVIDIA Nemotron streaming speech recognition. [![Code-GitHub][im-code]](https://github.com/NVIDIA-NeMo/Speech) [![HF-Model][im-hf]](https://huggingface.co/nvidia/nemotron-speech-streaming-en-0.6b) 🔓
  - _面向 Agent 的 NVIDIA 流式 ASR/语音模型。_
- **[2025-10]** **Deepgram Flux** - Deepgram Flux STT with integrated turn detection. [![Blog-Link][im-blog]](https://deepgram.com/blog/introducing-flux-conversational-speech-recognition) [![Docs-Link][im-docs]](https://developers.deepgram.com/docs/flux/feature-overview) 🔒
  - _2025 年 10 月 1 日发布。由同一流式模型转写语音，并结合声学和语义上下文判断轮次结束。_
- **[2025-06]** **Kyutai STT** - Kyutai streaming speech-to-text. [![Website-Link][im-web]](https://kyutai.org/next/stt) [![Code-GitHub][im-code]](https://github.com/kyutai-labs/delayed-streams-modeling) [![HF-Model][im-hf]](https://huggingface.co/kyutai/stt-1b-en_fr) 🔓
  - _1B 英法双语模型内置语义语音活动检测，2.6B 流式模型仅支持英语。_
- **[2025-01]** **FireRedASR** - FireRedTeam ASR models. [![Code-GitHub][im-code]](https://github.com/FireRedTeam/FireRedASR) [![HF-Model][im-hf]](https://huggingface.co/FireRedTeam/FireRedASR-AED-L) 🔓
  - _FireRedASR-AED-L 权重于 2025 年 1 月 24 日发布，FireRedASR-LLM-L 于 2 月 17 日发布，均早于 FireRedChat。_
- **[2024-07]** **SenseVoice** - FunAudioLLM SenseVoice ASR. [![Code-GitHub][im-code]](https://github.com/FunAudioLLM/SenseVoice) [![HF-Model][im-hf]](https://huggingface.co/FunAudioLLM/SenseVoiceSmall) 🔓
  - _多语种 ASR，含情感/事件标签。_
- **[2022-09]** **Whisper** - Robust Speech Recognition via Large-Scale Weak Supervision. [![arXiv-2212.04356](https://img.shields.io/badge/arXiv--2212.04356-b31b1b.svg)](https://arxiv.org/abs/2212.04356) [![Code-GitHub][im-code]](https://github.com/openai/whisper) [![HF-Model][im-hf]](https://huggingface.co/openai/whisper-large) 🔓
  - _无处不在的开源 ASR；流式需分块/VAD 封装。_
- **[2022-06]** **Paraformer** - Paraformer: Fast and Accurate Parallel Transformer for Non-autoregressive End-to-End Speech Recognition. [![arXiv-2206.08317](https://img.shields.io/badge/arXiv--2206.08317-b31b1b.svg)](https://arxiv.org/abs/2206.08317) [![Code-GitHub][im-code]](https://github.com/modelscope/FunASR) [![HF-Model][im-hf]](https://huggingface.co/funasr/paraformer-zh) 🔓
  - _2022 年 6 月的论文提出了采用并行解码的非自回归语音识别模型。FunASR 提供中文模型权重。_

<a id="bb-vad"></a>
### VAD 与轮次检测

- **[2026-12]** **Qwen-Audio-3.1-Jev-Tiny** - Qwen-Audio-Jev: A Unified Interface for Audio Decisions. [![arXiv-2610.21614](https://img.shields.io/badge/arXiv--2610.21614-b31b1b.svg)](https://arxiv.org/abs/2610.21614) [![Code-GitHub][im-code]](https://github.com/QwenAudio/Qwen-Audio-Jev) [![HF-Model][im-hf]](https://huggingface.co/FunAudioLLM/Qwen-Audio-3.1-Jev-Tiny) [![Blog-Link][im-blog]](https://qwenaudio.github.io/blog/qwen-audio-jev/) 🔓
  - _10 月论文，12 月 3 日公布开放权重。Tiny 版支持流式语音活动检测与滚动信噪比估计，不生成对话或语音。_
- **[2026-12]** **Fish Audio ATD** - Fish Audio Automatic Turn Detection Technical Report. [![arXiv-2612.21921](https://img.shields.io/badge/arXiv--2612.21921-b31b1b.svg)](https://arxiv.org/abs/2612.21921) [![Code-GitHub][im-code]](https://github.com/fishaudio/fish-realtime) [![HF-Model][im-hf]](https://huggingface.co/fishaudio/realtime1-mini-atd) 🔓
  - _每次读取 320 ms 用户音频和播放标记。早期句末信号可触发预生成，用户续说则丢弃草稿；另区分附和与打断。_
- **[2026-11]** **SAVA** - Semantic Acoustic Voice Activity: Streaming Speech and End-of-Turn Detection. [![Code-GitHub][im-code]](https://github.com/inworld-ai/sava) [![HF-Model][im-hf]](https://huggingface.co/inworld/sava) [![Blog-Link][im-blog]](https://inworld.ai/blog/introducing-sava) 🔓
  - _同一流式网络分别估计是否有语音、当前话轮是否结束两个概率，短暂停顿不必触发回复。_
- **[2026-10]** **XTurnix** - XTurnix: Large-Scale Self-Supervised Turn Control through Two-State Binary Decisions. [![arXiv-2610.04400](https://img.shields.io/badge/arXiv--2610.04400-b31b1b.svg)](https://arxiv.org/abs/2610.04400) [![Code-GitHub][im-code]](https://github.com/xcc-zach/xturnix) [![HF-Model][im-hf]](https://huggingface.co/xcczach/xturnix-pt) 🔓
  - _紧凑文本轮次控制器，状态条件 keep/start/stop 动作，在 550 万自监督样例上预训练。_
- **[2026-10]** **VoxTurn** - VoxTurn: Answering Several Turn-Taking Questions in One Pass with One Model. [![arXiv-2610.21150](https://img.shields.io/badge/arXiv--2610.21150-b31b1b.svg)](https://arxiv.org/abs/2610.21150) [![Website-Link][im-web]](https://swagshaw.github.io/voxturn/) [![HF-Model][im-hf]](https://huggingface.co/AustinXiao/voxturn) [![Docs-Link][im-docs]](https://huggingface.co/AustinXiao/voxturn/blob/main/voxturn.py) 🧩
  - _一次前向计算判断话轮是否结束及打断意图。公开内容包括推理代码、LoRA 权重、投影层和打分头，需另行下载开放的 Qwen3-ASR 主干。_
- **[2026-10]** **Tyger** - Tyger: Open-Weight Streaming ASR with Full-Duplex Turn Control. [![Website-Link][im-web]](https://www.nineninesix.ai/) [![Code-GitHub][im-code]](https://github.com/nineninesix-ai/tyger-s2s) [![HF-Model][im-hf]](https://huggingface.co/nineninesix/tyger) 🔓
  - _Nemotron 流式 ASR 加 14M 因果 GRU，每 80 ms 判定句末/打断/附和；tyger-s2s 为配套本地语音智能体栈。_
- **[2026-08]** **X2-Turn** - X2-Turn: Frame-Synchronous Dual-Head Modeling for Joint Streaming ASR and Turn State Prediction. [![arXiv-2608.10878](https://img.shields.io/badge/arXiv--2608.10878-b31b1b.svg)](https://arxiv.org/abs/2608.10878) [![Code-GitHub][im-code]](https://github.com/X-Square-Robot/X2-Turn) [![HF-Model][im-hf]](https://huggingface.co/x-square-robot/X2-Turn-4B-0812) 🔓
  - _流式转写中英文语音，每 80 毫秒判断静默、仍在发言、话轮结束或附和。_
- **[2026-04]** **TurnSense** - TurnSense and TurnSense 1.1: Three-Class Semantic Turn Detection for Chinese and English Speech Interaction. [![Code-GitHub][im-code]](https://github.com/Bairong-Xdynamics/TurnSense) [![HF-Model][im-hf]](https://huggingface.co/brgroup/TurnSense) 🔓
  - _将输入分为完整、未完或无效三类。1.1 版增强英文轮次判断，是否打断由应用决定。_
- **[2026-03]** **SoulX-Duplug** - SoulX-Duplug: Plug-and-Play Streaming State Prediction Module for Realtime Full-Duplex Speech Conversation. [![arXiv-2603.14877](https://img.shields.io/badge/arXiv--2603.14877-b31b1b.svg)](https://arxiv.org/abs/2603.14877) [![Code-GitHub][im-code]](https://github.com/Soul-AILab/SoulX-Duplug) [![HF-Model][im-hf]](https://huggingface.co/Soul-AILab/SoulX-Duplug-0.6B) 🔓
  - _逐块转写输入语音，提示系统何时可以接话。插件本身不生成语音回复。_
- **[2025-11]** **Parakeet-Realtime-EOU** - NVIDIA Parakeet realtime end-of-utterance. [![Code-GitHub][im-code]](https://github.com/NVIDIA-NeMo/Speech) [![HF-Model][im-hf]](https://huggingface.co/nvidia/parakeet_realtime_eou_120m-v1) 🔓
  - _NeMo / Parakeet 线的实时句末检测模型。_
- **[2025-10]** **Deepgram Flux** - Deepgram Flux STT with integrated turn detection. [![Blog-Link][im-blog]](https://deepgram.com/blog/introducing-flux-conversational-speech-recognition) [![Docs-Link][im-docs]](https://developers.deepgram.com/docs/flux/feature-overview) 🔒
  - _2025 年 10 月 1 日发布。由同一流式模型转写语音，并结合声学和语义上下文判断轮次结束。_
- **[2025-09]** **Smart Turn v3** - Pipecat Smart Turn v3: Semantic End-of-Turn Detection. [![Code-GitHub][im-code]](https://github.com/pipecat-ai/smart-turn) [![HF-Model][im-hf]](https://huggingface.co/pipecat-ai/smart-turn-v3) [![Blog-Link][im-blog]](https://www.daily.co/blog/announcing-smart-turn-v3-with-cpu-inference-in-just-12ms/) 🔓
  - _使用 Whisper Tiny 编码器根据最长 8 秒的音频判断话轮是否结束，另用 VAD 检测停顿。_
- **[2025-09]** **EasyTurn** - Easy Turn: Integrating Acoustic and Linguistic Modalities for Robust Turn-Taking in Full-Duplex Spoken Dialogue Systems. [![arXiv-2509.23938](https://img.shields.io/badge/arXiv--2509.23938-b31b1b.svg)](https://arxiv.org/abs/2509.23938) [![Code-GitHub][im-code]](https://github.com/ASLP-lab/Easy-Turn) [![HF-Model][im-hf]](https://huggingface.co/ASLP-lab/Easy-Turn) 🔓
  - _结合声学和语言线索，区分话轮完整、话轮未完、附和与请求等待四种状态。_
- **[2025-06]** **NAC Endpointer** - Streaming Endpointer for Spoken Dialogue using Neural Audio Codecs and Label-Delayed Training. [![arXiv-2506.07081](https://img.shields.io/badge/arXiv--2506.07081-b31b1b.svg)](https://arxiv.org/abs/2506.07081) 📄
  - _以神经音频编码特征和延迟标签训练流式端点检测器。_
- **[2025-05]** **TEN VAD** - TEN Framework voice activity detection. [![Code-GitHub][im-code]](https://github.com/TEN-framework/ten-vad) [![HF-Model][im-hf]](https://huggingface.co/TEN-framework/ten-vad) 🔓
  - _TEN 对话框架中的 VAD 模块。_
- **[2025-03]** **SpeculativeETD** - Speculative End-Turn Detector for Efficient Speech Chatbot Assistant. [![arXiv-2503.23439](https://img.shields.io/badge/arXiv--2503.23439-b31b1b.svg)](https://arxiv.org/abs/2503.23439) 📄
  - _端侧/云端协同结束轮检测，服务双工流水线。_
- **[2024-12]** **LiveKit Turn Detector** - LiveKit Turn Detector: Semantic Turn-Taking Model. [![Code-GitHub][im-code]](https://github.com/livekit/agents/tree/main/livekit-plugins/livekit-plugins-turn-detector) [![HF-Model][im-hf]](https://huggingface.co/livekit/turn-detector) [![Blog-Link][im-blog]](https://livekit.com/blog/using-a-transformer-to-improve-end-of-turn-detection) [![Docs-Link][im-docs]](https://docs.livekit.io/agents/logic/turns/turn-detector/) 🔓
  - _公开权重根据转写文本判断话轮是否结束。LiveKit 已弃用该插件，改用另一款直接处理音频的检测器。_
- [⭐️] **[2022-05]** **VAP** - Voice Activity Projection: Self-supervised Learning of Turn-taking Events. [![arXiv-2205.09812](https://img.shields.io/badge/arXiv--2205.09812-b31b1b.svg)](https://arxiv.org/abs/2205.09812) [![Website-Link][im-web]](https://github.com/ErikEkstedt/VAP/tree/main/example/checkpoints) [![Code-GitHub][im-code]](https://github.com/ErikEkstedt/VAP) 🔓
  - _预测未来语音活动以判断话轮交接。作者的双通道实现附带训练好的权重，每位说话人对应一路音频。_
- **[2021-01]** **Silero VAD** - Silero Voice Activity Detection. [![Website-Link][im-web]](https://github.com/snakers4/silero-vad/tree/master/src/silero_vad/data) [![Code-GitHub][im-code]](https://github.com/snakers4/silero-vad) 🔓
  - _许多语音 Agent 流水线的默认轻量 VAD。_

<a id="bb-aec"></a>
### 回声消除与说话人分离

- **[2025-09]** **FireRedChat pVAD** - FireRedChat personalized / duplex VAD. [![Code-GitHub][im-code]](https://github.com/FireRedTeam/FireRedChat) [![HF-Model][im-hf]](https://huggingface.co/FireRedTeam/FireRedChat-pvad) 🔓
  - _面向自托管全双工语音栈的 pVAD 组件。_
- **[2025-07]** **Streaming Sortformer** - Streaming Sortformer: Speaker Cache-Based Online Speaker Diarization with Arrival-Time Ordering. [![arXiv-2507.18446](https://img.shields.io/badge/arXiv--2507.18446-b31b1b.svg)](https://arxiv.org/abs/2507.18446) [![Code-GitHub][im-code]](https://github.com/NVIDIA-NeMo/Speech) [![HF-Model][im-hf]](https://huggingface.co/nvidia/diar_streaming_sortformer_4spk-v2) 🔓
  - _流式标注每段语音的说话人及起止时间，不输出分离后的音轨。_
- **[2024-09] [Interspeech'24]** **WeSep** - WeSep: A Scalable and Flexible Toolkit Towards Generalizable Target Speaker Extraction. [![arXiv-2409.15799](https://img.shields.io/badge/arXiv--2409.15799-b31b1b.svg)](https://arxiv.org/abs/2409.15799) [![Website-Link][im-web]](https://www.modelscope.cn/datasets/wenet/wesep_pretrained_models) [![Code-GitHub][im-code]](https://github.com/wenet-e2e/wesep) 🔓
  - _从重叠语音中提取指定说话人的声音。所附 BSRNN 权重对应 2024 年的纯音频方案，并不覆盖工具包中所有模型。_
- **[2011-05]** **WebRTC APM** - WebRTC Audio Processing Module (AEC/NS/AGC). [![Website-Link][im-web]](https://lists.w3.org/Archives/Public/public-webrtc/2011May/0022.html) [![Code-Link][im-source]](https://webrtc.googlesource.com/src/+/refs/heads/main/modules/audio_processing/) [![Docs-Link][im-docs]](https://webrtc.googlesource.com/src/+/refs/heads/main/modules/audio_processing/g3doc/audio_processing_module.md) 🧩
  - _日期指 WebRTC 源码首次公开。APM 提供回声消除、降噪和自动增益控制，也可独立于 WebRTC 使用。_

<a id="bb-serving"></a>
### 推理服务与传输

- **[2026-06]** **SGLang-Omni** - SGLang serving for omni / speech models. [![Website-Link][im-web]](https://pypi.org/project/sglang-omni/) [![Code-GitHub][im-code]](https://github.com/sgl-project/sglang-omni) [![Blog-Link][im-blog]](https://www.sglang.io/blog/omni-interactive-runtime) 🧩
  - _用于快速 Omni/语音服务的 SGLang 运行时。_
- **[2025-11]** **vLLM-Omni** - vLLM-Omni Technical Report: A Unified Serving Runtime for Omni-Modality Generation. [![arXiv-2610.09307](https://img.shields.io/badge/arXiv--2610.09307-b31b1b.svg)](https://arxiv.org/abs/2610.09307) [![Code-GitHub][im-code]](https://github.com/vllm-project/vllm-omni) [![Blog-Link][im-blog]](https://vllm.ai/blog/2025-11-30-vllm-omni) 🧩
  - _全模态服务运行时于 2025 年 11 月 30 日发布，技术报告于 2026 年 10 月 7 日公开。_
- **[2025-09]** **NeMo Voice Agent** - NVIDIA NeMo voice agent recipes / runtime. [![Code-GitHub][im-code]](https://github.com/NVIDIA-NeMo/labs-Voice-Agent) [![Docs-Link][im-docs]](https://docs.nvidia.com/nemo/labs-voice-agent/about/release-notes) 🧩
  - _基于 Pipecat 的运行时，串联流式语音识别、说话人标注、大模型推理和语音合成。2025 年 9 月首次发布，2026 年 8 月迁至独立仓库。_
- **[2025-05]** **NeMo SpeechLM2 Duplex** - NeMo SpeechLM2: SALM, DuplexS2S, DuplexSTT and EAR TTS Recipes. [![Code-GitHub][im-code]](https://github.com/NVIDIA/NeMo) [![Docs-Link][im-docs]](https://docs.nvidia.com/nemo/speech/nightly/speechlm2/models.html) 🧩
  - _NeMo 双工 S2S/STT 流水线与语音语言智能体配方。_
- **[2025-02]** **FastRTC** - FastRTC: Interactive Audio/Video Transport for Agents. [![Code-GitHub][im-code]](https://github.com/gradio-app/fastrtc) 🧩
  - _语音智能体的交互音视频传输与回调层。_
- **[2024-09]** **moshi-server** - Kyutai Moshi realtime server. [![Code-GitHub][im-code]](https://github.com/kyutai-labs/moshi) 🧩
  - _官方 Moshi 全双工会话服务端。_
- **[2024-08]** **TEN** - TEN Framework / TEN Agent: Realtime Multimodal Agents. [![Code-GitHub][im-code]](https://github.com/TEN-framework/ten-framework) 🧩
  - _可组合实时多模态智能体框架与参考智能体。_
- **[2024-05]** **Pipecat** - Pipecat: Composable Realtime Voice & Multimodal Agent Framework. [![Code-GitHub][im-code]](https://github.com/pipecat-ai/pipecat) [![Docs-Link][im-docs]](https://docs.pipecat.ai/overview/introduction) 🧩
  - _可组合实时语音与多模态智能体流水线框架。_
- **[2021-07]** **LiveKit** - LiveKit WebRTC Server and Realtime Transport. [![Code-GitHub][im-code]](https://github.com/livekit/livekit) [![Docs-Link][im-docs]](https://docs.livekit.io/transport/) 🧩
  - _在参与者之间传输音频、视频和数据。用于编排语音流水线的 Agents SDK 另列。_

<a id="bb-audio-understanding"></a>
### 音频理解（语音→文本）

- **[2026-10]** **Apriel Voice 27B Preview** - Apriel Voice 27B Preview: An Open Model for Speech, Reasoning, and Tool Use. [![arXiv-2610.40738](https://img.shields.io/badge/arXiv--2610.40738-b31b1b.svg)](https://arxiv.org/abs/2610.40738) [![HF-Model][im-hf]](https://huggingface.co/ServiceNow-AI/Apriel-Voice-27B-preview) 🔓
  - _将语音映射到 Gemma 4 主干，生成文本或结构化工具调用。轮次控制和语音合成由应用层负责。_
- **[2026-06]** **Audio-Interaction** - Audio Interaction Model. [![arXiv-2606.05121](https://img.shields.io/badge/arXiv--2606.05121-b31b1b.svg)](https://arxiv.org/abs/2606.05121) [![Website-Link][im-web]](https://xzf-thu.github.io/Audio-Interaction/) [![Code-GitHub][im-code]](https://github.com/xzf-thu/Audio-Interaction) [![HF-Model][im-hf]](https://huggingface.co/zhifeixie/AudioInteraction) [![Data-Link][im-data]](https://huggingface.co/datasets/zhifeixie/StreamAudio-2M) 🔓
  - _EIP 所用的流式交互主干根据连续音频块选择静默或开始文本回复。单独使用时输出文本，不合成语音。_
- **[2025-11]** **Step-Audio-R1** - Step-Audio-R1 Technical Report. [![arXiv-2511.15848](https://img.shields.io/badge/arXiv--2511.15848-b31b1b.svg)](https://arxiv.org/abs/2511.15848) [![Code-GitHub][im-code]](https://github.com/stepfun-ai/Step-Audio-R1) [![HF-Model][im-hf]](https://huggingface.co/stepfun-ai/Step-Audio-R1) 🧩
  - _初代 R1 接收语音或文本并输出文本，下载权重需接受访问条件。后续的 R1.1 权重见 Mind-Paced Speaking 条目。_
- **[2025-10]** **Mind-Paced Speaking / Step-Audio R1.1** - Mind-Paced Speaking: A Dual-Brain Approach to Real-Time Reasoning in Spoken Language Models. [![arXiv-2510.09592](https://img.shields.io/badge/arXiv--2510.09592-b31b1b.svg)](https://arxiv.org/abs/2510.09592) [![Code-GitHub][im-code]](https://github.com/stepfun-ai/Step-Audio-R1) [![HF-Model][im-hf]](https://huggingface.co/stepfun-ai/Step-Audio-R1.1) 🔓
  - _推理与措辞两个角色共享 LLM 权重。2026 年 1 月发布的 Step-Audio R1.1 接收音频或文本、输出文本，语音播报另需 TTS。_
- **[2025-07]** **Audio Flamingo 3** - NVIDIA Audio Flamingo 3. [![Code-GitHub][im-code]](https://github.com/NVIDIA/audio-flamingo) [![HF-Model][im-hf]](https://huggingface.co/nvidia/audio-flamingo-3) 🔓
  - _NVIDIA 音频理解 LALM。_
- **[2025-02]** **Phi-4 Multimodal** - Microsoft Phi-4 Multimodal. [![HF-Model][im-hf]](https://huggingface.co/microsoft/Phi-4-multimodal-instruct) 🔓
  - _含音频理解的小尺寸多模态模型。_
- **[2025-02]** **Ola** - Ola omni / audio understanding model. [![Code-GitHub][im-code]](https://github.com/Ola-Omni/Ola) [![HF-Model][im-hf]](https://huggingface.co/THUdyh/Ola-7b) 🔓
  - _开源 Omni 风格理解模型，用于音视频栈。_
- **[2024-12]** **Megrez-3B-Omni** - Megrez Omni audio-visual understanding. [![Code-GitHub][im-code]](https://github.com/infinigence/Infini-Megrez-Omni) [![HF-Model][im-hf]](https://huggingface.co/Infinigence/Megrez-3B-Omni) 🔓
  - _Megrez 线的 Omni 理解模型。_
- **[2024-10]** **Ichigo** - Ichigo. [![Code-GitHub][im-code]](https://github.com/homebrewltd/ichigo) [![HF-Model][im-hf]](https://huggingface.co/Menlo/Ichigo-llama3.1-s-instruct-v0.4) 🔓
  - _输出为文本的能力需要另配 TTS 才能形成语音闭环。_
- **[2024-07]** **Qwen2-Audio** - Qwen2-Audio Technical Report. [![arXiv-2407.10759](https://img.shields.io/badge/arXiv--2407.10759-b31b1b.svg)](https://arxiv.org/abs/2407.10759) [![Code-GitHub][im-code]](https://github.com/QwenLM/Qwen2-Audio) [![HF-Model][im-hf]](https://huggingface.co/Qwen/Qwen2-Audio-7B) 🔓
  - _强力开源音频→文本 LALM 基线。_
- **[2024-06]** **Ultravox** - Ultravox speech-aware LLM (understanding). [![Code-GitHub][im-code]](https://github.com/fixie-ai/ultravox) [![HF-Model][im-hf]](https://huggingface.co/fixie-ai/ultravox-v0_2) 🔓
  - _语音→文本 LLM，常外接 TTS。_
- **[2023-10]** **SLAM-LLM** - SLAM-LLM / SLAM-Omni research framework. [![Code-GitHub][im-code]](https://github.com/X-LANCE/SLAM-LLM) 🧩
  - _是多个 recipe 的集合，不能统一标记为一个已完成全双工 checkpoint。_
- **[2023-10]** **SALMONN** - SALMONN: Towards Generic Hearing Abilities for Large Language Models. [![arXiv-2310.13289](https://img.shields.io/badge/arXiv--2310.13289-b31b1b.svg)](https://arxiv.org/abs/2310.13289) [![Code-GitHub][im-code]](https://github.com/bytedance/SALMONN) [![HF-Model][im-hf]](https://huggingface.co/tsinghua-ee/SALMONN-7B) 🔓
  - _早期有影响力的开源音频大模型（字节）。_

<a id="bb-platforms"></a>
### 托管 Voice Agent 平台

- **[2025-06]** **Cartesia Line** - Cartesia Line Voice Agent SDK. [![Code-GitHub][im-code]](https://github.com/cartesia-ai/line) [![Docs-Link][im-docs]](https://docs.cartesia.ai/line/sdk/overview) 🧩
  - _SDK：后台工具在语音打断后仍可继续。_
- **[2025-05]** **Azure Voice Live** - Microsoft Azure Voice Live API. [![Blog-Link][im-blog]](https://devblogs.microsoft.com/foundry/whats-new-in-microsoft-foundry-ignite-2026/) [![Docs-Link][im-docs]](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/voice-live-how-to) 🔒
  - _Foundry 语音智能体于 11 月正式可用。另有 `microsoft-realtime-flash-1` 预览版，接收语音和文本，经 Azure TTS 发声；它与 MAI Realtime 1 不同。_
- **[2025-03]** **Agora Conversational AI** - Agora conversational AI / RTC agent toolkit. [![Docs-Link][im-docs]](https://docs.agora.io/en/ai) 🔒
  - _基于 RTC 的对话式 AI 构建块。_
- **[2024-11]** **Twilio ConversationRelay** - Twilio ConversationRelay voice AI connector. [![Docs-Link][im-docs]](https://www.twilio.com/docs/voice/conversationrelay) 🔒
  - _Twilio 电话中继接入 LLM/语音流水线。_
- **[2024-11]** **ElevenAgents** - ElevenLabs conversational / agent platform. [![Docs-Link][im-docs]](https://elevenlabs.io/docs/eleven-agents/overview) 🔒
  - _ElevenLabs 对话式语音 Agent 平台。_
- **[2024-09]** **Deepgram Voice Agent** - Deepgram Voice Agent API. [![Website-Link][im-web]](https://deepgram.com/blog/voice-agent-api-generally-available) [![Blog-Link][im-blog]](https://deepgram.com/blog/introducing-ai-voice-agent-api) [![Docs-Link][im-docs]](https://developers.deepgram.com/docs/voice-agent-llm-models) 🔒
  - _2024 年 9 月 19 日开放抢先体验，2025 年 6 月 16 日正式可用。STT–LLM–TTS 流水线支持托管大模型或自定义推理端点。_
- **[2024-08]** **Volcano RTC AI** - ByteDance Volcano Engine RTC AI. [![Docs-Link][im-docs]](https://docs.volcengine.com/docs/real-time-communication/integrate-end-to-end-real-time-speech-llm?lang=zh) 🔒
  - _火山 RTC AI，用于实时对话体验。_
- **[2024-05]** **Tencent TRTC AI** - Tencent TRTC conversational AI. [![Docs-Link][im-docs]](https://trtc.io/document/conversational-ai-overview?product=conversationalai) 🔒
  - _腾讯实时通信 AI Agent 能力。_
- **[2024-02]** **Retell** - Retell AI phone voice agents. [![Docs-Link][im-docs]](https://docs.retellai.com/get-started/quick-start) 🔒
  - _以电话为中心的语音 Agent 平台，支持工具调用。_
- **[2023-11]** **Vapi** - Vapi hosted voice agent platform. [![Docs-Link][im-docs]](https://docs.vapi.ai/quickstart/introduction) 🔒
  - _为电话/网页编排 STT/LLM/TTS 或 realtime 供应商。_


---

## ✍️ 引用

若本列表对你有帮助，请引用：

```bibtex
@misc{awesome_interactive_model_2026,
  title        = {Awesome Interactive Model: A Curated List of Voice and Omni Interactive Models},
  author       = {Shengbo Cai},
  year         = {2026},
  howpublished = {\url{https://github.com/Syclus123/Awesome-Interactive-Model}},
  note         = {Accessed: 2026-12-25}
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
