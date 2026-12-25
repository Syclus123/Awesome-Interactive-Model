# Awesome Interactive Model

<p align="center">
  <img src="assets/banner.png" alt="Awesome Interactive Model" width="100%"/>
</p>

<div align="center">

[![Awesome](https://awesome.re/badge.svg)](https://awesome.re)
[![PRs welcome](https://img.shields.io/badge/PRs-welcome-1B7DB2.svg)](CONTRIBUTING.md)
[![License: CC0-1.0](https://img.shields.io/badge/License-CC0_1.0-49566B.svg)](LICENSE)

How do **voice and Omni models** take turns, coordinate thinking and speaking, and act on requests?<br>
**601 curated entries** · Sources last reviewed 2026-12-25

**[简体中文](README_zh.md)** · [Contents](#contents) · [Survey](docs/survey.md) · [Full duplex](#full-duplex) · [Agents](#agentic) · [Benchmarks](#benchmarks) · [Datasets](#datasets)

</div>

## 📰 News & Updates

- **2026-12-23** — [MiniCPM-o 5.5](https://platform.modelbest.cn/console/docs/api/o5_5) adds native tool calls to duplex audio/video. The release covers API access and the [CPM-o Desktop](https://github.com/OpenBMB/CPM-o-Desktop) harness, not public 5.5 weights.
- **2026-12-19–22** — [LiveAct](https://arxiv.org/abs/2612.32383) delegates speech tasks, [Movens-Live](https://arxiv.org/abs/2612.33213) coordinates speech and motion, and [MiniSkydive](https://arxiv.org/abs/2612.35593) supports mid-action corrections. See [voice-driven computer use](#agentic-computer-use).
- **2026-12-18** — [GPT-Live-1.2](https://developers.openai.com/api/docs/models/gpt-live-1.2) accepts live video. [StepAudio 3 Realtime](https://platform.stepfun.ai/docs/en/announcements/stepaudio-3-release) goes GA; its preview ID is scheduled to retire Dec 31.
- **2026-12-16/17** — Google releases [Gemini Live 1 and Live Duplex 1](https://ai.google.dev/gemini-api/docs/live-api) with different turn policies. [Inkling Interaction](https://thinkingmachines.ai/news/inkling-interaction/) forks parallel tool and agent calls from the live stream.
- **2026-12-14** — [OpenAI Skydive](https://openai.com/index/meet-skydive/) launches on macOS, followed by Windows on Dec 18. This real-time computer-use agent (CUA) can start acting while you speak, follow corrections mid-task and give feedback through on-screen text and annotations.
- **2026-12-08/09** — [AmphionLive](https://arxiv.org/abs/2612.13684) releases a duplex front-end, [EmiliaDuplex](https://huggingface.co/datasets/AmphionLive/EmiliaDuplex) and a harness. [Sophon-Realtime v2](https://arxiv.org/abs/2612.12517) studies when to commit to an answer; [X-Live](https://arxiv.org/abs/2612.14829) separates speaking from task control.
- **2026-11** — [Qwen-Audio-3.1-Live](https://qwenaudio.github.io/blog/qwen-audio-3-1-live/) adds asynchronous delegation. [GPT-Live-1.1](https://developers.openai.com/api/docs/changelog) reaches the API; Hume [retires hosted EVI and Octave](https://dev.hume.ai/home/support/retired-voice-apis).
- **2026-10-19** 🎉 **Our work, Jarvis**, gives coordination a brain of its own through a dedicated harness that keeps realtime dialogue and background reasoning in sync for full-duplex Audio/Omni agents. [Paper](https://arxiv.org/abs/2610.23804) · [Code](https://github.com/AmphionTeam/Jarvis) · [Demo](https://amphionteam.github.io/Jarvis-Demo/)

<details>
<summary>Earlier updates</summary>

- **2026-10-15/16** — **GPT-Live-1.1** begins its product rollout. The GPT-Live-1 API adds **Decisions** delegation and **prompt-to-voice**.
- **2026-10-14** — xAI **Grok Voice 3.0** (`grok-voice-latest` now routes here; 2.0 deprecated).
- **2026-10** — Research wave: RUBATO, D2, DiffuPlex / Diffuplex, SteerablePlex, DuplexAgent-RSI, DuplexAct, VoxTurn, Tyger, ELLSA 2, PERSIST, and more.
- **2026-10-06** — Sesame agentic voice assistants with updated CSM.
- **2026-10-05** — Amazon **Nova 2.5 Sonic** GA (speech-to-speech realtime).
- **2026-09-10** — OpenAI **GPT-Live-1** API GA.
- **2026-09** — Realtime-Venus, Gander and Qwen-Audio-Agent explore background task execution during speech.

</details>

---

<a id="contents"></a>
## 📑 Contents

- 📚 [Surveys & Position Papers](#surveys)
  - [Spoken Language / Speech LLMs](#surveys-spoken)
  - [Full-Duplex & Turn-Taking](#surveys-duplex)
  - [Omni, Streaming & Proactive Agents](#surveys-omni-stream)
  - [Position & Perspective Papers](#positions)
  - [Influential Blogs & Announcements](#blogs)
  - [Tutorials & Primers](#tutorials)
  - [Related Awesome Lists](#related-lists)
- 🎙️ [1. Turn-based Speech & Omni LLMs](#turn-based)
  - [Speech Language Modeling Foundations](#early-speech-lm)
  - [End-to-End Spoken Dialogue Models](#e2e-speech-dialogue)
  - [Omni Models with Speech Generation](#omni-generation)
- 🔄 [2. Full-Duplex Interaction Models](#full-duplex)
  - [2.1 Engineered Sync (Controller / Cascade)](#duplex-engineered)
  - [2.2 Learned Sync: Multi-Stream / Dual-Channel](#duplex-multistream)
  - [2.3 Learned Sync: Time-Division / Chunk / State Tokens](#duplex-tdm)
  - [2.4 Documented Full Duplex (Sync Undisclosed)](#duplex-documented)
- 🧠 [3. Brain–Cerebellum Dual Systems](#dual-system)
  - [3.1 Concepts & Research Designs](#dual-concepts)
  - [3.2 Released Dual-System Models & Runtimes](#dual-open)
  - [3.3 Fast–Slow Cascades & Speculative Handoff](#dual-cascade)
  - [3.4 Closed Dual-System Products](#dual-closed)
- 💭 [4. Think-while-Listening / Speaking](#think-while)
- 🛠️ [5. Agentic Interactive Models & Harness](#agentic)
  - [5.1 Native Tool / RAG / Action Channels](#agentic-native)
  - [5.2 Interaction Harness & Runtimes](#agentic-harness)
  - [5.3 Voice Agent Frameworks & SDKs](#agentic-frameworks)
  - [5.4 Memory for Interactive Agents](#agentic-memory)
  - [5.5 Voice-Driven Computer Use](#agentic-computer-use)
- 👁️ [6. Streaming Omni & Proactive Vision](#streaming-omni)
  - [6.1 Streaming / Duplex Omni Assistants](#streaming-omni-assistants)
  - [6.2 Visual Response Timing & Proactive Commentary](#when-to-speak)
  - [6.3 Query-Driven Streaming Video QA](#streaming-video-qa)
- 🤖 [7. Embodied Interaction](#embodied)
  - [7.1 Full-Duplex Embodied Models](#embodied-duplex)
  - [7.2 Hierarchical & Fast–Slow Robot Control](#embodied-dual-vla)
  - [7.3 Mid-Task Interruption & Language Corrections](#embodied-interjections)
  - [7.4 Voice-Conditioned Actions](#embodied-instruction)
- 🔬 [8. Cross-Cutting Technical Themes](#cross-cutting)
  - [8.1 Turn-Taking, Backchannel & Interruption](#turn-taking-methods)
  - [8.2 Interaction Alignment & RL](#duplex-alignment)
  - [8.3 Expressive, Empathetic & Persona Control](#expressive)
  - [8.4 Simultaneous Speech Translation](#simul-s2st)
  - [8.5 Multi-Party Interaction](#multiparty)
  - [8.6 Low-Latency Decoding & Systems](#low-latency)
- 🏢 [Industry Landscape](#industry)
  - [OpenAI](#industry-openai)
  - [Google DeepMind](#industry-google)
  - [Alibaba / Qwen](#industry-alibaba)
  - [ByteDance / Seed](#industry-bytedance)
  - [Other Vendors](#industry-others)
- 📊 [Benchmarks & Evaluation](#benchmarks)
  - [Timing & Floor Management](#bench-timing)
  - [State Update & Recovery](#bench-state)
  - [Multi-Party](#bench-multiparty)
  - [Spoken Content Quality](#bench-content)
  - [Paralinguistics, Empathy & Role-Play](#bench-paraling)
  - [Voice Agents & Tool Use](#bench-agent)
  - [Proactivity](#bench-proactive)
  - [Omni & Streaming Video](#bench-omni)
  - [Arenas & Leaderboards](#bench-leaderboards)
  - [Evaluation Methodology](#bench-method)
- 💾 [Datasets](#datasets)
  - [Recorded Speech & Dialogue Corpora](#data-real)
  - [Synthetic Duplex & S2S Data](#data-synthetic)
  - [Data Pipelines](#data-pipelines)
- 🧱 [Building Blocks (Boundary)](#building-blocks)
  - [Speech Tokenizers & Codecs](#bb-codec)
  - [Streaming TTS](#bb-tts)
  - [Streaming ASR](#bb-asr)
  - [VAD & Turn Detection](#bb-vad)
  - [AEC & Speaker Separation](#bb-aec)
  - [Serving & Transport](#bb-serving)
  - [Audio Understanding (Speech→Text)](#bb-audio-understanding)
  - [Hosted Voice Agent Platforms](#bb-platforms)

---

## 🎯 Aim

This repository is a bilingual, continuously updated **atlas of Interactive Models** for speech and omni (audio–vision) agents. The list launched on 2026-10-06. A concise report on the taxonomy and open problems: [docs/survey.md](docs/survey.md).

**Interaction** here means the joint control of:

| Axis | Question |
|------|----------|
| **Content** | *What* to say or do |
| **Timing** | *When* to speak, listen, backchannel, or interrupt |
| **Task state** | *How* the underlying task progresses (tools, memory, embodiment) |

We distinguish this list from related awesome repos by:

1. Explicit coverage of **brain–cerebellum dual systems** and **agentic harness** runtimes.
2. An **openness status** on every entry (🔓 / 🧩 / 🔒 / 📄).
3. **Benchmarks grouped by interaction layer** (timing, state, agents, proactivity, …).
4. An **Industry Landscape** with dates and verified deprecations (as of 2026-12-25).

Related lists and references: [Awesome-Full-Duplex-SDM](https://github.com/Ruiqi-Yan/Awesome-Full-Duplex-SDM), [WavChat](https://github.com/jishengpeng/WavChat), [Speech-Trident](https://github.com/ga642381/speech-trident), [Awesome-Audio-LLM](https://github.com/AudioLLMs/Awesome-Audio-LLM), [Awesome-Streaming-Video-Understanding](https://github.com/sotayang/Awesome-Streaming-Video-Understanding).

> **Not an evolution ladder.** Categories describe *compositional roles* (how timing/sync, think/speak, and effects are arranged). Cascades, end-to-end duplex, dual systems, and harnessed agents can coexist and compose.

---

## 📖 Definitions & Terminology

| Term | Meaning in this list |
|------|----------------------|
| **Streaming** | Incremental I/O (tokens/audio frames). Alone ≠ full duplex. |
| **Realtime** | Low perceived latency; product term—check whether duplex is native. |
| **Barge-in** | User can interrupt the system mid-utterance; system should stop or adapt. |
| **Native full-duplex** | One model (or tightly coupled multi-stream net) jointly models listen+speak timelines. |
| **System full-duplex** | A controller processes new input during playback and can decide to keep speaking, yield or adapt. A cascade alone is not enough. |
| **Documented full duplex** | A source confirms simultaneous listening and speaking but does not disclose how synchronization works. |
| **Omni** | Multimodal (typically audio+vision±text) with shared interaction timeline. |
| **Proactive** | The model decides whether and when to intervene without a new prompt. A standing instruction may already exist. |
| **Harness** | Runtime around the front-end model: tools, context, permissions, task state, result injection. |
| **Voice-driven computer use** | Speech can steer actions on screen. Feedback may be text or annotations; spoken output is not implied. |
| **Thinker–Talker** | Intra-model split: semantic backbone vs speech decoder. **≠** dual-system. |
| **Brain–Cerebellum / Dual-system** | Concurrent fast front-end + slow back-end with result feedback into the live turn. |

### Three common divisions of labour

```text
(A) Thinker–Talker (intra-model)
  Audio ──► [Thinker / LLM] ──► [Talker / speech decoder] ──► Audio
  Same model family; semantic vs acoustic modules. Not dual-system.

(B) Brain–Cerebellum (dual-system, concurrent)
  Mic ──► [Cerebellum / fast Talker] ──► Speaker
              ▲ result inject / control
              └── [Brain / slow Reasoner / Agent / Tools]

(C) Engineered cascade with concurrent turn control
  Mic ──► VAD/Turn ──► ASR ──► LLM ──► TTS ──► Speaker
           (controller keeps listening during playback)
```

### Design axes (how we classify)

1. **Who controls timing?** Engineered controller vs learned policy.
2. **How are thinking and speaking scheduled?** Think-then-speak · think-while-listen/speak · async dual-system.
3. **What can the model affect?** Speech only · tools/task state (harness) · physical actions (embodied).
4. **Modality:** speech-only vs audio–visual Omni.

```mermaid
flowchart TB
  root["Interactive Models: Voice and Omni"]
  root --> s1["1 Turn-based Speech and Omni LLMs"]
  root --> s2["2 Full-Duplex Interaction"]
  root --> s3["3 Brain-Cerebellum Dual Systems"]
  root --> s4["4 Think-while-Listening and Speaking"]
  root --> s5["5 Agentic Models and Harness"]
  root --> s6["6 Streaming Omni and Proactive Vision"]
  root --> s7["7 Embodied Interaction"]
  s2 --> s2a["Engineered sync"]
  s2 --> s2b["Learned: multi-stream"]
  s2 --> s2c["Learned: TDM / chunk / state tokens"]
  s2 --> s2d["Documented behaviour, sync undisclosed"]
```

---

## 📊 Evaluation Dimensions

| Interaction layer | What is measured | Example benchmarks | Input setting |
|-------------------|------------------|--------------------|---------------|
| Timing & floor | Barge-in, backchannel, turn latency | Full-Duplex-Bench, TurnBench v2 | Streaming trials / recorded speaker tracks |
| State update | Mid-turn corrections, memory, unfinished reports | EchoChain, DuplexLedger, Joi-Bench-Task | Duplex dialogue / simulated interventions |
| Multi-party | Addressee, overlap, authority | Duplex-MPE, μ-Bench | Multiple speakers / reactive simulated users |
| Spoken content | Instruction following, knowledge | VoiceBench | Spoken prompts; content scoring |
| Spoken dialogue | Understanding, reasoning and oral conversation | URO-Bench | Speech-to-speech, including multi-turn trials |
| Paralinguistics | Emotion, persona, empathy | SD-Eval, VoxDialogue | Speech |
| Voice agents | Tool arguments, task completion, selective cancellation | τ-Voice, AsyncVoiceBench | Simulated caller / recorded turns with delayed tools |
| Computer use | Stop or redirect actions; check the resulting app state | DuplexCUA-Bench | Recorded and synthesized speech over live applications |
| Voice proactivity | Is an intervention warranted? | ProVoice-Bench | Audio and digital context |
| Visual proactivity | Intervene on time or stay silent | Omni-Life, LiveProBench | Streaming video, including no-response trials |
| Omni / video | React to events while listening or speaking | AV-DuplexBench, DuplexWorld-Omni | Fixed replay / responsive simulated worlds |

Report **audio provenance**, **output modality** and **interaction protocol** separately. A closed-loop simulation can be full duplex without using human speech.

### Dual-system quick contrast

| System | Front-end (cerebellum) | Back-end (brain) | What flows back | Public availability |
|--------|------------------------|------------------|-----------------|------------------|
| GPT-Live-1.2 | Voice + optional WebRTC video | Responses or client agent | Backend updates and results | 🔒 API |
| Gemini Live Duplex 1 | Continuous voice + 1 FPS video | Bundled reasoning model | Tool results during dialogue | 🔒 API |
| Inkling Interaction | 200 ms micro-turns | Direct tools or multiple backend sessions | Parallel branches merge into the live stream | 🔒 Preview |
| Qwen-Audio-3.1-Live | Interleaved audio / assistant state | Responses or client agent | Server-managed delivery or client updates keyed by `delegation_id` | 🔒 API |
| AmphionLive / Sage-Interaction | Duplex speech / audiovisual front-end | Pluggable agent / task model | Progress or results re-enter the conversation | 🔓 Front-ends; backend separate |
| Jarvis | Pluggable Audio / Omni front-end | Worker plus coordination policy | Task version and playback checks before delivery | 🧩 Harness |
| Realtime-Venus / Gander | Duplex speech or audiovisual model | Asynchronous agent | Task events and results | 🔓 Front-ends; 🧩 runtimes |
| MoshiRAG / KAME | Moshi-based speech LM | Retriever / oracle | Reference text for the ongoing reply | 🔓 Front-ends |
| SALMONN-duo | Duplex speech LM | Asynchronous reasoner | Reasoning and tool results | 📄 Research report |
| Thinker–Talker (contrast) | N/A — *intra-model* semantic vs acoustic split | — | Not dual-system | — |

**Delegation is directional.** [GPT-Live-1.2](https://developers.openai.com/api/docs/guides/live-delegation) can send up to the last 15 seconds of the latest caller turn **to** an audio-capable Responses model. Set `include_input_audio` at session creation (off by default). For [Qwen Live](https://help.aliyun.com/zh/model-studio/qwen-audio-live), distinguish the service ID `qwen-audio-3.1-live` from the duplex front-end `qwen-audio-4.0-realtime-preview`.

### Harness capability sketch

| Capability | Native tool channel | External harness | Voice-agent SDK |
|------------|--------------------|------------------|-----------------|
| Tools while speaking | Model emits tool tokens / side channel | Runtime pauses / multiplexes | Framework adapters |
| Task state & permissions | Often implicit | Explicit ledger / ACL | App-defined |
| Result injection | Model-conditioned | Message types into front-end | Callbacks / events |
| Evidence to check | Model card or API contract | Runtime source or event protocol | SDK documentation |

---

## 🏷️ Legend

<strong>601 curated entries</strong> (🔓 open weights: 174, 🧩 code / data / limited access: 203, 🔒 closed API / product: 89, 📄 paper / demo only: 135). Latest source review: 2026-12-25.

| Icon | Status |
|------|--------|
| 🔓 | Ungated weights for the named model or component, including standalone adapters. Check base-model and license requirements. |
| 🧩 | Code, runtime, data or other released resources; also used for gated or incomplete checkpoints |
| 🔒 | Closed API / product |
| 📄 | Paper or demo only; no verified public release |
| ⭐️ | Especially influential or representative |

Badges: ![arXiv](https://img.shields.io/badge/arXiv-b31b1b.svg) ![Website](https://img.shields.io/badge/Website-blue.svg) ![Code](https://img.shields.io/badge/Code-green.svg) ![HF](https://img.shields.io/badge/HF-yellow.svg) ![Blog](https://img.shields.io/badge/Blog-orange.svg) ![Docs](https://img.shields.io/badge/Docs-lightgrey.svg)

Entries are sorted **newest first** within each section. Dates refer to the paper or release described, not necessarily the current API or checkpoint. Counts include papers, datasets and software, with each ID counted once across sections.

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
## 📚 Surveys & Position Papers

Surveys, taxonomies, and position papers that map spoken dialogue, full-duplex SLMs, omni models, streaming video, and interactive agents.

<a id="surveys-spoken"></a>
### Spoken Language / Speech LLMs

- **[2026-11]** **Auditory Agency** - Voice Agents: From Auditory Intelligence to Auditory Agency. [![arXiv-2611.29465](https://img.shields.io/badge/arXiv--2611.29465-b31b1b.svg)](https://arxiv.org/abs/2611.29465) 📄
  - _Connects streaming speech and floor control to memory, tool execution and embodiment, asking when an agent can safely act and how it can recover from mistakes._
- **[2026-05]** **AudioReasoning** - A Survey of Audio Reasoning in Multimodal Foundation Models. [![arXiv-2605.21008](https://img.shields.io/badge/arXiv--2605.21008-b31b1b.svg)](https://arxiv.org/abs/2605.21008) 📄
  - _Survey of reasoning over audio beyond transcription-only QA._
- **[2025-04] [TMLR 2025]** **SLM Landscape** - On The Landscape of Spoken Language Models: A Comprehensive Survey. [![arXiv-2504.08528](https://img.shields.io/badge/arXiv--2504.08528-b31b1b.svg)](https://arxiv.org/abs/2504.08528) [![Website-Link][im-web]](https://openreview.net/forum?id=BvxaP3sVbA) 📄
  - _Compares speech-only models, joint speech–text models and text LMs equipped with speech encoders._
- **[2025-02]** **LLM-Meets-Speech** - When Large Language Models Meet Speech: A Survey on Integration Approaches. [![arXiv-2502.19548](https://img.shields.io/badge/arXiv--2502.19548-b31b1b.svg)](https://arxiv.org/abs/2502.19548) 📄
  - _Survey of how LLMs are integrated with speech understanding and generation._
- [⭐️] **[2024-11]** **WavChat** - WavChat: A Survey of Spoken Dialogue Models. [![arXiv-2411.13577](https://img.shields.io/badge/arXiv--2411.13577-b31b1b.svg)](https://arxiv.org/abs/2411.13577) [![Code-GitHub][im-code]](https://github.com/jishengpeng/WavChat) 🧩
  - _Compares cascaded and end-to-end spoken dialogue models, covering streaming, duplex interaction, training data and evaluation._
- **[2024-10] [ACL 2025]** **SpeechLM Survey** - Recent Advances in Speech Language Models: A Survey. [![arXiv-2410.03751](https://img.shields.io/badge/arXiv--2410.03751-b31b1b.svg)](https://arxiv.org/abs/2410.03751) [![Website-Link][im-web]](https://aclanthology.org/2025.acl-long.682/) [![Code-GitHub][im-code]](https://github.com/dreamtheater123/Awesome-SpeechLM-Survey) 🧩
  - _Reviews speech tokenizers, language models and vocoders, along with training and evaluation for end-to-end speech interaction._
- **[2024-10] [IEEE Journal of Selected Topics in Signal Processing]** **SpeechLLM Survey** - A Survey on Speech Large Language Models for Understanding. [![arXiv-2410.18908](https://img.shields.io/badge/arXiv--2410.18908-b31b1b.svg)](https://arxiv.org/abs/2410.18908) [![Website-Link][im-web]](https://doi.org/10.1109/JSTSP.2025.3640535) 📄
  - _Surveys speech understanding through feature extraction, cross-modal fusion and LLM inference._
- **[2024-02]** **AudioLM-Survey** - Towards audio language modeling -- an overview. [![arXiv-2402.13236](https://img.shields.io/badge/arXiv--2402.13236-b31b1b.svg)](https://arxiv.org/abs/2402.13236) 📄
  - _Earlier AudioLM-era survey useful as historical context._
- **[2023-08]** **Sparks-LAM** - Sparks of Large Audio Models: A Survey and Outlook. [![arXiv-2308.12792](https://img.shields.io/badge/arXiv--2308.12792-b31b1b.svg)](https://arxiv.org/abs/2308.12792) 📄
  - _Early large-audio-model survey that framed the post-AudioLM era._

<a id="surveys-duplex"></a>
### Full-Duplex & Turn-Taking

- **[2026-11]** **Auditory Agency** - Voice Agents: From Auditory Intelligence to Auditory Agency. [![arXiv-2611.29465](https://img.shields.io/badge/arXiv--2611.29465-b31b1b.svg)](https://arxiv.org/abs/2611.29465) 📄
  - _Connects streaming speech and floor control to memory, tool execution and embodiment, asking when an agent can safely act and how it can recover from mistakes._
- **[2026-09]** **RTVA-Eval** - Evaluating Real-Time Voice Agents: A Survey from Component Quality to Grounded Outcomes. [![arXiv-2609.30798](https://img.shields.io/badge/arXiv--2609.30798-b31b1b.svg)](https://arxiv.org/abs/2609.30798) [![Code-GitHub][im-code]](https://github.com/shivamnegi92/voice-agent-eval-corpus) [![Data-Link][im-data]](https://github.com/shivamnegi92/voice-agent-eval-corpus/releases/tag/v1.2.0) 🧩
  - _Covers timing, recovery, multi-party conduct and grounded task outcomes. The November v1.2.0 release includes the annotated literature corpus, reporting template and validator._
- **[2026-06] [EMNLP 2026 (Main)]** **DuplexSurvey** - A Survey of Full-Duplex Spoken Dialogue Systems: Architectural Hierarchy, Interaction Ontology, and Decision State Machine. [![arXiv-2606.19453](https://img.shields.io/badge/arXiv--2606.19453-b31b1b.svg)](https://arxiv.org/abs/2606.19453) [![Website-Link][im-web]](https://aclanthology.org/2026.emnlp-main.1126/) [![Code-GitHub][im-code]](https://github.com/MM-Speech/DuplexSurvey) 🧩
  - _Separates architecture from measured duplex behaviour. The EMNLP version is titled “Speaking While Listening: A Survey and Empirical Audit of Full-Duplex Spoken Dialogue Systems”._
- **[2026-04]** **HumDial-FDBench** - Full-Duplex Interaction in Spoken Dialogue Systems: A Comprehensive Study from the ICASSP 2026 HumDial Challenge. [![arXiv-2604.21406](https://img.shields.io/badge/arXiv--2604.21406-b31b1b.svg)](https://arxiv.org/abs/2604.21406) [![Data-Link][im-data]](https://huggingface.co/datasets/ASLP-lab/HumDial-FDBench) 🧩
  - _ICASSP 2026 HumDial's full-duplex track uses two-channel human recordings to test interruption and rejection across eight scenarios._
- **[2026-01] [ICASSP 2026]** **HumDial** - The ICASSP 2026 HumDial Challenge: Benchmarking Human-like Spoken Dialogue Systems in the LLM Era. [![arXiv-2601.05564](https://img.shields.io/badge/arXiv--2601.05564-b31b1b.svg)](https://arxiv.org/abs/2601.05564) [![Website-Link][im-web]](https://aslp-lab.github.io/HumDial-Challenge/) [![Code-GitHub][im-code]](https://github.com/ASLP-lab/Hum-Dial) 🧩
  - _Reports the tasks, data and results for the Emotional Intelligence and Full-Duplex Interaction tracks._
- [⭐️] **[2025-09]** **FD-SLM Survey** - From Turn-Taking to Synchronous Dialogue: A Survey of Full-Duplex Spoken Language Models. [![arXiv-2509.14515](https://img.shields.io/badge/arXiv--2509.14515-b31b1b.svg)](https://arxiv.org/abs/2509.14515) [![Code-GitHub][im-code]](https://github.com/elpsykongloo/FD-SLMs) 🧩
  - _Contrasts explicit synchronization mechanisms with synchronization learned end to end. The repository lists full-duplex models, datasets and benchmarks._
- **[2025-05] [IWSDS 2025]** **TurnTaking-Survey** - A Survey of Recent Advances on Turn-taking Modeling in Spoken Dialogue Systems. [![Website-Link][im-web]](https://aclanthology.org/2025.iwsds-1.27/) 📄
  - _Reviews turn-taking methods and corpora and highlights the lack of common benchmarks for comparing systems._
- **[2021-05] [Computer Speech & Language]** **Skantze Review** - Turn-taking in conversational systems and human-robot interaction: a review. [![Website-Link][im-web]](https://doi.org/10.1016/j.csl.2020.101178) 📄
  - _Classic CSL review of turn-taking cues, EOT, interruptions, and HRI._

<a id="surveys-omni-stream"></a>
### Omni, Streaming & Proactive Agents

- **[2026-06]** **Online Interactors / Awesome-Streaming-Video-Understanding** - Towards Online Interactors: A Comprehensive Survey on Streaming Video Understanding. [![Website-Link][im-web]](https://sotayang.github.io/Streaming_Video_Understanding_Survey.pdf) [![Code-GitHub][im-code]](https://github.com/sotayang/Awesome-Streaming-Video-Understanding) 🧩
  - _This preprint contrasts models that decide when to respond to live video with those that answer queries over long video streams._
- **[2026-03] [Findings of ACL 2026]** **Streaming-LLM** - From Static Inference to Dynamic Interaction: A Survey of Streaming Large Language Models. [![arXiv-2603.04592](https://img.shields.io/badge/arXiv--2603.04592-b31b1b.svg)](https://arxiv.org/abs/2603.04592) [![Website-Link][im-web]](https://aclanthology.org/2026.findings-acl.498/) [![Code-GitHub][im-code]](https://github.com/EIT-NLP/Awesome-Streaming-LLMs) 🧩
  - _Classifies text, speech and video models by whether they stream outputs only, process inputs sequentially or read and generate concurrently._
- **[2025-05]** **UMM Survey** - Unified Multimodal Understanding and Generation Models: Advances, Challenges, and Opportunities. [![arXiv-2505.02567](https://img.shields.io/badge/arXiv--2505.02567-b31b1b.svg)](https://arxiv.org/abs/2505.02567) 📄
  - _Survey of unified multimodal model architectures and training recipes._
- **[2025-05] [EMNLP 2025]** **LALM-Eval** - Towards Holistic Evaluation of Large Audio-Language Models: A Comprehensive Survey. [![arXiv-2505.15957](https://img.shields.io/badge/arXiv--2505.15957-b31b1b.svg)](https://arxiv.org/abs/2505.15957) [![Website-Link][im-web]](https://aclanthology.org/2025.emnlp-main.514/) [![Code-GitHub][im-code]](https://github.com/ckyang1124/LALM-Evaluation-Survey) 🧩
  - _Organizes audio-language evaluations into four areas: auditory processing; knowledge and reasoning; dialogue; and fairness, safety and trustworthiness._
- **[2025-03] [ACM TOIS]** **ProactiveConvAI** - Proactive Conversational AI: A Comprehensive Survey of Advancements and Opportunities. [![Website-Link][im-web]](https://doi.org/10.1145/3715097) 📄
  - _TOIS survey of proactivity in conversational agents (when/what to initiate)._
- **[2025-03]** **Agentic-LLM** - Agentic Large Language Models, a survey. [![arXiv-2503.23037](https://img.shields.io/badge/arXiv--2503.23037-b31b1b.svg)](https://arxiv.org/abs/2503.23037) 📄
  - _Broader agentic-LLM survey useful for tool-using voice agents._
- **[2025-02]** **SpeechTokens** - Recent Advances in Discrete Speech Tokens: A Review. [![arXiv-2502.06490](https://img.shields.io/badge/arXiv--2502.06490-b31b1b.svg)](https://arxiv.org/abs/2502.06490) 📄
  - _Survey of discrete speech tokens / codecs used by speech LMs._
- **[2024-12]** **Omni-MLLM** - From Specific-MLLMs to Omni-MLLMs: A Survey on MLLMs Aligned with Multi-modalities. [![arXiv-2412.11694](https://img.shields.io/badge/arXiv--2412.11694-b31b1b.svg)](https://arxiv.org/abs/2412.11694) 📄
  - _Survey of any-to-any / omni MLLMs spanning audio, vision, and text._
- **[2023-12]** **VidLLM Survey** - Video Understanding with Large Language Models: A Survey. [![arXiv-2312.17432](https://img.shields.io/badge/arXiv--2312.17432-b31b1b.svg)](https://arxiv.org/abs/2312.17432) 📄
  - _Foundational survey of video LLMs prior to streaming/proactive waves._

<a id="positions"></a>
### Position & Perspective Papers

- **[2026-07] [ICML 2026]** **Speech-First** - Position: The Text-Centric Bias in Foundation Models Must Be Revisited for a Speech-First Future. [![Website-Link][im-web]](https://proceedings.mlr.press/v306/piskala26a.html) 📄
  - _Argues for training foundation models on speech from the start instead of adding audio to text-pretrained systems._
- **[2026-07]** **Model-in-the-Middle** - The Model in the Middle: Toward AI-Native Real-Time Communication. [![arXiv-2607.25792](https://img.shields.io/badge/arXiv--2607.25792-b31b1b.svg)](https://arxiv.org/abs/2607.25792) 📄
  - _Argues the runtime/harness between users and models is a first-class object._
- **[2026-05]** **TML-Interaction-Small** - Interaction Models: A Scalable Approach to Human-AI Collaboration. [![Blog-Link][im-blog]](https://thinkingmachines.ai/blog/interaction-models/) 🔒
  - _The May 11 research preview describes time-aligned micro-turns and a background reasoning model. Distinct from December's Inkling Interaction._
- **[2025-02]** **Thoughtful-AI** - Interacting with Thoughtful AI. [![arXiv-2502.18676](https://img.shields.io/badge/arXiv--2502.18676-b31b1b.svg)](https://arxiv.org/abs/2502.18676) 📄
  - _Position on deliberate, thoughtful interaction rather than reflex replies._
- [⭐️] **[2024-10] [NeurIPS'24 Workshop]** **Talker-Reasoner** - Agents Thinking Fast and Slow: A Talker-Reasoner Architecture. [![arXiv-2410.08328](https://img.shields.io/badge/arXiv--2410.08328-b31b1b.svg)](https://arxiv.org/abs/2410.08328) [![Website-Link][im-web]](https://openreview.net/forum?id=xPhcP6rbI4) 📄
  - _Canonical fast Talker + slow Reasoner dual-system for conversational agents._
- **[2024-04]** **HC-ProactiveAgents** - Towards Human-centered Proactive Conversational Agents. [![arXiv-2404.12670](https://img.shields.io/badge/arXiv--2404.12670-b31b1b.svg)](https://arxiv.org/abs/2404.12670) 📄
  - _Human-centered view of when agents should initiate actions or speech._

<a id="blogs"></a>
### Influential Blogs & Announcements

- **[2026-09]** **Gemini 3.8 Live** - Introducing Gemini 3.8 Live and 3.8 Live Extended Thinking. [![Blog-Link][im-blog]](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-3-8-live-gemini-3-8-live-extended-thinking/) [![Docs-Link][im-docs]](https://ai.google.dev/gemini-api/docs/models/gemini-3.8-live) 🔒
  - _Two models reached general availability. Both support asynchronous tool calls; the Extended Thinking variant adds configurable reasoning levels._
- **[2026-08]** **TurnBench** - TurnBench: A Multi-Domain Benchmark for Turn-Taking Dynamics in Spoken Dialogue. [![arXiv-2608.25218](https://img.shields.io/badge/arXiv--2608.25218-b31b1b.svg)](https://arxiv.org/abs/2608.25218) [![Website-Link][im-web]](https://turnbench.sesame.com/#scoring-notice) [![Code-GitHub][im-code]](https://github.com/SesameAILabs/turnbench) [![HF-Dataset][im-dataset]](https://huggingface.co/datasets/mundo-ai/turn-benchmark-test) [![Blog-Link][im-blog]](https://www.sesame.com/journal/turnbench) [![Data-Link][im-data]](https://huggingface.co/datasets/mundo-ai/turn-benchmark-dev) 🧩
  - _About 30 hours of gated two-channel studio dialogue. December's v2 ranks by AUC at hidden decision points 200 ms after a speaker stops or a listener starts. Do not compare with v1 event recall._
- [⭐️] **[2026-07]** **GPT-Live-1** - GPT-Live 1: Native Full-Duplex Voice with Backend Delegation. [![Website-Link][im-web]](https://developers.openai.com/api/docs/deprecations) [![Blog-Link][im-blog]](https://developers.openai.com/api/docs/changelog) [![Docs-Link][im-docs]](https://developers.openai.com/api/docs/models/gpt-live-1) 🔒
  - _Audio/text front-end with Responses or client delegation. API GA 2026-09-10; `gpt-live-1` was deprecated on 2026-12-01 with shutdown scheduled for 2027-06-01._
- **[2026-05]** **TML-Interaction-Small** - Interaction Models: A Scalable Approach to Human-AI Collaboration. [![Blog-Link][im-blog]](https://thinkingmachines.ai/blog/interaction-models/) 🔒
  - _The May 11 research preview describes time-aligned micro-turns and a background reasoning model. Distinct from December's Inkling Interaction._
- **[2026-05]** **GPT-Realtime-2** - GPT Realtime 2 series update. [![Website-Link][im-web]](https://developers.openai.com/api/docs/deprecations) [![Docs-Link][im-docs]](https://developers.openai.com/api/docs/models/gpt-realtime-2) 🔒
  - _Configurable speech-to-speech reasoning. `gpt-realtime-2` was deprecated on 2026-12-01; shutdown is scheduled for 2027-06-01, with `gpt-realtime-2.1` recommended._
- [⭐️] **[2026-04]** **Seeduplex** - Doubao Seeduplex: Native Full-Duplex Speech Interaction Model. [![Blog-Link][im-blog]](https://research.doubao.com/en/seeduplex) 🔒
  - _ByteDance native full-duplex speech model for continuous bidirectional talk._
- **[2026-04]** **Qwen3.5-Omni** - Qwen3.5-Omni Technical Report. [![arXiv-2604.15804](https://img.shields.io/badge/arXiv--2604.15804-b31b1b.svg)](https://arxiv.org/abs/2604.15804) [![Docs-Link][im-docs]](https://www.alibabacloud.com/help/en/model-studio/qwen3-5-omni-plus-realtime) 🔒
  - _Alibaba documents function calling, web search and semantic interruption for the hosted Plus Realtime API. These features do not establish a full-duplex model architecture._
- **[2026-03]** **Gemini 3.1 Flash Live** - Build real-time conversational agents with Gemini 3.1 Flash Live. [![Blog-Link][im-blog]](https://blog.google/innovation-and-ai/technology/developers-tools/build-with-gemini-3-1-flash-live/) [![Docs-Link][im-docs]](https://ai.google.dev/gemini-api/docs/models/gemini-3.1-flash-live-preview) 🔒
  - _Google announced `gemini-3.1-flash-live-preview` for real-time voice and vision agents. This preview supports synchronous function calls only._
- [⭐️] **[2026-02]** **PersonaPlex** - PersonaPlex: Voice and Role Control for Full Duplex Conversational Speech Models. [![arXiv-2602.06053](https://img.shields.io/badge/arXiv--2602.06053-b31b1b.svg)](https://arxiv.org/abs/2602.06053) [![Website-Link][im-web]](https://research.nvidia.com/labs/adlr/personaplex/) [![Code-GitHub][im-code]](https://github.com/NVIDIA/personaplex) [![HF-Model][im-hf]](https://huggingface.co/nvidia/personaplex-7b-v1) 🧩
  - _Moshi-style dual-channel dialogue with text role prompts and audio voice prompts. Code is public; Hugging Face requires sign-in and acceptance of the NVIDIA Open Model License for weights._
- [⭐️] **[2025-09]** **Qwen3-Omni** - Qwen3-Omni Technical Report. [![arXiv-2509.17765](https://img.shields.io/badge/arXiv--2509.17765-b31b1b.svg)](https://arxiv.org/abs/2509.17765) [![Code-GitHub][im-code]](https://github.com/QwenLM/Qwen3-Omni) [![HF-Model][im-hf]](https://huggingface.co/Qwen/Qwen3-Omni-30B-A3B-Instruct) [![Docs-Link][im-docs]](https://github.com/QwenLM/Qwen3-Omni/blob/main/cookbooks/audio_function_call.ipynb) 🔓
  - _The Instruct model streams text and speech. The audio function-calling example produces structured calls for an application to execute._
- **[2025-09]** **FireRedChat** - FireRedChat: A Pluggable, Full-Duplex Voice Interaction System with Cascaded and Semi-Cascaded Implementations. [![arXiv-2509.06502](https://img.shields.io/badge/arXiv--2509.06502-b31b1b.svg)](https://arxiv.org/abs/2509.06502) [![Website-Link][im-web]](https://fireredteam.github.io/demos/firered_chat/) [![Code-GitHub][im-code]](https://github.com/FireRedTeam/FireRedChat) 🧩
  - _Cascaded/semi-cascaded duplex with turn controller, tools, and LiveKit hosting._
- **[2025-08]** **gpt-realtime** - gpt-realtime GA / model family notes. [![Website-Link][im-web]](https://developers.openai.com/api/docs/deprecations) [![Docs-Link][im-docs]](https://developers.openai.com/api/docs/models/gpt-realtime) 🔒
  - _`gpt-realtime` and `gpt-realtime-mini` were deprecated on 2026-07-20. Shutdown is scheduled for 2027-01-20; the recommended replacements are the respective 2.1 models._
- **[2025-05]** **Gemini 2.5 Flash Native Audio** - Gemini 2.5 Flash Native Audio in the Live API. [![Website-Link][im-web]](https://ai.google.dev/gemini-api/docs/deprecations) [![Blog-Link][im-blog]](https://developers.googleblog.com/en/google-io-2025-developer-keynote-recap/) [![Docs-Link][im-docs]](https://ai.google.dev/gemini-api/docs/changelog) 🔒
  - _First native-audio preview on 2025-05-20. Google lists 2027-03-31 as the earliest shutdown for `gemini-2.5-flash-native-audio-preview-12-2025` and recommends `gemini-live-1`. This is not a confirmed shutdown day._
- **[2025-05]** **Unmute** - Kyutai Unmute: Low-Latency Modular Speech Interaction Stack. [![Website-Link][im-web]](https://kyutai.org/unmute/) [![Code-GitHub][im-code]](https://github.com/kyutai-labs/unmute) [![Blog-Link][im-blog]](https://kyutai.org/blog/2025-07-03-tts-unmute-open-source/) 🧩
  - _Streaming ASR detects when the user yields the turn. TTS starts before the text LLM finishes. Announced May 22, 2025; code released July 3._
- **[2025-04]** **Nova Sonic** - Introducing Amazon Nova Sonic: Human-like voice conversations for generative AI applications. [![Website-Link][im-web]](https://docs.aws.amazon.com/bedrock/latest/userguide/model-lifecycle-legacy.html) [![Blog-Link][im-blog]](https://aws.amazon.com/blogs/aws/introducing-amazon-nova-sonic-human-like-voice-conversations-for-generative-ai-applications/) 🔒
  - _The original `amazon.nova-sonic-v1:0` reached end of life on 2026-09-14. This date does not apply to Nova 2 or 2.5 Sonic._
- **[2025-03]** **Sesame CSM** - Sesame Conversational Speech Model. [![Code-GitHub][im-code]](https://github.com/SesameAILabs/csm) [![HF-Model][im-hf]](https://huggingface.co/sesame/csm-1b) [![Blog-Link][im-blog]](https://www.sesame.com/journal/crossing-the-uncanny-valley-of-voice) 🧩
  - _CSM-1B was released March 13, 2025. Code is public; Hugging Face automatically grants access to the gated weights after sign-in and consent to share account information._
- **[2025-03]** **Qwen2.5-Omni** - Qwen2.5-Omni Technical Report. [![arXiv-2503.20215](https://img.shields.io/badge/arXiv--2503.20215-b31b1b.svg)](https://arxiv.org/abs/2503.20215) [![Code-GitHub][im-code]](https://github.com/QwenLM/Qwen2.5-Omni) [![HF-Model][im-hf]](https://huggingface.co/Qwen/Qwen2.5-Omni-7B) [![Blog-Link][im-blog]](https://qwenlm.github.io/blog/qwen2.5-omni/) 🔓
  - _The Talker streams speech tokens from the Thinker’s text and hidden states. These are two parts of one model, not separate dialogue agents._
- [⭐️] **[2025-02]** **Hibiki** - High-Fidelity Simultaneous Speech-To-Speech Translation. [![arXiv-2502.03382](https://img.shields.io/badge/arXiv--2502.03382-b31b1b.svg)](https://arxiv.org/abs/2502.03382) [![Code-GitHub][im-code]](https://github.com/kyutai-labs/hibiki) [![HF-Model][im-hf]](https://huggingface.co/kyutai/hibiki-2b-pytorch-bf16) [![Blog-Link][im-blog]](https://kyutai.org/blog/2025-02-10-hibiki/) 🔓
  - _Processes French speech while generating English speech and matching text in parallel streams._
- **[2025-01]** **Doubao Realtime Voice** - Doubao Realtime Voice Model launch in the Doubao app. [![Website-Link][im-web]](https://seed.bytedance.com/en/realtime_voice/) [![Blog-Link][im-blog]](https://seed.bytedance.com/en/blog/doubao-realtime-voice-model-is-available-upon-release-high-eq-and-iq) 🔒
  - _The original app release combined speech understanding and generation in one model and supported user interruptions._
- **[2025-01]** **MiniCPM-o 2.6** - MiniCPM-o 2.6 Release. [![Code-GitHub][im-code]](https://github.com/OpenBMB/MiniCPM-o) [![HF-Model][im-hf]](https://huggingface.co/openbmb/MiniCPM-o-2_6) [![Docs-Link][im-docs]](https://openbmb.cn/docs/en/changelog) 🔓
  - _Supports streaming audio and video input and spoken replies. This does not establish the concurrent listening and speaking introduced in 4.5._
- **[2024-12]** **Gemini Live API** - The next chapter of the Gemini era for developers. [![Blog-Link][im-blog]](https://developers.googleblog.com/en/the-next-chapter-of-the-gemini-era-for-developers/) [![Docs-Link][im-docs]](https://ai.google.dev/gemini-api/docs/live) 🔒
  - _Google introduced the experimental Multimodal Live API alongside Gemini 2.0 Flash Experimental, with bidirectional streaming and support for interruptions._
- **[2024-12]** **LiveKit Turn Detector** - LiveKit Turn Detector: Semantic Turn-Taking Model. [![Code-GitHub][im-code]](https://github.com/livekit/agents/tree/main/livekit-plugins/livekit-plugins-turn-detector) [![HF-Model][im-hf]](https://huggingface.co/livekit/turn-detector) [![Blog-Link][im-blog]](https://livekit.com/blog/using-a-transformer-to-improve-end-of-turn-detection) [![Docs-Link][im-docs]](https://docs.livekit.io/agents/logic/turns/turn-detector/) 🔓
  - _The open checkpoint predicts turn completion from transcripts. LiveKit deprecated this plugin in favor of a separate audio-based detector._
- **[2024-10]** **Realtime API** - OpenAI Realtime API announcement. [![Blog-Link][im-blog]](https://openai.com/index/introducing-the-realtime-api/) [![Docs-Link][im-docs]](https://platform.openai.com/docs/guides/realtime) 🔒
  - _Introduced low-latency speech-to-speech over WebSocket for voice agents._
- **[2024-09]** **Advanced Voice Mode** - ChatGPT Advanced Voice Mode with GPT-4o. [![Blog-Link][im-blog]](https://openai.com/index/introducing-gpt-live/) [![Docs-Link][im-docs]](https://help.openai.com/en/articles/9624314-model-release-notes) 🔒
  - _Advanced Voice used GPT-4o’s native audio in discrete turns. It differed from both the original three-model voice pipeline and the full-duplex GPT-Live introduced in 2026._
- [⭐️] **[2024-09] [ICLR'25]** **Moshi** - Moshi: a speech-text foundation model for real-time dialogue. [![arXiv-2410.00037](https://img.shields.io/badge/arXiv--2410.00037-b31b1b.svg)](https://arxiv.org/abs/2410.00037) [![Website-Link][im-web]](https://moshi-chat.kyutai.org/) [![Code-GitHub][im-code]](https://github.com/kyutai-labs/moshi) [![HF-Model][im-hf]](https://huggingface.co/kyutai/moshiko-pytorch-bf16) [![Blog-Link][im-blog]](https://kyutai.org/blog/2024-09-18-moshi-release/) 🔓
  - _Hierarchical RQ-Transformer with parallel user/system audio streams for native duplex; released as Moshiko (male) and Moshika (female) voice checkpoints._
- **[2024-05]** **Project Astra** - Project Astra at Google I/O 2024. [![Website-Link][im-web]](https://deepmind.google/models/project-astra/) [![Blog-Link][im-blog]](https://blog.google/innovation-and-ai/products/google-gemini-update-flash-ai-assistant-io-2024/) 🔒
  - _The prototype combined video frames and speech on a shared timeline so it could recall earlier events during conversation._
- **[2024-05]** **GPT-4o** - Hello GPT-4o — omni multimodal announcement. [![Blog-Link][im-blog]](https://openai.com/index/hello-gpt-4o/) 🔒
  - _OpenAI GPT-4o launch post; catalyzed modern speech/omni interaction research._

<a id="tutorials"></a>
### Tutorials & Primers

- **[2026-09] [Interspeech 2026]** **IS26 SLM Tutorial** - On the Landscape of Spoken Language Models. [![Website-Link][im-web]](https://interspeech2026slm.github.io/) [![Docs-Link][im-docs]](https://interspeech2026slm.github.io/assets/slides/interspeech-2026-slm-tutorial.pdf) 📄
  - _Based on the TMLR survey, this tutorial covers speech representations, training, full-duplex models and evaluation, with a hands-on session._
- **[2026-09]** **GPT-Live Guide** - OpenAI GPT-Live developer guide. [![Website-Link][im-web]](https://developers.openai.com/api/docs/guides/live-migration) [![Docs-Link][im-docs]](https://developers.openai.com/api/docs/guides/live) 🔒
  - _Official guides to session setup, delegation and migration from Realtime or a speech cascade, including video and audio forwarding in Live 1.2._
- **[2026-03]** **RTVoiceAgent Tutorial** - Building Enterprise Realtime Voice Agents from Scratch: A Technical Tutorial. [![arXiv-2603.05413](https://img.shields.io/badge/arXiv--2603.05413-b31b1b.svg)](https://arxiv.org/abs/2603.05413) 📄
  - _Walks through a streaming STT–LLM–TTS pipeline, including interruption handling, function calling and latency measurement._
- **[2025-11] [EMNLP 2025]** **EMNLP25 SCA** - Spoken Conversational Agents with Large Language Models. [![Website-Link][im-web]](https://aclanthology.org/2025.emnlp-tutorials.3/) [![Docs-Link][im-docs]](https://2025.emnlp.org/program/tutorials/) 📄
  - _Tutorial 3 compares cascaded and end-to-end spoken agents, including streaming, joint speech–text training and evaluation across accents._
- **[2025-02]** **Voice AI Primer** - Voice AI & Voice Agents: An Illustrated Primer. [![Website-Link][im-web]](https://voiceaiandvoiceagents.com/) 🧩
  - _Practitioner primer covering VAD, turn-taking, STT/TTS, and realtime stacks._
- **[2024-09] [Interspeech 2024]** **IS24 SLM Tutorial** - Recent Advances in Speech Language Models. [![Website-Link][im-web]](https://interspeech2024.org/tutorials/) [![Docs-Link][im-docs]](https://interspeech2024.org/program-at-a-glance/) 📄
  - _Tutorial 6 covers speech units learned without transcripts, the components of speech language models, their applications and evaluation._
- **[2024-05]** **Pipecat** - Pipecat: Composable Realtime Voice & Multimodal Agent Framework. [![Code-GitHub][im-code]](https://github.com/pipecat-ai/pipecat) [![Docs-Link][im-docs]](https://docs.pipecat.ai/overview/introduction) 🧩
  - _Composable pipeline framework for realtime voice and multimodal agents._
- **[2024-01]** **LiveKit Agents** - LiveKit Agents: Realtime Voice Agent Framework. [![Code-GitHub][im-code]](https://github.com/livekit/agents) [![Docs-Link][im-docs]](https://docs.livekit.io/agents/) 🧩
  - _Voice agent framework and guides for turn detection, interruptions, tool execution and realtime model integration. The chosen model and session configuration determine duplex behaviour._

<a id="related-lists"></a>
### Related Awesome Lists

- **[2026-06]** **Online Interactors / Awesome-Streaming-Video-Understanding** - Towards Online Interactors: A Comprehensive Survey on Streaming Video Understanding. [![Website-Link][im-web]](https://sotayang.github.io/Streaming_Video_Understanding_Survey.pdf) [![Code-GitHub][im-code]](https://github.com/sotayang/Awesome-Streaming-Video-Understanding) 🧩
  - _This preprint contrasts models that decide when to respond to live video with those that answer queries over long video streams._
- **[2026-06] [EMNLP 2026 (Main)]** **DuplexSurvey** - A Survey of Full-Duplex Spoken Dialogue Systems: Architectural Hierarchy, Interaction Ontology, and Decision State Machine. [![arXiv-2606.19453](https://img.shields.io/badge/arXiv--2606.19453-b31b1b.svg)](https://arxiv.org/abs/2606.19453) [![Website-Link][im-web]](https://aclanthology.org/2026.emnlp-main.1126/) [![Code-GitHub][im-code]](https://github.com/MM-Speech/DuplexSurvey) 🧩
  - _Separates architecture from measured duplex behaviour. The EMNLP version is titled “Speaking While Listening: A Survey and Empirical Audit of Full-Duplex Spoken Dialogue Systems”._
- **[2026-03] [Findings of ACL 2026]** **Streaming-LLM** - From Static Inference to Dynamic Interaction: A Survey of Streaming Large Language Models. [![arXiv-2603.04592](https://img.shields.io/badge/arXiv--2603.04592-b31b1b.svg)](https://arxiv.org/abs/2603.04592) [![Website-Link][im-web]](https://aclanthology.org/2026.findings-acl.498/) [![Code-GitHub][im-code]](https://github.com/EIT-NLP/Awesome-Streaming-LLMs) 🧩
  - _Classifies text, speech and video models by whether they stream outputs only, process inputs sequentially or read and generate concurrently._
- **[2026-03]** **Spoken-Dialogue-Model-Survey** - Comparison table of spoken dialogue models with speech input and output. [![Code-GitHub][im-code]](https://github.com/ga642381/Spoken-Dialogue-Model-Survey) 🧩
  - _Compares intermediate representations, speech tokens and sequential, parallel or interleaved generation patterns._
- **[2025-11]** **awesome-voice-agents** - Curated voice agent frameworks, VAD, turn detection, STT/TTS. [![Code-GitHub][im-code]](https://github.com/whobot-ai/awesome-voice-agents) 🧩
  - _Builder-oriented list of voice-agent stacks and components._
- [⭐️] **[2025-09]** **FD-SLM Survey** - From Turn-Taking to Synchronous Dialogue: A Survey of Full-Duplex Spoken Language Models. [![arXiv-2509.14515](https://img.shields.io/badge/arXiv--2509.14515-b31b1b.svg)](https://arxiv.org/abs/2509.14515) [![Code-GitHub][im-code]](https://github.com/elpsykongloo/FD-SLMs) 🧩
  - _Contrasts explicit synchronization mechanisms with synchronization learned end to end. The repository lists full-duplex models, datasets and benchmarks._
- **[2025-07]** **Awesome-Full-Duplex-SDM** - Curated list of full-duplex spoken dialogue models & benchmarks. [![Code-GitHub][im-code]](https://github.com/Ruiqi-Yan/Awesome-Full-Duplex-SDM) 🧩
  - _Actively maintained FD-SDM models, datasets, and benchmarks._
- **[2025-05]** **Awesome-Unified-Multimodal-Models** - Awesome list of unified multimodal / omni models. [![Code-GitHub][im-code]](https://github.com/ATH-MaaS/Awesome-Unified-Multimodal-Models) 🧩
  - _Navigation list for unified multimodal model papers and releases._
- [⭐️] **[2024-11]** **WavChat** - WavChat: A Survey of Spoken Dialogue Models. [![arXiv-2411.13577](https://img.shields.io/badge/arXiv--2411.13577-b31b1b.svg)](https://arxiv.org/abs/2411.13577) [![Code-GitHub][im-code]](https://github.com/jishengpeng/WavChat) 🧩
  - _Compares cascaded and end-to-end spoken dialogue models, covering streaming, duplex interaction, training data and evaluation._
- **[2024-10] [ACL 2025]** **SpeechLM Survey** - Recent Advances in Speech Language Models: A Survey. [![arXiv-2410.03751](https://img.shields.io/badge/arXiv--2410.03751-b31b1b.svg)](https://arxiv.org/abs/2410.03751) [![Website-Link][im-web]](https://aclanthology.org/2025.acl-long.682/) [![Code-GitHub][im-code]](https://github.com/dreamtheater123/Awesome-SpeechLM-Survey) 🧩
  - _Reviews speech tokenizers, language models and vocoders, along with training and evaluation for end-to-end speech interaction._
- **[2024-06]** **audio-ai-hub** - audio-ai-hub: a curated hub for audio AI research. [![Website-Link][im-web]](https://binwang28.github.io/audio-ai-hub/) [![Code-GitHub][im-code]](https://github.com/BinWang28/audio-ai-hub) 🧩
  - _Broad audio-LLM hub spanning papers, datasets, and evals._
- **[2024-04]** **Speech-Trident** - Awesome speech/audio LLMs, codecs, and representation learning. [![Code-GitHub][im-code]](https://github.com/ga642381/speech-trident) 🧩
  - _Curated trident list: representation, codec, and speech LM resources._
- **[2023-03]** **Large-Audio-Models** - Curated large audio models paper list. [![Code-GitHub][im-code]](https://github.com/liusongxiang/Large-Audio-Models) 🧩
  - _Collects work on spoken language models, prompt-based audio synthesis and self-supervised audio learning._

<a id="turn-based"></a>
## 🎙️ 1. Turn-based Speech & Omni LLMs

Speech modeling foundations and request–response models. Speech continuation, streaming output and parallel text/audio generation do not by themselves demonstrate listening while speaking.

<a id="early-speech-lm"></a>
### Speech Language Modeling Foundations

- **[2025-09]** **Llama-Mimi** - Llama-Mimi: Exploring the Limits of Flattened Speech Language Modeling. [![arXiv-2509.14882](https://img.shields.io/badge/arXiv--2509.14882-b31b1b.svg)](https://arxiv.org/abs/2509.14882) [![Website-Link][im-web]](https://speed1313.github.io/llama-mimi/) [![Code-GitHub][im-code]](https://github.com/llm-jp/llama-mimi) [![HF-Model][im-hf]](https://huggingface.co/llm-jp/Llama-Mimi-8B) 🔓
  - _Flattens the levels of a Mimi quantizer into one sequence for speech continuation. These are not separate user and assistant channels._
- **[2024-02] [TACL'25]** **SpiritLM** - Spirit LM: Interleaved Spoken and Written Language Model. [![arXiv-2402.05755](https://img.shields.io/badge/arXiv--2402.05755-b31b1b.svg)](https://arxiv.org/abs/2402.05755) [![Website-Link][im-web]](https://ai.meta.com/resources/models-and-libraries/spirit-lm-downloads/) [![Code-GitHub][im-code]](https://github.com/facebookresearch/spiritlm) [![Docs-Link][im-docs]](https://github.com/facebookresearch/spiritlm/blob/main/checkpoints/README.md) 🧩
  - _Interleaves speech and text tokens. Inference code is public, but Meta requires approval for the Base and Expressive checkpoints._
- **[2024-02]** **AnyGPT** - AnyGPT: Unified Multimodal LLM with Discrete Sequence Modeling. [![arXiv-2402.12226](https://img.shields.io/badge/arXiv--2402.12226-b31b1b.svg)](https://arxiv.org/abs/2402.12226) [![Code-GitHub][im-code]](https://github.com/OpenMOSS/AnyGPT) [![HF-Model][im-hf]](https://huggingface.co/OpenMOSS-Team/AnyGPT-chat) 🔓
  - _Models speech, text, images and music as sequences of discrete tokens._
- **[2023-09]** **NExT-GPT** - NExT-GPT: Any-to-Any Multimodal LLM. [![arXiv-2309.05519](https://img.shields.io/badge/arXiv--2309.05519-b31b1b.svg)](https://arxiv.org/abs/2309.05519) [![Code-GitHub][im-code]](https://github.com/NExT-GPT/NExT-GPT) [![HF-Model][im-hf]](https://huggingface.co/ChocoWu/nextgpt_7b_tiva_v0) [![Docs-Link][im-docs]](https://github.com/NExT-GPT/NExT-GPT/tree/main/NExT-GPT-Lagacy) 🧩
  - _Uses AudioLDM to generate audio. The v0 release contains code and delta weights; Vicuna, ImageBind and the diffusion decoders are separate._
- **[2023-06]** **AudioPaLM** - AudioPaLM: A Large Language Model That Can Speak and Listen. [![arXiv-2306.12925](https://img.shields.io/badge/arXiv--2306.12925-b31b1b.svg)](https://arxiv.org/abs/2306.12925) [![Website-Link][im-web]](https://google-research.github.io/seanet/audiopalm/examples/) 📄
  - _Extends PaLM with audio tokens for recognition and translation. The authors show utterance-level examples, not simultaneous listening and speaking._
- **[2023-05]** **SpeechGPT** - SpeechGPT: Empowering Large Language Models with Intrinsic Cross-Modal Conversational Abilities. [![arXiv-2305.11000](https://img.shields.io/badge/arXiv--2305.11000-b31b1b.svg)](https://arxiv.org/abs/2305.11000) [![Website-Link][im-web]](https://huggingface.co/OpenMOSS-Team/SpeechGPT-7B-com) [![Code-GitHub][im-code]](https://github.com/0nutation/SpeechGPT/tree/main/speechgpt) [![HF-Model][im-hf]](https://huggingface.co/OpenMOSS-Team/SpeechGPT-7B-cm) 🔓
  - _Spoken dialogue uses the 7B-cm speech–text checkpoint together with the 7B-com LoRA adapter._
- [⭐️] **[2022-03]** **dGSLM** - Generative Spoken Dialogue Language Modeling. [![arXiv-2203.16502](https://img.shields.io/badge/arXiv--2203.16502-b31b1b.svg)](https://arxiv.org/abs/2203.16502) [![Website-Link][im-web]](https://dl.fbaipublicfiles.com/textless_nlp/dgslm/checkpoints/speech_dlm/speech_dlm_base.pt) [![Code-GitHub][im-code]](https://github.com/facebookresearch/fairseq/tree/main/examples/textless_nlp/dgslm) 🔓
  - _Two Transformer towers use cross-attention to generate both speakers’ unit streams in parallel, including overlapping speech and laughter._

<a id="e2e-speech-dialogue"></a>
### End-to-End Spoken Dialogue Models

- **[2026-12]** **Muse Realtime Voice** - Meta Muse Realtime Voice with Client or Server Delegation. [![Blog-Link][im-blog]](https://dev.meta.ai/resources/blog/introducing-muse-realtime-voice) [![Docs-Link][im-docs]](https://dev.meta.ai/docs/muse-realtime-voice) 🔒
  - _`muse-realtime-voice-1.0` uses discrete speech turns. Optional delegation lets the conversation continue while a client agent or server-side Muse model works in the background._
- **[2026-03]** **TiCo / TiCo-Bench** - TiCo: Time-Controllable Spoken Dialogue Model. [![arXiv-2603.22267](https://img.shields.io/badge/arXiv--2603.22267-b31b1b.svg)](https://arxiv.org/abs/2603.22267) [![HF-Model][im-hf]](https://huggingface.co/TiCo-sdm/TiCo-Qwen3-Omni-30B) [![Data-Link][im-data]](https://huggingface.co/datasets/WeiChihChen/TiCo-Bench) 🔓
  - _Unspoken time markers help match a requested reply duration. TiCo-Bench tests duration control, not turn-taking. The linked adapter targets Qwen3-Omni-30B; the original study used Qwen2.5-Omni-7B._
- **[2026-03]** **Covo-Audio-Chat** - Covo-Audio-Chat: Tencent End-to-End Speech Chat. [![Code-GitHub][im-code]](https://github.com/Tencent/Covo-Audio) [![HF-Model][im-hf]](https://huggingface.co/tencent/Covo-Audio-Chat) 🔓
  - _The released Chat checkpoint answers speech turns. Tencent describes native full duplex for a separate variant, Covo-Audio-Chat-FD._
- **[2025-12]** **Fun-Audio-Chat** - Fun-Audio-Chat Technical Report. [![arXiv-2512.20156](https://img.shields.io/badge/arXiv--2512.20156-b31b1b.svg)](https://arxiv.org/abs/2512.20156) [![Code-GitHub][im-code]](https://github.com/QwenAudio/Fun-Audio-Chat) [![HF-Model][im-hf]](https://huggingface.co/FunAudioLLM/Fun-Audio-Chat-8B) 🔓
  - _Combines a 5 Hz backbone with a 25 Hz speech head. Given tool definitions, it can generate function calls from spoken requests._
- **[2025-09]** **MiMo-Audio** - MiMo-Audio: Audio Language Models are Few-Shot Learners. [![arXiv-2512.23808](https://img.shields.io/badge/arXiv--2512.23808-b31b1b.svg)](https://arxiv.org/abs/2512.23808) [![Website-Link][im-web]](https://huggingface.co/XiaomiMiMo/MiMo-Audio-7B-Base) [![Code-GitHub][im-code]](https://github.com/XiaomiMiMo/MiMo-Audio) [![HF-Model][im-hf]](https://huggingface.co/XiaomiMiMo/MiMo-Audio-7B-Instruct) 🔓
  - _The Base model learns audio tasks from examples in context. Instruct targets spoken dialogue, audio understanding and instruction-guided synthesis._
- **[2025-08]** **Step-Audio 2 mini** - Step-Audio 2 mini: Compact Speech Understanding and Streaming Generation. [![Code-GitHub][im-code]](https://github.com/stepfun-ai/Step-Audio2) [![HF-Model][im-hf]](https://huggingface.co/stepfun-ai/Step-Audio-2-mini) [![Docs-Link][im-docs]](https://github.com/stepfun-ai/Step-Audio2/blob/main/examples.py) 🔓
  - _The mini example generates a search call from a spoken request, then takes a saved search result as input for a spoken reply._
- **[2025-08]** **OSUM-EChat** - OSUM-EChat: Enhancing End-to-End Empathetic Spoken Chatbot via Understanding-Driven Spoken Dialogue. [![arXiv-2508.09600](https://img.shields.io/badge/arXiv--2508.09600-b31b1b.svg)](https://arxiv.org/abs/2508.09600) [![Code-GitHub][im-code]](https://github.com/ASLP-lab/OSUM/tree/main/OSUM-EChat) [![HF-Model][im-hf]](https://huggingface.co/ASLP-lab/OSUM-EChat) 🔓
  - _Uses paralinguistic cues to shape empathetic replies. Released variants represent these cues with natural language or tags._
- **[2025-07]** **OpenS2S** - OpenS2S: Advancing Fully Open-Source End-to-End Empathetic Large Speech Language Model. [![arXiv-2507.05177](https://img.shields.io/badge/arXiv--2507.05177-b31b1b.svg)](https://arxiv.org/abs/2507.05177) [![Code-GitHub][im-code]](https://github.com/CASIA-LM/OpenS2S) [![HF-Model][im-hf]](https://huggingface.co/CASIA-LM/OpenS2S) [![Data-Link][im-data]](https://huggingface.co/datasets/CASIA-LM/OpenS2S_Datasets) 🔓
  - _A streaming decoder predicts speech tokens from the language model’s hidden states. Waveform synthesis uses the separately distributed GLM-4-Voice decoder._
- **[2025-06]** **DrVoice** - DrVoice: Parallel Speech-Text Voice Conversation Model via Dual-Resolution Speech Representations. [![arXiv-2506.09349](https://img.shields.io/badge/arXiv--2506.09349-b31b1b.svg)](https://arxiv.org/abs/2506.09349) 📄
  - _Generates speech and text in parallel using two resolutions of speech representation. The authors identify full-duplex input during generation as future work._
- **[2025-05]** **VITA-Audio** - VITA-Audio: Fast Interleaved Cross-Modal Token Generation for Efficient Large Speech-Language Model. [![arXiv-2505.03739](https://img.shields.io/badge/arXiv--2505.03739-b31b1b.svg)](https://arxiv.org/abs/2505.03739) [![Code-GitHub][im-code]](https://github.com/VITA-MLLM/VITA-Audio) [![HF-Model][im-hf]](https://huggingface.co/VITA-MLLM/VITA-Audio-Boost) 🔓
  - _Interleaved cross-modal tokens for fast streaming speech responses._
- **[2025-04] [EMNLP'25]** **VocalNet** - VocalNet: Speech LLM with Multi-Token Prediction for Faster and High-Quality Generation. [![arXiv-2504.04060](https://img.shields.io/badge/arXiv--2504.04060-b31b1b.svg)](https://arxiv.org/abs/2504.04060) [![Code-GitHub][im-code]](https://github.com/SJTU-OmniAgent/VocalNet) [![HF-Model][im-hf]](https://huggingface.co/VocalNet/VocalNet-8B) 🔓
  - _The speech decoder predicts multiple speech tokens per inference step to accelerate response generation._
- **[2025-04] [ACL'25]** **LLaMA-Omni2** - LLaMA-Omni2: LLM-based Real-time Spoken Chatbot with Autoregressive Streaming Speech Synthesis. [![arXiv-2505.02625](https://img.shields.io/badge/arXiv--2505.02625-b31b1b.svg)](https://arxiv.org/abs/2505.02625) [![Code-GitHub][im-code]](https://github.com/ictnlp/LLaMA-Omni2) [![HF-Model][im-hf]](https://huggingface.co/ICTNLP/LLaMA-Omni2-7B-Bilingual) 🔓
  - _Pairs Qwen2.5-Instruct backbones (0.5B–32B) with an autoregressive streaming speech decoder. The weights are for noncommercial academic research._
- **[2025-04]** **Kimi-Audio** - Kimi-Audio: Audio Foundation Models for Understanding and Generation. [![Code-GitHub][im-code]](https://github.com/MoonshotAI/Kimi-Audio) [![HF-Model][im-hf]](https://huggingface.co/moonshotai/Kimi-Audio-7B-Instruct) 🔓
  - _Audio foundation models for speech understanding and generation._
- **[2025-02]** **Step-Audio** - Step-Audio: Unified Understanding and Generation in Intelligent Speech Interaction. [![arXiv-2502.11946](https://img.shields.io/badge/arXiv--2502.11946-b31b1b.svg)](https://arxiv.org/abs/2502.11946) [![Code-GitHub][im-code]](https://github.com/stepfun-ai/Step-Audio) [![HF-Model][im-hf]](https://huggingface.co/stepfun-ai/Step-Audio-Chat) 🔓
  - _The reported system drafts replies during pauses, commits at turn end and runs tool calls alongside speech synthesis. The linked Chat weights are the language model component._
- **[2025-02]** **Baichuan-Audio** - Baichuan-Audio: A Unified Framework for End-to-End Speech Interaction. [![arXiv-2502.17239](https://img.shields.io/badge/arXiv--2502.17239-b31b1b.svg)](https://arxiv.org/abs/2502.17239) [![Code-GitHub][im-code]](https://github.com/baichuan-inc/Baichuan-Audio) [![HF-Model][im-hf]](https://huggingface.co/baichuan-inc/Baichuan-Audio-Instruct) 🔓
  - _Interleaves aligned text and audio tokens, with a separate audio prediction head and a flow-matching decoder._
- **[2025-01]** **LUCY** - LUCY: Linguistic Understanding and Control Yielding Early Stage of Her. [![arXiv-2501.16327](https://img.shields.io/badge/arXiv--2501.16327-b31b1b.svg)](https://arxiv.org/abs/2501.16327) [![Code-GitHub][im-code]](https://github.com/VITA-MLLM/LUCY) [![HF-Model][im-hf]](https://huggingface.co/VITA-MLLM/LUCY-Audio-Encoder-110kh) [![Data-Link][im-data]](https://huggingface.co/datasets/VITA-MLLM/Emotion_NaturalConv_FunctionCall) 🧩
  - _The paper evaluates emotion control and function calling. The authors link code, training data and an aligned audio encoder, not a full dialogue checkpoint._
- **[2024-10]** **IntrinsicVoice** - IntrinsicVoice: Empowering LLMs with Intrinsic Real-time Voice Interaction Abilities. [![arXiv-2410.08035](https://img.shields.io/badge/arXiv--2410.08035-b31b1b.svg)](https://arxiv.org/abs/2410.08035) 📄
  - _GroupFormer predicts grouped speech units to reduce decoding time. Latency is measured after the user utterance ends, not during overlapping speech._
- **[2024-10]** **GLM-4-Voice** - GLM-4-Voice: Towards Intelligent and Human-Like End-to-End Spoken Chatbot. [![arXiv-2412.02612](https://img.shields.io/badge/arXiv--2412.02612-b31b1b.svg)](https://arxiv.org/abs/2412.02612) [![Code-GitHub][im-code]](https://github.com/zai-org/GLM-4-Voice) [![HF-Model][im-hf]](https://huggingface.co/zai-org/glm-4-voice-9b) 🔓
  - _The 9B chat model interleaves text and speech tokens in its reply. A separate streaming decoder turns the speech tokens into audio._
- **[2024-09]** **Advanced Voice Mode** - ChatGPT Advanced Voice Mode with GPT-4o. [![Blog-Link][im-blog]](https://openai.com/index/introducing-gpt-live/) [![Docs-Link][im-docs]](https://help.openai.com/en/articles/9624314-model-release-notes) 🔒
  - _Advanced Voice used GPT-4o’s native audio in discrete turns. It differed from both the original three-model voice pipeline and the full-duplex GPT-Live introduced in 2026._
- **[2024-09]** **LLaMA-Omni** - LLaMA-Omni: Seamless Speech Interaction with Large Language Models. [![arXiv-2409.06666](https://img.shields.io/badge/arXiv--2409.06666-b31b1b.svg)](https://arxiv.org/abs/2409.06666) [![Code-GitHub][im-code]](https://github.com/ictnlp/LLaMA-Omni) [![HF-Model][im-hf]](https://huggingface.co/ICTNLP/Llama-3.1-8B-Omni) 🔓
  - _Generates text and speech responses in parallel from a spoken instruction. The released weights are for noncommercial academic research._
- **[2024-08]** **Mini-Omni** - Mini-Omni: Language Models Can Hear, Talk While Thinking in Streaming. [![arXiv-2408.16725](https://img.shields.io/badge/arXiv--2408.16725-b31b1b.svg)](https://arxiv.org/abs/2408.16725) [![Code-GitHub][im-code]](https://github.com/gpt-omni/mini-omni) [![HF-Model][im-hf]](https://huggingface.co/gpt-omni/mini-omni) 🔓
  - _Generates text and audio together and streams the spoken reply. “Talk while thinking” refers to parallel output, not listening while speaking._

<a id="omni-generation"></a>
### Omni Models with Speech Generation

- **[2026-04]** **Qwen3.5-Omni** - Qwen3.5-Omni Technical Report. [![arXiv-2604.15804](https://img.shields.io/badge/arXiv--2604.15804-b31b1b.svg)](https://arxiv.org/abs/2604.15804) [![Docs-Link][im-docs]](https://www.alibabacloud.com/help/en/model-studio/qwen3-5-omni-plus-realtime) 🔒
  - _Alibaba documents function calling, web search and semantic interruption for the hosted Plus Realtime API. These features do not establish a full-duplex model architecture._
- **[2026-03]** **LongCat-Next** - LongCat-Next: Lexicalizing Modalities as Discrete Tokens. [![arXiv-2603.27538](https://img.shields.io/badge/arXiv--2603.27538-b31b1b.svg)](https://arxiv.org/abs/2603.27538) [![Code-GitHub][im-code]](https://github.com/meituan-longcat/LongCat-Next) [![HF-Model][im-hf]](https://huggingface.co/meituan-longcat/LongCat-Next) 🔓
  - _Models text, visual and audio tokens with a shared autoregressive objective._
- **[2026-03]** **Covo-Audio-Chat** - Covo-Audio-Chat: Tencent End-to-End Speech Chat. [![Code-GitHub][im-code]](https://github.com/Tencent/Covo-Audio) [![HF-Model][im-hf]](https://huggingface.co/tencent/Covo-Audio-Chat) 🔓
  - _The released Chat checkpoint answers speech turns. Tencent describes native full duplex for a separate variant, Covo-Audio-Chat-FD._
- **[2025-12]** **Fun-Audio-Chat** - Fun-Audio-Chat Technical Report. [![arXiv-2512.20156](https://img.shields.io/badge/arXiv--2512.20156-b31b1b.svg)](https://arxiv.org/abs/2512.20156) [![Code-GitHub][im-code]](https://github.com/QwenAudio/Fun-Audio-Chat) [![HF-Model][im-hf]](https://huggingface.co/FunAudioLLM/Fun-Audio-Chat-8B) 🔓
  - _Combines a 5 Hz backbone with a 25 Hz speech head. Given tool definitions, it can generate function calls from spoken requests._
- **[2025-11]** **Uni-MoE-2.0-Omni** - Uni-MoE-2.0-Omni: Scaling Language-Centric Omnimodal Large Model with Advanced MoE, Training and Data. [![arXiv-2511.12609](https://img.shields.io/badge/arXiv--2511.12609-b31b1b.svg)](https://arxiv.org/abs/2511.12609) [![Code-GitHub][im-code]](https://github.com/HITsz-TMG/Uni-MoE/tree/master/Uni-MoE-2) [![HF-Model][im-hf]](https://huggingface.co/HIT-TMG/Uni-MoE-2.0-Omni) 🔓
  - _The Omni checkpoint adds audio and image generation to a multimodal mixture-of-experts model._
- **[2025-10] [ICLR'26]** **NExT-OMNI** - NExT-OMNI: Towards Any-to-Any Omnimodal Foundation Models with Discrete Flow Matching. [![arXiv-2510.13721](https://img.shields.io/badge/arXiv--2510.13721-b31b1b.svg)](https://arxiv.org/abs/2510.13721) [![Website-Link][im-web]](https://iclr.cc/virtual/2026/poster/10007394) 📄
  - _Discrete flow matching supports multimodal generation and multi-turn spoken QA. The paper does not demonstrate listening during speech generation._
- **[2025-10]** **Ming-flash-omni** - Ming-Flash-Omni: Large MoE Omni Generation Models. [![Code-GitHub][im-code]](https://github.com/inclusionAI/Ming) [![HF-Model][im-hf]](https://huggingface.co/inclusionAI/Ming-flash-omni-2.0) 🔓
  - _The October 2025 preview preceded the linked February 2026 release. Version 2.0 uses a shared generation channel for speech, sounds and music._
- **[2025-10]** **LongCat-Flash-Omni** - LongCat-Flash-Omni Technical Report. [![arXiv-2511.00279](https://img.shields.io/badge/arXiv--2511.00279-b31b1b.svg)](https://arxiv.org/abs/2511.00279) [![Code-GitHub][im-code]](https://github.com/meituan-longcat/LongCat-Flash-Omni) [![HF-Model][im-hf]](https://huggingface.co/meituan-longcat/LongCat-Flash-Omni) 🔓
  - _Interleaves audio and video features in chunks and streams the generated speech._
- **[2025-10]** **InteractiveOmni** - InteractiveOmni: A Unified Omni-modal Model for Audio-Visual Multi-turn Dialogue. [![arXiv-2510.13747](https://img.shields.io/badge/arXiv--2510.13747-b31b1b.svg)](https://arxiv.org/abs/2510.13747) [![Code-GitHub][im-code]](https://github.com/OpenSenseNova/InteractiveOmni) [![HF-Model][im-hf]](https://huggingface.co/sensenova/InteractiveOmni-8B) 🔓
  - _The released chat interface takes multimodal turns and returns text with optional speech. Multi-turn context does not imply concurrent listening and speaking._
- [⭐️] **[2025-09]** **Qwen3-Omni** - Qwen3-Omni Technical Report. [![arXiv-2509.17765](https://img.shields.io/badge/arXiv--2509.17765-b31b1b.svg)](https://arxiv.org/abs/2509.17765) [![Code-GitHub][im-code]](https://github.com/QwenLM/Qwen3-Omni) [![HF-Model][im-hf]](https://huggingface.co/Qwen/Qwen3-Omni-30B-A3B-Instruct) [![Docs-Link][im-docs]](https://github.com/QwenLM/Qwen3-Omni/blob/main/cookbooks/audio_function_call.ipynb) 🔓
  - _The Instruct model streams text and speech. The audio function-calling example produces structured calls for an application to execute._
- **[2025-09]** **MiMo-Audio** - MiMo-Audio: Audio Language Models are Few-Shot Learners. [![arXiv-2512.23808](https://img.shields.io/badge/arXiv--2512.23808-b31b1b.svg)](https://arxiv.org/abs/2512.23808) [![Website-Link][im-web]](https://huggingface.co/XiaomiMiMo/MiMo-Audio-7B-Base) [![Code-GitHub][im-code]](https://github.com/XiaomiMiMo/MiMo-Audio) [![HF-Model][im-hf]](https://huggingface.co/XiaomiMiMo/MiMo-Audio-7B-Instruct) 🔓
  - _The Base model learns audio tasks from examples in context. Instruct targets spoken dialogue, audio understanding and instruction-guided synthesis._
- **[2025-06]** **Stream-Omni** - Stream-Omni: Simultaneous Multimodal Interactions with Large Language-Vision-Speech Model. [![arXiv-2506.13642](https://img.shields.io/badge/arXiv--2506.13642-b31b1b.svg)](https://arxiv.org/abs/2506.13642) [![Code-GitHub][im-code]](https://github.com/ictnlp/Stream-Omni) [![HF-Model][im-hf]](https://huggingface.co/ICTNLP/stream-omni-8b) 🔓
  - _Shows the input transcript and response text during speech interaction. These intermediate outputs are distinct from listening while speaking._
- **[2025-05]** **VITA-Audio** - VITA-Audio: Fast Interleaved Cross-Modal Token Generation for Efficient Large Speech-Language Model. [![arXiv-2505.03739](https://img.shields.io/badge/arXiv--2505.03739-b31b1b.svg)](https://arxiv.org/abs/2505.03739) [![Code-GitHub][im-code]](https://github.com/VITA-MLLM/VITA-Audio) [![HF-Model][im-hf]](https://huggingface.co/VITA-MLLM/VITA-Audio-Boost) 🔓
  - _Interleaved cross-modal tokens for fast streaming speech responses._
- **[2025-05]** **Ming-Lite-Omni** - Ming-Lite-Omni / v1.5: Sparse Omni Generation. [![Code-GitHub][im-code]](https://github.com/inclusionAI/Ming) [![HF-Model][im-hf]](https://huggingface.co/inclusionAI/Ming-Lite-Omni) 🔓
  - _Sparse omni generation models in the Ming family._
- **[2025-04] [ACL'25]** **LLaMA-Omni2** - LLaMA-Omni2: LLM-based Real-time Spoken Chatbot with Autoregressive Streaming Speech Synthesis. [![arXiv-2505.02625](https://img.shields.io/badge/arXiv--2505.02625-b31b1b.svg)](https://arxiv.org/abs/2505.02625) [![Code-GitHub][im-code]](https://github.com/ictnlp/LLaMA-Omni2) [![HF-Model][im-hf]](https://huggingface.co/ICTNLP/LLaMA-Omni2-7B-Bilingual) 🔓
  - _Pairs Qwen2.5-Instruct backbones (0.5B–32B) with an autoregressive streaming speech decoder. The weights are for noncommercial academic research._
- **[2025-04]** **Kimi-Audio** - Kimi-Audio: Audio Foundation Models for Understanding and Generation. [![Code-GitHub][im-code]](https://github.com/MoonshotAI/Kimi-Audio) [![HF-Model][im-hf]](https://huggingface.co/moonshotai/Kimi-Audio-7B-Instruct) 🔓
  - _Audio foundation models for speech understanding and generation._
- **[2025-03]** **Qwen2.5-Omni** - Qwen2.5-Omni Technical Report. [![arXiv-2503.20215](https://img.shields.io/badge/arXiv--2503.20215-b31b1b.svg)](https://arxiv.org/abs/2503.20215) [![Code-GitHub][im-code]](https://github.com/QwenLM/Qwen2.5-Omni) [![HF-Model][im-hf]](https://huggingface.co/Qwen/Qwen2.5-Omni-7B) [![Blog-Link][im-blog]](https://qwenlm.github.io/blog/qwen2.5-omni/) 🔓
  - _The Talker streams speech tokens from the Thinker’s text and hidden states. These are two parts of one model, not separate dialogue agents._
- **[2025-02]** **Baichuan-Audio** - Baichuan-Audio: A Unified Framework for End-to-End Speech Interaction. [![arXiv-2502.17239](https://img.shields.io/badge/arXiv--2502.17239-b31b1b.svg)](https://arxiv.org/abs/2502.17239) [![Code-GitHub][im-code]](https://github.com/baichuan-inc/Baichuan-Audio) [![HF-Model][im-hf]](https://huggingface.co/baichuan-inc/Baichuan-Audio-Instruct) 🔓
  - _Interleaves aligned text and audio tokens, with a separate audio prediction head and a flow-matching decoder._
- **[2025-01]** **VITA-1.5** - VITA-1.5: Towards GPT-4o Level Real-Time Vision and Speech Interaction. [![arXiv-2501.01957](https://img.shields.io/badge/arXiv--2501.01957-b31b1b.svg)](https://arxiv.org/abs/2501.01957) [![Code-GitHub][im-code]](https://github.com/VITA-MLLM/VITA) [![HF-Model][im-hf]](https://huggingface.co/VITA-MLLM/VITA-1.5) 🔓
  - _Upgraded dual-model omni interaction with streaming speech and vision._
- **[2025-01] [NeurIPS'25]** **OpenOmni** - OpenOmni: Advancing Open-Source Omnimodal Large Language Models with Progressive Multimodal Alignment and Real-Time Self-Aware Emotional Speech Synthesis. [![arXiv-2501.04561](https://img.shields.io/badge/arXiv--2501.04561-b31b1b.svg)](https://arxiv.org/abs/2501.04561) [![Code-GitHub][im-code]](https://github.com/RainBowLuoCS/OpenOmni) [![HF-Model][im-hf]](https://huggingface.co/Tongyi-ConvAI/OpenOmni) 🔓
  - _Aligns image and speech inputs with a text model for expressive speech synthesis. The release includes Qwen2 weights, modality projectors and an autoregressive speech generator._
- **[2025-01]** **MiniCPM-o 2.6** - MiniCPM-o 2.6 Release. [![Code-GitHub][im-code]](https://github.com/OpenBMB/MiniCPM-o) [![HF-Model][im-hf]](https://huggingface.co/openbmb/MiniCPM-o-2_6) [![Docs-Link][im-docs]](https://openbmb.cn/docs/en/changelog) 🔓
  - _Supports streaming audio and video input and spoken replies. This does not establish the concurrent listening and speaking introduced in 4.5._
- **[2025-01]** **Baichuan-Omni-1.5** - Baichuan-Omni-1.5: Multimodal Omni Models with Speech Generation. [![Code-GitHub][im-code]](https://github.com/baichuan-inc/Baichuan-Omni-1.5) [![HF-Model][im-hf]](https://huggingface.co/baichuan-inc/Baichuan-Omni-1d5) 🔓
  - _Omni multimodal models with speech generation and streaming output._
- **[2024-12] [ICCV'25]** **Lyra** - Lyra: An Efficient and Speech-Centric Framework for Omni-Cognition. [![arXiv-2412.09501](https://img.shields.io/badge/arXiv--2412.09501-b31b1b.svg)](https://arxiv.org/abs/2412.09501) [![Website-Link][im-web]](https://huggingface.co/zszhong/Lyra_Mini_3B) [![Code-GitHub][im-code]](https://github.com/JIA-Lab-research/Lyra) [![HF-Model][im-hf]](https://huggingface.co/zszhong/Lyra_Base_9B) 🔓
  - _Mini (3B) and Base (9B) can stream text and speech together. Simultaneous output does not establish that the model listens while speaking._
- **[2024-10]** **Mini-Omni2** - Mini-Omni2: Towards Open-source GPT-4o with Vision, Speech and Duplex Capabilities. [![arXiv-2410.11190](https://img.shields.io/badge/arXiv--2410.11190-b31b1b.svg)](https://arxiv.org/abs/2410.11190) [![Code-GitHub][im-code]](https://github.com/gpt-omni/mini-omni2) [![HF-Model][im-hf]](https://huggingface.co/gpt-omni/mini-omni2) 🔓
  - _Demonstrates interruption by a spoken stop command. This is narrower than general turn-taking under overlapping speech._
- **[2024-10]** **GLM-4-Voice** - GLM-4-Voice: Towards Intelligent and Human-Like End-to-End Spoken Chatbot. [![arXiv-2412.02612](https://img.shields.io/badge/arXiv--2412.02612-b31b1b.svg)](https://arxiv.org/abs/2412.02612) [![Code-GitHub][im-code]](https://github.com/zai-org/GLM-4-Voice) [![HF-Model][im-hf]](https://huggingface.co/zai-org/glm-4-voice-9b) 🔓
  - _The 9B chat model interleaves text and speech tokens in its reply. A separate streaming decoder turns the speech tokens into audio._
- **[2024-09]** **MIO** - MIO: A Foundation Model on Multimodal Tokens. [![arXiv-2409.17692](https://img.shields.io/badge/arXiv--2409.17692-b31b1b.svg)](https://arxiv.org/abs/2409.17692) [![Code-GitHub][im-code]](https://github.com/MIO-Team/MIO) [![HF-Model][im-hf]](https://huggingface.co/m-a-p/MIO-7B-Instruct) 🔓
  - _Interleaved multimodal token foundation model including speech._
- **[2024-09]** **LLaMA-Omni** - LLaMA-Omni: Seamless Speech Interaction with Large Language Models. [![arXiv-2409.06666](https://img.shields.io/badge/arXiv--2409.06666-b31b1b.svg)](https://arxiv.org/abs/2409.06666) [![Code-GitHub][im-code]](https://github.com/ictnlp/LLaMA-Omni) [![HF-Model][im-hf]](https://huggingface.co/ICTNLP/Llama-3.1-8B-Omni) 🔓
  - _Generates text and speech responses in parallel from a spoken instruction. The released weights are for noncommercial academic research._
- **[2024-09]** **EMOVA** - EMOVA: Empowering Language Models to See, Hear and Speak with Vivid Emotions. [![arXiv-2409.18042](https://img.shields.io/badge/arXiv--2409.18042-b31b1b.svg)](https://arxiv.org/abs/2409.18042) [![Website-Link][im-web]](https://huggingface.co/Emova-ollm/emova_speech_tokenizer_hf) [![Code-GitHub][im-code]](https://github.com/emova-ollm/EMOVA) [![HF-Model][im-hf]](https://huggingface.co/Emova-ollm/emova-qwen-2-5-7b-hf) 🔓
  - _Uses a separate speech tokenizer and style controls for speaker, pitch and emotion in Chinese and English replies._
- **[2024-02] [TACL'25]** **SpiritLM** - Spirit LM: Interleaved Spoken and Written Language Model. [![arXiv-2402.05755](https://img.shields.io/badge/arXiv--2402.05755-b31b1b.svg)](https://arxiv.org/abs/2402.05755) [![Website-Link][im-web]](https://ai.meta.com/resources/models-and-libraries/spirit-lm-downloads/) [![Code-GitHub][im-code]](https://github.com/facebookresearch/spiritlm) [![Docs-Link][im-docs]](https://github.com/facebookresearch/spiritlm/blob/main/checkpoints/README.md) 🧩
  - _Interleaves speech and text tokens. Inference code is public, but Meta requires approval for the Base and Expressive checkpoints._
- **[2024-02]** **AnyGPT** - AnyGPT: Unified Multimodal LLM with Discrete Sequence Modeling. [![arXiv-2402.12226](https://img.shields.io/badge/arXiv--2402.12226-b31b1b.svg)](https://arxiv.org/abs/2402.12226) [![Code-GitHub][im-code]](https://github.com/OpenMOSS/AnyGPT) [![HF-Model][im-hf]](https://huggingface.co/OpenMOSS-Team/AnyGPT-chat) 🔓
  - _Models speech, text, images and music as sequences of discrete tokens._

<a id="full-duplex"></a>
## 🔄 2. Full-Duplex Interaction Models

Systems that listen while speaking, plus models of overlapping dialogue on aligned channels. Sections 2.1–2.3 distinguish external coordination from learned synchronization; notes identify text-only or offline models. Section 2.4 records documented behaviour without guessing the implementation. Streaming or barge-in alone is insufficient.

<a id="duplex-engineered"></a>
### 2.1 Engineered Sync (Controller / Cascade)

- **[2026-12]** **X-Live Dual** - X-Live: Concurrent Speaking and Acting in Real-Time Voice Agents. [![arXiv-2612.14829](https://img.shields.io/badge/arXiv--2612.14829-b31b1b.svg)](https://arxiv.org/abs/2612.14829) [![Website-Link][im-web]](https://hengtaowu.github.io/xlive/) [![Code-GitHub][im-code]](https://github.com/HengtaoWu/xlive) [![HF-Model][im-hf]](https://huggingface.co/HengtaoWu/X-Live-Dual) 🧩
  - _A cascaded voice front-end shares prefill across dialogue and gated tool branches. The latter can delegate, update, inspect or cancel a task during speech. Dual weights are gated; Base is ungated._
- **[2026-12]** **RWKV-Duplex** - RWKV-7 Duplex Chinese Voice Assistant with Five-State Turn Control. [![Code-GitHub][im-code]](https://github.com/w1c2j3/RWKV-Duplex) [![HF-Model][im-hf]](https://huggingface.co/RWKV-Agent-Lab/RWKV-Duplex-OpenSource) 🔓
  - _Separate control and content paths consume continuous SenseVoice features without an ASR transcript. A five-state controller coordinates the 1.5B RWKV model and streaming Qwen3-TTS._
- **[2026-12]** **L3Voice-4B** - Mid-Layer Speech Alignment: From 2.4-Second Closed-Form Ridge to Local Full-Duplex Tool-Using Voice Agents. [![arXiv-2612.14970](https://img.shields.io/badge/arXiv--2612.14970-b31b1b.svg)](https://arxiv.org/abs/2612.14970) [![Code-GitHub][im-code]](https://github.com/aswincsekar/l3-voice) [![HF-Model][im-hf]](https://huggingface.co/aswincsekar/L3Voice-4B) 🔓
  - _The released bridge injects Whisper encoder features into layer 3 of a frozen Qwen3.5-4B. A local MLX runtime handles echo cancellation, interruptions and asynchronous tools._
- **[2026-12]** **Fish Audio Realtime1-Mini** - Realtime1-Mini Audio Reasoning and Tool Calling with Streaming Turn Detection. [![Code-GitHub][im-code]](https://github.com/fishaudio/fish-realtime) [![HF-Model][im-hf]](https://huggingface.co/fishaudio/realtime1-mini-thinker) [![Blog-Link][im-blog]](https://fish.audio/blog/fish-audio-realtime1-mini/) 🔓
  - _The open Thinker reads audio directly and emits text or tool calls. Self-hosting pairs it with ATD and streaming TTS; the hosted speech system uses the separate Live 3 model._
- **[2026-12]** **Bandera** - Bandera: A Cascaded Multimodal Full-Duplex System with Audio-Visual Turn-Taking. [![arXiv-2612.37717](https://img.shields.io/badge/arXiv--2612.37717-b31b1b.svg)](https://arxiv.org/abs/2612.37717) 📄
  - _A VLM specifies which events to watch. A separate audiovisual turn model continuously chooses speak, wait or interrupt, with external ASR and TTS._
- **[2026-12]** **ALICE / Project Alicization** - Project Alicization Technical Report: Building ALICE, a Modular Full-Duplex AI Companion with Long-Term Memory and Expressive Speech. [![arXiv-2612.28911](https://img.shields.io/badge/arXiv--2612.28911-b31b1b.svg)](https://arxiv.org/abs/2612.28911) [![Code-GitHub][im-code]](https://github.com/kkcc-1/Alicization) [![HF-Model][im-hf]](https://huggingface.co/kkcc-x/Alice-Live) 🧩
  - _Drafts speech speculatively but waits for the user to yield before external writes. Longer tasks use ACP. The linked weights cover TTS adapters and a style tagger, not the entire agent._
- **[2026-11]** **Resia Fullplex-1 / 1.1** - Resia Fullplex Voice Sessions with Asynchronous Delegation. [![Blog-Link][im-blog]](https://www.resia.ai/blog/fullplex-1) [![Docs-Link][im-docs]](https://docs.resia.ai/concepts/fullplex) 🔒
  - _Fullplex-1 launched Nov 19. Both versions delegate to client code or a backend assistant. In 1.1 a separate Jev model reads recent transcripts for turn decisions, falling back to the v1 controller._
- **[2026-10]** **Tyger** - Tyger: Open-Weight Streaming ASR with Full-Duplex Turn Control. [![Website-Link][im-web]](https://www.nineninesix.ai/) [![Code-GitHub][im-code]](https://github.com/nineninesix-ai/tyger-s2s) [![HF-Model][im-hf]](https://huggingface.co/nineninesix/tyger) 🔓
  - _Nemotron streaming ASR plus a 14M causal GRU that classifies endpoint, barge-in, and backchannel every 80 ms; tyger-s2s is the accompanying local voice-agent stack._
- **[2026-10]** **Eleven Realtime v1 Mini / Max** - ElevenLabs Realtime Speech-to-Speech Models. [![Blog-Link][im-blog]](https://elevenlabs.io/blog/realtime) [![Docs-Link][im-docs]](https://elevenlabs.io/docs/changelog/2026/11/2) 🔒
  - _One model ID wraps a tuned ASR, turn-control, LLM and TTS cascade. Available to all workspaces Nov 2 via ElevenAgents or a Realtime-compatible WebSocket._
- **[2026-10]** **Deepgram Think-Live** - Deepgram Voice Agent with Parallel Conversation and Reasoning Models. [![Blog-Link][im-blog]](https://deepgram.com/blog/voice-agents-that-keep-the-thread) [![Docs-Link][im-docs]](https://developers.deepgram.com/docs/voice-agent-think-live) 🔒
  - _In the STT–LLM–TTS cascade, `think_live` handles backchannels, silence and fillers while `think` reasons and calls functions. Both run alongside each other._
- [⭐️] **[2026-09]** **Qwen-Audio-3.1-Realtime** - Qwen-Audio-3.1-Realtime: Towards Reliable Agentic Voice Interaction. [![arXiv-2609.25176](https://img.shields.io/badge/arXiv--2609.25176-b31b1b.svg)](https://arxiv.org/abs/2609.25176) [![Website-Link][im-web]](https://qwenaudio.github.io/qwen-audio-3.1-realtime/) [![Blog-Link][im-blog]](https://qwenaudio.github.io/blog/qwen-audio-3-1-realtime/) [![Docs-Link][im-docs]](https://www.alibabacloud.com/help/en/model-studio/qwen-audio-3-1-realtime-flash) 🔒
  - _Plus and Flash (added 2026-10-27) separate turn control from reply generation. The report's persistent-task harness uses a 3.0 front-end; see 3.1 Live for integrated delegation._
- **[2026-08]** **LPS-TC** - Enabling Proactive Spoken Turns via a Generalized Style-Aware Full-Duplex Framework. [![arXiv-2608.28630](https://img.shields.io/badge/arXiv--2608.28630-b31b1b.svg)](https://arxiv.org/abs/2608.28630) 📄
  - _Style-aware turn controller for proactive spoken turns with stereo data._
- **[2026-03]** **DuplexCascade** - DuplexCascade: Full-Duplex Speech-to-Speech Dialogue with VAD-Free Cascaded ASR-LLM-TTS Pipeline and Micro-Turn Optimization. [![arXiv-2603.09180](https://img.shields.io/badge/arXiv--2603.09180-b31b1b.svg)](https://arxiv.org/abs/2603.09180) [![Code-GitHub][im-code]](https://github.com/sbintuitions/DuplexCascade) 🧩
  - _VAD-free cascaded duplex system using micro-turn control policies._
- **[2025-12]** **XTalk** - X-Talk: On the Underestimated Potential of Modular Speech-to-Speech Dialogue System. [![arXiv-2512.18706](https://img.shields.io/badge/arXiv--2512.18706-b31b1b.svg)](https://arxiv.org/abs/2512.18706) [![Code-GitHub][im-code]](https://github.com/xcc-zach/xtalk) 🧩
  - _System-level full-duplex voice interaction with engineered sync layers._
- **[2025-09]** **FireRedChat** - FireRedChat: A Pluggable, Full-Duplex Voice Interaction System with Cascaded and Semi-Cascaded Implementations. [![arXiv-2509.06502](https://img.shields.io/badge/arXiv--2509.06502-b31b1b.svg)](https://arxiv.org/abs/2509.06502) [![Website-Link][im-web]](https://fireredteam.github.io/demos/firered_chat/) [![Code-GitHub][im-code]](https://github.com/FireRedTeam/FireRedChat) 🧩
  - _Cascaded/semi-cascaded duplex with turn controller, tools, and LiveKit hosting._
- **[2025-06]** **CleanS2S** - CleanS2S: Single-file Framework for Proactive Speech-to-Speech Interaction. [![arXiv-2506.01268](https://img.shields.io/badge/arXiv--2506.01268-b31b1b.svg)](https://arxiv.org/abs/2506.01268) [![Code-GitHub][im-code]](https://github.com/opendilab/CleanS2S) 🧩
  - _Open active/real-time speech-to-speech pipeline with duplex control modules._
- **[2025-05]** **Unmute** - Kyutai Unmute: Low-Latency Modular Speech Interaction Stack. [![Website-Link][im-web]](https://kyutai.org/unmute/) [![Code-GitHub][im-code]](https://github.com/kyutai-labs/unmute) [![Blog-Link][im-blog]](https://kyutai.org/blog/2025-07-03-tts-unmute-open-source/) 🧩
  - _Streaming ASR detects when the user yields the turn. TTS starts before the text LLM finishes. Announced May 22, 2025; code released July 3._
- **[2025-05]** **NeMo SpeechLM2 Duplex** - NeMo SpeechLM2: SALM, DuplexS2S, DuplexSTT and EAR TTS Recipes. [![Code-GitHub][im-code]](https://github.com/NVIDIA/NeMo) [![Docs-Link][im-docs]](https://docs.nvidia.com/nemo/speech/nightly/speechlm2/models.html) 🧩
  - _NeMo recipes for duplex S2S/STT pipelines and speech-language agents._
- **[2025-02]** **LLM-DM** - LLM-Enhanced Dialogue Management for Full-Duplex Spoken Dialogue Systems. [![arXiv-2502.14145](https://img.shields.io/badge/arXiv--2502.14145-b31b1b.svg)](https://arxiv.org/abs/2502.14145) 📄
  - _0.5B dialogue manager predicts speak/listen tokens for barge-in decisions._
- **[2025-02]** **FlexDuo** - FlexDuo: A Pluggable System for Enabling Full-Duplex Capabilities in Speech Dialogue Systems. [![arXiv-2502.13472](https://img.shields.io/badge/arXiv--2502.13472-b31b1b.svg)](https://arxiv.org/abs/2502.13472) 📄
  - _Pluggable duplex controller decoupled from the underlying dialogue model._
- **[2025-01]** **VITA-1.5** - VITA-1.5: Towards GPT-4o Level Real-Time Vision and Speech Interaction. [![arXiv-2501.01957](https://img.shields.io/badge/arXiv--2501.01957-b31b1b.svg)](https://arxiv.org/abs/2501.01957) [![Code-GitHub][im-code]](https://github.com/VITA-MLLM/VITA) [![HF-Model][im-hf]](https://huggingface.co/VITA-MLLM/VITA-1.5) 🔓
  - _Upgraded dual-model omni interaction with streaming speech and vision._
- **[2025-01]** **Interrupt Handling** - Interruption Handling for Conversational Robots. [![arXiv-2501.01568](https://img.shields.io/badge/arXiv--2501.01568-b31b1b.svg)](https://arxiv.org/abs/2501.01568) 📄
  - _LLM interruption classifier for engineered duplex robot dialogue._
- **[2024-11]** **Freeze-Omni** - Freeze-Omni: A Smart and Low Latency Speech-to-speech Dialogue Model with Frozen LLM. [![arXiv-2411.00774](https://img.shields.io/badge/arXiv--2411.00774-b31b1b.svg)](https://arxiv.org/abs/2411.00774) [![Code-GitHub][im-code]](https://github.com/VITA-MLLM/Freeze-Omni) [![HF-Model][im-hf]](https://huggingface.co/VITA-MLLM/Freeze-Omni) 🔓
  - _Combines external speech-onset detection with a learned three-state chunk classifier. The released speech modules require a separate Qwen2-7B-Instruct backbone._
- **[2024-08]** **VITA** - VITA: Towards Open-Source Interactive Omni Multimodal LLM. [![arXiv-2408.05211](https://img.shields.io/badge/arXiv--2408.05211-b31b1b.svg)](https://arxiv.org/abs/2408.05211) [![Code-GitHub][im-code]](https://github.com/VITA-MLLM/VITA) [![HF-Model][im-hf]](https://huggingface.co/VITA-MLLM/VITA) 🔓
  - _Two instances alternate between monitoring and generating. The original VITA outputs text and uses external TTS for spoken replies._
- **[2024-05] [NeurIPS'24]** **Neural-FSM** - A Full-duplex Speech Dialogue Scheme Based On Large Language Models. [![arXiv-2405.19487](https://img.shields.io/badge/arXiv--2405.19487-b31b1b.svg)](https://arxiv.org/abs/2405.19487) 📄
  - _Neural FSM controller coordinates speak/listen states over cascaded modules._
- **[2022-05] [KDD'22]** **Duplex Conversation** - Duplex Conversation: Towards Human-like Interaction in Spoken Dialogue Systems. [![arXiv-2205.15060](https://img.shields.io/badge/arXiv--2205.15060-b31b1b.svg)](https://arxiv.org/abs/2205.15060) 📄
  - _Early industry duplex SDS with barge-in and backchannel engineering._

<a id="duplex-multistream"></a>
### 2.2 Learned Sync: Multi-Stream / Dual-Channel

- **[2026-12]** **Skydive Duo** - Skydive Duo: Bridge, Don't Swallow -- Differentiable Latent Bridging for Drift-Free Multimodality and Full-Duplex Speech. [![arXiv-2612.27098](https://img.shields.io/badge/arXiv--2612.27098-b31b1b.svg)](https://arxiv.org/abs/2612.27098) [![Website-Link][im-web]](https://skywalker-yqz.github.io/SkydiveDuo/) [![Code-GitHub][im-code]](https://github.com/Skywalker-yqz/SkydiveDuo) [![HF-Model][im-hf]](https://huggingface.co/Skywalker0410/SkydiveDuo) 🔓
  - _Four synchronized streams keep separate histories while sharing a frozen LLM and a speech tower via layer-wise latent bridges. The release excludes the withdrawn 15B variant._
- **[2026-12]** **Manushya-7B / SAIL** - Manushya-7B: Full-Duplex Spoken Dialogue in Hindi. [![arXiv-2612.40799](https://img.shields.io/badge/arXiv--2612.40799-b31b1b.svg)](https://arxiv.org/abs/2612.40799) [![HF-Model][im-hf]](https://huggingface.co/LingoIITGN/Manushya-7B) [![Data-Link][im-data]](https://huggingface.co/datasets/LingoIITGN/SAIL) 🔓
  - _Moshi-style Hindi speech model. SAIL releases 1,000 of the 16,503 training hours, with speaker tracks separated from web conversations rather than recorded on separate microphones._
- **[2026-12]** **Haru-4B / Haru-122B-A10B Preview** - Haru Multilingual Full-Duplex Continuous Spoken Dialogue Models. [![Website-Link][im-web]](https://huggingface.co/higurashi-ai/Haru-4B) [![Code-GitHub][im-code]](https://github.com/higurashi-ai/Haru) [![HF-Model][im-hf]](https://huggingface.co/higurashi-ai/Haru-122B-A10B-Preview) 🔓
  - _The November 4B base and December MoE preview fuse caller audio, model audio and text at 7.5 Hz. A MeanFlow head predicts continuous audio latents rather than codec tokens._
- **[2026-12]** **Duplex-Qwen3-4B** - Duplex-Qwen3-4B: A Full-Duplex Language Model That Listens While It Speaks. [![arXiv-2612.28729](https://img.shields.io/badge/arXiv--2612.28729-b31b1b.svg)](https://arxiv.org/abs/2612.28729) [![HF-Model][im-hf]](https://huggingface.co/aradhye/duplex-qwen3-4b) [![Data-Link][im-data]](https://huggingface.co/datasets/aradhye/duplex-conversations) 🔓
  - _Two timed text streams, one token or silence per 80 ms frame. The release contains the Qwen3 adapters and timing heads, not a speech encoder or synthesizer; evaluation uses synthetic dialogue and self-play._
- [⭐️] **[2026-12]** **AmphionLive-1.0** - AmphionLive: An Open-Source Full-Duplex Voice Interaction Agent. [![arXiv-2612.13684](https://img.shields.io/badge/arXiv--2612.13684-b31b1b.svg)](https://arxiv.org/abs/2612.13684) [![Website-Link][im-web]](https://amphionlive.github.io/) [![Code-GitHub][im-code]](https://github.com/AmphionTeam/AmphionLive) [![HF-Model][im-hf]](https://huggingface.co/AmphionLive/AmphionLive-1.0-9B) [![Data-Link][im-data]](https://huggingface.co/datasets/AmphionLive/EmiliaDuplex) 🔓
  - _An 80 ms yield head monitors interruptions even after text generation ends. The Thinker can call tools directly or delegate longer jobs to a backend agent; the streaming Talker is separate._
- **[2026-10]** **RUBATO** - RUBATO: Decoupled Clocks Allow Full-Duplex Models to Think as Fast as They Can. [![arXiv-2610.14299](https://img.shields.io/badge/arXiv--2610.14299-b31b1b.svg)](https://arxiv.org/abs/2610.14299) 📄
  - _Multistream positional encoding with independent clocks so thinking can decode at hardware-adaptive rates while realtime audio stays steady._
- **[2026-10]** **DiffuPlex** - DiffuPlex: Accelerating Full-Duplex Spoken Dialog Models via Rolling Masked Diffusion. [![arXiv-2610.12214](https://img.shields.io/badge/arXiv--2610.12214-b31b1b.svg)](https://arxiv.org/abs/2610.12214) [![Website-Link][im-web]](https://diffuplex.github.io/) 📄
  - _Rolling masked diffusion predicts multiple future user/assistant frames per backbone wake; distinct from NVIDIA Diffuplex (discrete diffusion)._
- **[2026-09]** **StepAudio 3 Realtime** - StepAudio 3 Realtime Technical Report. [![arXiv-2609.14005](https://img.shields.io/badge/arXiv--2609.14005-b31b1b.svg)](https://arxiv.org/abs/2609.14005) [![Website-Link][im-web]](https://platform.stepfun.ai/docs/en/announcements/stepaudio-3-release) [![Blog-Link][im-blog]](https://static.stepfun.com/blog/stepaudio3/realtime/) [![Docs-Link][im-docs]](https://platform.stepfun.ai/docs/en/guides/models/stepaudio-3-realtime) 🔒
  - _Two audio streams, private reasoning during speech and asynchronous task execution. `stepaudio-3-realtime` went GA on 2026-12-18; the `-preview` ID is scheduled to stop on 2026-12-31 (UTC+8)._
- **[2026-09]** **SteerDuplex** - SteerDuplex: Steerable Duplex Speech Dialogue Models. [![arXiv-2609.12623](https://img.shields.io/badge/arXiv--2609.12623-b31b1b.svg)](https://arxiv.org/abs/2609.12623) [![Website-Link][im-web]](https://github.com/Utkarsh4430/SteerDuplex) 📄
  - _Controllable Moshi-family duplex model with steered conversational behaviours._
- **[2026-09]** **NemotronLabs VoiceChat 11B** - NemotronLabs VoiceChat: An Open Full-duplex Speech-to-Speech Model with Tool Calling Capabilities. [![arXiv-2609.21967](https://img.shields.io/badge/arXiv--2609.21967-b31b1b.svg)](https://arxiv.org/abs/2609.21967) [![Code-GitHub][im-code]](https://github.com/NVIDIA-NeMo/Speech/tree/nemotron-labs-voicechat) [![HF-Model][im-hf]](https://huggingface.co/nvidia/NVIDIA-NemotronLabs-VoiceChat-11B) 🔓
  - _A streaming encoder feeds parallel assistant-text and function-call heads. An auxiliary RNN-T transcribes the user, and streaming TTS renders the reply._
- **[2026-09]** **MultiTalk** - MultiTalk: Scaling Full-Duplex Speech Models to Long, Multi-Party, Bilingual Conversation. [![arXiv-2609.36903](https://img.shields.io/badge/arXiv--2609.36903-b31b1b.svg)](https://arxiv.org/abs/2609.36903) 📄
  - _Scales full-duplex speech models to long multi-party conversations._
- **[2026-07] [ACL'26]** **Lychee-FD** - Hierarchical Acoustic-Semantic Modeling: Modality Separation and Semantic Coherence for Full-Duplex SLMs. [![arXiv-2607.06540](https://img.shields.io/badge/arXiv--2607.06540-b31b1b.svg)](https://arxiv.org/abs/2607.06540) [![Code-GitHub][im-code]](https://github.com/HITsz-TMG/Lychee-FD) [![HF-Model][im-hf]](https://huggingface.co/HIT-TMG/Lychee-FD) 🔓
  - _Separates acoustic and semantic parameters in deeper layers to reduce interference between speech modeling and language reasoning._
- **[2026-04] [ICML'26]** **MoshiRAG** - MoshiRAG: Asynchronous Knowledge Retrieval for Full-Duplex Speech Language Models. [![arXiv-2604.12928](https://img.shields.io/badge/arXiv--2604.12928-b31b1b.svg)](https://arxiv.org/abs/2604.12928) [![Code-GitHub][im-code]](https://github.com/kyutai-labs/moshi-rag) [![HF-Model][im-hf]](https://huggingface.co/kyutai/moshika-rag-pytorch-bf16) [![Blog-Link][im-blog]](https://kyutai.org/blog/2026-04-30-moshi-rag/) 🔓
  - _A retrieval token triggers asynchronous lookup while the model speaks. A reference encoder feeds the result into the ongoing reply. The public checkpoint is the front-end only._
- [⭐️] **[2026-02]** **PersonaPlex** - PersonaPlex: Voice and Role Control for Full Duplex Conversational Speech Models. [![arXiv-2602.06053](https://img.shields.io/badge/arXiv--2602.06053-b31b1b.svg)](https://arxiv.org/abs/2602.06053) [![Website-Link][im-web]](https://research.nvidia.com/labs/adlr/personaplex/) [![Code-GitHub][im-code]](https://github.com/NVIDIA/personaplex) [![HF-Model][im-hf]](https://huggingface.co/nvidia/personaplex-7b-v1) 🧩
  - _Moshi-style dual-channel dialogue with text role prompts and audio voice prompts. Code is public; Hugging Face requires sign-in and acceptance of the NVIDIA Open Model License for weights._
- **[2026-02] [IWSDS'26]** **LLM-jp-Moshi** - Effects of Dialogue Corpora Properties on Fine-Tuning a Moshi-Based Spoken Dialogue Model. [![Website-Link][im-web]](https://llm-jp.github.io/llm-jp-moshi/) [![HF-Model][im-hf]](https://huggingface.co/llm-jp/llm-jp-moshi-v1) [![Blog-Link][im-blog]](https://www.nii.ac.jp/news/release/2026/0225.html) [![Docs-Link][im-docs]](https://aclanthology.org/2026.iwsds-1.10/) 🔓
  - _Japanese Moshi adaptation released by LLM-jp in February 2026. The study compares how different training corpora affect pauses, gaps and overlaps._
- **[2026-01] [ACL Findings'26]** **F-Actor** - F-Actor: Controllable Conversational Behaviour in Full-Duplex Models. [![arXiv-2601.11329](https://img.shields.io/badge/arXiv--2601.11329-b31b1b.svg)](https://arxiv.org/abs/2601.11329) [![Website-Link][im-web]](https://huggingface.co/JSALT2026-Conv-AI-Simulator/f-actor-mimi-behavior-sd) [![Code-GitHub][im-code]](https://github.com/MaikeZuefle/f-actor) [![HF-Model][im-hf]](https://huggingface.co/maikezu/f-actor) [![Docs-Link][im-docs]](https://arxiv.org/abs/2609.29418) 🔓
  - _Instructions control who starts and how often to backchannel or interrupt. The original NanoCodec model is offline; the follow-up replaces it with causal Mimi for streaming._
- **[2025-11]** **AV-Dialog** - AV-Dialog: Spoken Dialogue Models with Audio-Visual Input. [![arXiv-2511.11124](https://img.shields.io/badge/arXiv--2511.11124-b31b1b.svg)](https://arxiv.org/abs/2511.11124) 📄
  - _Audio-visual spoken dialogue extending duplex listening with visual cues._
- **[2025-09] [ICASSP'26]** **KAME** - KAME: Tandem Architecture for Enhancing Knowledge in Real-Time Speech-to-Speech Conversational AI. [![arXiv-2510.02327](https://img.shields.io/badge/arXiv--2510.02327-b31b1b.svg)](https://arxiv.org/abs/2510.02327) [![Website-Link][im-web]](https://pub.sakana.ai/kame/) [![Code-GitHub][im-code]](https://github.com/SakanaAI/kame) [![HF-Model][im-hf]](https://huggingface.co/SakanaAI/kame) 🔓
  - _The released Moshi front-end starts answering while an external oracle prepares guidance. The reference system uses separate ASR and oracle services._
- **[2025-06] [ICML'25]** **NTPP** - NTPP: Generative Speech Language Modeling for Dual-Channel Spoken Dialogue via Next-Token-Pair Prediction. [![arXiv-2506.00975](https://img.shields.io/badge/arXiv--2506.00975-b31b1b.svg)](https://arxiv.org/abs/2506.00975) [![Code-GitHub][im-code]](https://github.com/Chaos96/NTPP) [![HF-Model][im-hf]](https://huggingface.co/aigc-x/NTPP-0.5B) 🔓
  - _Next-token-pair objective jointly predicts dual-channel speech tokens._
- **[2025-06]** **J-Moshi** - Towards a Japanese Full-duplex Spoken Dialogue System. [![arXiv-2506.02979](https://img.shields.io/badge/arXiv--2506.02979-b31b1b.svg)](https://arxiv.org/abs/2506.02979) [![Website-Link][im-web]](https://nu-dialogue.github.io/j-moshi/) [![Code-GitHub][im-code]](https://github.com/nu-dialogue/moshi-finetune) [![HF-Model][im-hf]](https://huggingface.co/nu-dialogue/j-moshi) 🔓
  - _Japanese Moshi-family dual-stream full-duplex speech dialogue model._
- **[2025-05]** **Voila** - Voila: Voice-Language Foundation Models for Real-Time Autonomous Interaction and Voice Role-Play. [![arXiv-2505.02707](https://img.shields.io/badge/arXiv--2505.02707-b31b1b.svg)](https://arxiv.org/abs/2505.02707) [![Code-GitHub][im-code]](https://github.com/maitrix-org/Voila) [![HF-Model][im-hf]](https://huggingface.co/maitrix-org/Voila-autonomous-preview) 🔓
  - _The Autonomous preview fuses parallel stream embeddings for simultaneous listening and speaking. Do not infer the same behaviour for Base or Chat._
- **[2025-05] [Interspeech'25]** **SALM-Duplex** - SALM-Duplex: Efficient and Direct Duplex Modeling for Speech-to-Speech Language Model. [![arXiv-2505.15670](https://img.shields.io/badge/arXiv--2505.15670-b31b1b.svg)](https://arxiv.org/abs/2505.15670) [![Code-GitHub][im-code]](https://github.com/NVIDIA/NeMo) [![Docs-Link][im-docs]](https://docs.nvidia.com/nemo/speech/nightly/speechlm2/models.html) 🧩
  - _Direct duplex SpeechLM with asymmetric user/assistant audio channels._
- **[2025-05]** **DuplexS2S** - NeMo SpeechLM2 DuplexS2S Model. [![Code-GitHub][im-code]](https://github.com/NVIDIA/NeMo) [![Docs-Link][im-docs]](https://docs.nvidia.com/nemo/speech/nightly/speechlm2/models.html) 🧩
  - _Direct speech-to-speech model with separate text and audio token heads on a shared backbone. Distinct from the DuplexSTT plus EAR-TTS cascade._
- **[2025-03] [CVPR'26]** **MoshiVis** - Vision-Speech Models: Teaching Speech Models to Converse about Images. [![arXiv-2503.15633](https://img.shields.io/badge/arXiv--2503.15633-b31b1b.svg)](https://arxiv.org/abs/2503.15633) [![Website-Link][im-web]](https://kyutai.org/moshivis/) [![Code-GitHub][im-code]](https://github.com/kyutai-labs/moshivis) [![HF-Model][im-hf]](https://huggingface.co/kyutai/moshika-vis-pytorch-bf16) 🔓
  - _Gated cross-attention lets Moshi discuss an image while listening and speaking simultaneously. The checkpoint bundles the vision encoder._
- **[2025-02]** **DuplexMamba** - DuplexMamba: Enhancing Real-time Speech Conversations with Duplex and Streaming Capabilities. [![arXiv-2502.11123](https://img.shields.io/badge/arXiv--2502.11123-b31b1b.svg)](https://arxiv.org/abs/2502.11123) [![Code-GitHub][im-code]](https://github.com/khfs/DuplexMamba) [![HF-Model][im-hf]](https://huggingface.co/Xiangyu1/DuplexMamba) 🔓
  - _State-space duplex speech dialogue with efficient dual-stream processing._
- **[2025-01]** **RTS2S-DG** - Real-Time Textless Dialogue Generation. [![arXiv-2501.04877](https://img.shields.io/badge/arXiv--2501.04877-b31b1b.svg)](https://arxiv.org/abs/2501.04877) [![Code-GitHub][im-code]](https://github.com/mailong25/rts2s-dg) 🧩
  - _Textless real-time dual-stream speech dialogue generation system._
- **[2024-11]** **Hertz-dev** - Hertz-dev: An Open Full-Duplex Audio Foundation Model. [![Code-GitHub][im-code]](https://github.com/Standard-Intelligence/hertz-dev) [![HF-Model][im-hf]](https://huggingface.co/si-pbc/hertz-dev) [![Blog-Link][im-blog]](https://si.inc/posts/hertz-dev/) 🔓
  - _Audio-only autoregressive base model for bidirectional speech, not an instruction-tuned voice assistant._
- **[2024-10] [NeurIPS 2024 Workshop]** **Parrot** - Parrot: Autoregressive Spoken Dialogue Language Modeling with Decoder-only Transformers. [![Website-Link][im-web]](https://neurips.cc/virtual/2024/workshop/84706) [![Docs-Link][im-docs]](https://openreview.net/forum?id=Ttndg2Jl5F) 📄
  - _Pretrains on single-channel audio, then predicts pairs of aligned tokens from two speaker channels during dialogue fine-tuning._
- [⭐️] **[2024-09] [ICLR'25]** **Moshi** - Moshi: a speech-text foundation model for real-time dialogue. [![arXiv-2410.00037](https://img.shields.io/badge/arXiv--2410.00037-b31b1b.svg)](https://arxiv.org/abs/2410.00037) [![Website-Link][im-web]](https://moshi-chat.kyutai.org/) [![Code-GitHub][im-code]](https://github.com/kyutai-labs/moshi) [![HF-Model][im-hf]](https://huggingface.co/kyutai/moshiko-pytorch-bf16) [![Blog-Link][im-blog]](https://kyutai.org/blog/2024-09-18-moshi-release/) 🔓
  - _Hierarchical RQ-Transformer with parallel user/system audio streams for native duplex; released as Moshiko (male) and Moshika (female) voice checkpoints._
- **[2024-09]** **MiniCPM-Duo / DUO** - Enabling Real-Time Conversations with Minimal Training Costs. [![arXiv-2409.11727](https://img.shields.io/badge/arXiv--2409.11727-b31b1b.svg)](https://arxiv.org/abs/2409.11727) [![Docs-Link][im-docs]](https://aclanthology.org/2025.ccl-1.85/) 📄
  - _Channel-division multiplexing decodes input and response text in parallel. This is distinct from MiniCPM-Duplex's time-division approach and from MiniCPM-o._
- **[2024-08] [AAAI'25]** **LSLM** - Language Model Can Listen While Speaking. [![arXiv-2408.02622](https://img.shields.io/badge/arXiv--2408.02622-b31b1b.svg)](https://arxiv.org/abs/2408.02622) [![Website-Link][im-web]](https://doi.org/10.1609/aaai.v39i23.34665) 📄
  - _A streaming listening encoder and an autoregressive speech channel feed the decoder simultaneously. An IRQ token can terminate speech early on interruption._
- [⭐️] **[2022-03]** **dGSLM** - Generative Spoken Dialogue Language Modeling. [![arXiv-2203.16502](https://img.shields.io/badge/arXiv--2203.16502-b31b1b.svg)](https://arxiv.org/abs/2203.16502) [![Website-Link][im-web]](https://dl.fbaipublicfiles.com/textless_nlp/dgslm/checkpoints/speech_dlm/speech_dlm_base.pt) [![Code-GitHub][im-code]](https://github.com/facebookresearch/fairseq/tree/main/examples/textless_nlp/dgslm) 🔓
  - _Two Transformer towers use cross-attention to generate both speakers’ unit streams in parallel, including overlapping speech and laughter._

<a id="duplex-tdm"></a>
### 2.3 Learned Sync: Time-Division / Chunk / State Tokens

- **[2026-12]** **Sage-Interaction** - Sage-Interaction, an Omni Interaction Model with Agentic Task Delegation. [![arXiv-2612.02084](https://img.shields.io/badge/arXiv--2612.02084-b31b1b.svg)](https://arxiv.org/abs/2612.02084) [![Website-Link][im-web]](https://internlm.github.io/Sage-Interaction/) [![Code-GitHub][im-code]](https://github.com/InternLM/Sage-Interaction) [![HF-Model][im-hf]](https://huggingface.co/internlm/Sage-Interaction) 🔓
  - _Every audiovisual second the 9B front-end chooses listen, speak or delegate. The backend sees only the task request; its ID-tagged result returns as a tool message for the front-end to voice later._
- [⭐️] **[2026-12]** **MiniCPM-o 5.5** - MiniCPM-o 5.5 Full-Duplex Omni Agent with OmniAgent-Flow. [![Website-Link][im-web]](https://github.com/OpenBMB/MiniCPM-o) [![Docs-Link][im-docs]](https://platform.modelbest.cn/console/docs/api/o5_5) 🔒
  - _OmniAgent-Flow interleaves speech, reasoning and tool calls across time slices. Set `fc_duplex: true` for tools and external events. The Dec 23 release is an API; CPM-o Desktop is a separate open runtime._
- **[2026-12]** **LiveAct** - LiveAct: A Lightweight Agentic Full-Duplex Speech-to-Speech Framework. [![arXiv-2612.32383](https://img.shields.io/badge/arXiv--2612.32383-b31b1b.svg)](https://arxiv.org/abs/2612.32383) [![Code-GitHub][im-code]](https://github.com/ictnlp/LiveAct) [![HF-Model][im-hf]](https://huggingface.co/ICTNLP/LiveAct) 🔓
  - _A one-second loop sends unspoken task descriptions to a worker that binds tool arguments. Results rejoin at chunk boundaries. Released weights are LoRA and an audio projector for MiniCPM-o 4.5._
- [⭐️] **[2026-12]** **Inkling Interaction** - Thinking Machines Lab Inkling Interaction. [![Blog-Link][im-blog]](https://thinkingmachines.ai/news/inkling-interaction/) 🔒
  - _Each 200 ms micro-turn can fork parallel decoding branches that call tools or manage multiple backend sessions. Results merge into the live stream. US playground and limited partner API preview._
- **[2026-12]** **D2-Omni** - Can Your Large Language Model Play Rock Paper Scissors with You? [![arXiv-2612.31981](https://img.shields.io/badge/arXiv--2612.31981-b31b1b.svg)](https://arxiv.org/abs/2612.31981) [![Website-Link][im-web]](https://penguinfish1688.github.io/D2-Omni/) [![HF-Model][im-hf]](https://huggingface.co/penguinfish1688/D2-Omni-mix-v2-step3000) 🔓
  - _Adds 1 FPS vision to D2 while keeping 80 ms speech updates. The linked experimental checkpoint is not identified as the exact evaluation build._
- **[2026-11]** **ZPFly-Omni** - ZPFly-Omni Streaming Multimodal Dialogue with Spoken Tool Calling. [![HF-Model][im-hf]](https://huggingface.co/AustinZhang/ZPFly-Omni) 🔓
  - _Realtime-Venus-Omni adaptation for English and Chinese. One-second audio chunks, visual context and tool calls share the same front-end._
- **[2026-11]** **Speculative Listening** - Decode Before You Hear: Speculative Listening for Chunk-Interleaved Full-Duplex Speech Language Models. [![arXiv-2611.06982](https://img.shields.io/badge/arXiv--2611.06982-b31b1b.svg)](https://arxiv.org/abs/2611.06982) 📄
  - _Drafts the next chunk under an assumed silent input during idle compute, then verifies against incoming audio. TickTock-Bench separates speech and tool-call decoding delays._
- [⭐️] **[2026-11]** **Qwen-Audio-3.1-Live** - Qwen-Audio-3.1-Live with Interleaved Speech States and Asynchronous Delegation. [![Website-Link][im-web]](https://help.aliyun.com/zh/model-studio/qwen-audio-live) [![Blog-Link][im-blog]](https://qwenaudio.github.io/blog/qwen-audio-3-1-live/) [![Docs-Link][im-docs]](https://www.alibabacloud.com/help/en/model-studio/qwen-audio-live-client-events) 🔒
  - _`qwen-audio-3.1-live` is the service. Its duplex front-end interleaves audio and assistant state (`session.model=qwen-audio-4.0-realtime-preview`, `turn_detection.type=duplex`). Client apps return updates by `delegation_id`; Responses mode manages delivery on the server._
- **[2026-11]** **Higgs Realtime Duplex** - Higgs Realtime Duplex: Face to Face, Working in the Background. [![Website-Link][im-web]](https://www.boson.ai/higgs-realtime-duplex) [![Blog-Link][im-blog]](https://www.boson.ai/blog/higgs-realtime-duplex) 📄
  - _Technology preview, not the 1.5 API. The front-end aligns voice and visual events in 160 ms chunks, calls tools directly and selectively delegates harder requests._
- **[2026-11]** **Duopra** - Duopra: From Full-Duplex Conversation to Full-Duplex Agency. [![arXiv-2611.25773](https://img.shields.io/badge/arXiv--2611.25773-b31b1b.svg)](https://arxiv.org/abs/2611.25773) [![Code-GitHub][im-code]](https://github.com/cyChen2003/duopra) [![HF-Model][im-hf]](https://huggingface.co/Chechen123/Duopra) 🧩
  - _One policy decides floor state, spoken words and unvoiced actions each second. Delegation is an optional tool on the same channel. Training code is public; checkpoint access is gated._
- **[2026-11]** **Duo v1** - Duo: A Reciprocal World Model for Full-Duplex Interaction. [![arXiv-2611.15131](https://img.shields.io/badge/arXiv--2611.15131-b31b1b.svg)](https://arxiv.org/abs/2611.15131) [![Website-Link][im-web]](https://duo-v1.github.io/) [![Code-GitHub][im-code]](https://github.com/inclusionAI/Duo) [![HF-Model][im-hf]](https://huggingface.co/inclusionAI/Duo-1.0-causal-base) 🔓
  - _An Intent model decides how to participate while Realization generates causal audio and video chunks. Both sides can act at once. This is distinct from MiniCPM-Duo._
- **[2026-11]** **Awaken Full Duplex** - An LLM Is All You Need: Data-Efficient Adaptation to Full-Duplex, Word-Level Spoken Dialogue. [![arXiv-2611.14774](https://img.shields.io/badge/arXiv--2611.14774-b31b1b.svg)](https://arxiv.org/abs/2611.14774) [![Website-Link][im-web]](https://avera-labs.github.io/AwakenFullDuplex-Qwen3Omni/) [![Code-GitHub][im-code]](https://github.com/avera-labs/AwakenFullDuplex-Qwen3Omni) [![HF-Model][im-hf]](https://huggingface.co/openmartdev/AwakenFullDuplex-Qwen3Omni) 🔓
  - _Adapts a frozen Qwen3-Omni backbone with word-level timing decisions every 80 ms. A separate Talker renders the timed words._
- **[2026-10]** **D2** - D2: High-Capability Full-Duplex Spoken Language Models from Half-Duplex Backbones. [![arXiv-2610.17124](https://img.shields.io/badge/arXiv--2610.17124-b31b1b.svg)](https://arxiv.org/abs/2610.17124) [![Website-Link][im-web]](https://d2-duplex-demo.github.io/) 📄
  - _Converts half-duplex SLMs into fine-grained full-duplex models via decoder-free streaming adaptation; Qwen3-Omni-D2 reports 99.2% turn-taking TOR and VoiceBench 70.1._
- **[2026-09]** **SALMONN-duo** - SALMONN-duo: Adaptive Dual-System Coordination for Full-Duplex Voice Agents. [![arXiv-2609.34247](https://img.shields.io/badge/arXiv--2609.34247-b31b1b.svg)](https://arxiv.org/abs/2609.34247) 📄
  - _The speech front-end interleaves 80 ms blocks, delegates selectively and integrates asynchronous results. No public implementation or checkpoint was verified._
- [⭐️] **[2026-09]** **Realtime-Venus** - Realtime-Venus: A full-duplex interaction system with asynchronous delegation. [![arXiv-2609.13814](https://img.shields.io/badge/arXiv--2609.13814-b31b1b.svg)](https://arxiv.org/abs/2609.13814) [![Website-Link][im-web]](https://realtime-venus.github.io/) [![Code-GitHub][im-code]](https://github.com/inclusionAI/Realtime-Venus) [![HF-Model][im-hf]](https://huggingface.co/inclusionAI/Realtime-Venus) 🔓
  - _Separate 9B Audio and Omni front-ends use one-second chunks on a shared timeline for input, speech and delegation events. A second loop executes tasks asynchronously._
- [⭐️] **[2026-09]** **Gander** - Multimodal Duplex Interaction Agent. [![arXiv-2609.08977](https://img.shields.io/badge/arXiv--2609.08977-b31b1b.svg)](https://arxiv.org/abs/2609.08977) [![Website-Link][im-web]](https://omni-interaction-gander.github.io/Omni-Interaction-Agent/) [![Code-GitHub][im-code]](https://github.com/Omni-Interaction-Gander/Omni-Interaction-Agent) [![HF-Model][im-hf]](https://huggingface.co/Gander-Omni/Gander) 🔓
  - _The MiniCPM-o 4.5 front-end interleaves audiovisual input, control tokens and replies in one-second units while the Brain handles longer tasks._
- **[2026-09]** **AdaptDuplex** - AdaptDuplex: From Static to Adaptive Full-Duplex Spoken Dialogue. [![arXiv-2609.29217](https://img.shields.io/badge/arXiv--2609.29217-b31b1b.svg)](https://arxiv.org/abs/2609.29217) 📄
  - _Behaviour tokens and adaptive windows on Qwen3-Omni via SFT+GRPO._
- **[2026-08]** **JoyAI-Talker** - JoyAI-Talker: Full-Duplex Speech Interactive Large Model Built for Empathetic Voice Agents. [![arXiv-2608.01119](https://img.shields.io/badge/arXiv--2608.01119-b31b1b.svg)](https://arxiv.org/abs/2608.01119) [![Website-Link][im-web]](https://research.joyai.com/joyai-talker) 📄
  - _Joy-Duplex uses interaction-state tokens for turn control. The Thinker and Talker handle semantics and expressive speech; this is not the JoyAI-VL-Interaction checkpoint._
- **[2026-06]** **DuplexOmni** - DuplexOmni: Real-Time Listening, Seeing, Thinking, and Speaking for Full-Duplex Interaction. [![arXiv-2606.09186](https://img.shields.io/badge/arXiv--2606.09186-b31b1b.svg)](https://arxiv.org/abs/2606.09186) [![Code-GitHub][im-code]](https://github.com/MuyeHuang/DuplexOmni) [![HF-Model][im-hf]](https://huggingface.co/MuyeHuang/DuplexOmni) 🔓
  - _A streaming audiovisual interaction layer generates speech while a pluggable thinking layer handles complex reasoning and tools asynchronously._
- **[2026-06]** **BayLing-Duplex** - BayLing-Duplex: Native Full-Duplex Speech Dialogue with a Single Autoregressive LLM. [![arXiv-2606.14528](https://img.shields.io/badge/arXiv--2606.14528-b31b1b.svg)](https://arxiv.org/abs/2606.14528) [![Code-GitHub][im-code]](https://github.com/BayLing-Models/BayLing-Duplex) [![HF-Model][im-hf]](https://huggingface.co/BayLing-Models/BayLing-Duplex) 🔓
  - _Interleaves blocks of user speech, reply text and assistant speech in one autoregressive sequence. Four dialogue-state tokens replace a separate turn controller._
- **[2026-05]** **TML-Interaction-Small** - Interaction Models: A Scalable Approach to Human-AI Collaboration. [![Blog-Link][im-blog]](https://thinkingmachines.ai/blog/interaction-models/) 🔒
  - _The May 11 research preview describes time-aligned micro-turns and a background reasoning model. Distinct from December's Inkling Interaction._
- **[2026-05]** **DuplexSLA** - DuplexSLA: A Full-Duplex Spoken Language Model with Synchronized Speech, Language, and Action. [![arXiv-2605.20755](https://img.shields.io/badge/arXiv--2605.20755-b31b1b.svg)](https://arxiv.org/abs/2605.20755) [![Code-GitHub][im-code]](https://github.com/hyzhang24/DuplexSLA) 🧩
  - _Jointly models user audio, assistant speech and structured actions in 160 ms chunks. The public resource includes DuplexSLA-Bench; full model weights were not verified._
- [⭐️] **[2026-04]** **MiniCPM-o 4.5** - MiniCPM-o 4.5: Towards Real-Time Full-Duplex Omni-Modal Interaction. [![arXiv-2604.27393](https://img.shields.io/badge/arXiv--2604.27393-b31b1b.svg)](https://arxiv.org/abs/2604.27393) [![Code-GitHub][im-code]](https://github.com/OpenBMB/MiniCPM-o) [![HF-Model][im-hf]](https://huggingface.co/openbmb/MiniCPM-o-4_5) 🔓
  - _9B omni model with time-multiplexed audio/video/output streams on device._
- **[2026-02]** **Covo-Audio-Chat-FD** - Covo-Audio Technical Report. [![arXiv-2602.09823](https://img.shields.io/badge/arXiv--2602.09823-b31b1b.svg)](https://arxiv.org/abs/2602.09823) [![Website-Link][im-web]](https://huggingface.co/tencent/Covo-Audio-Chat) 📄
  - _The report describes a full-duplex FD variant. The linked model card is for the separate turn-based Chat checkpoint, not the FD weights._
- **[2025-09]** **FLM-Audio** - FLM-Audio: Natural Monologues Improves Native Full-Duplex Chatbots via Dual Training. [![arXiv-2509.02521](https://img.shields.io/badge/arXiv--2509.02521-b31b1b.svg)](https://arxiv.org/abs/2509.02521) [![Code-GitHub][im-code]](https://github.com/cofe-ai/flm-audio) [![HF-Model][im-hf]](https://huggingface.co/CofeAI/FLM-Audio) 🔓
  - _Native duplex speech model with intrinsic monologue for planning._
- **[2025-08]** **TurnGuide** - TurnGuide: Enhancing Meaningful Full Duplex Spoken Interactions via Dynamic Turn-Level Text-Speech Interleaving. [![arXiv-2508.07375](https://img.shields.io/badge/arXiv--2508.07375-b31b1b.svg)](https://arxiv.org/abs/2508.07375) 📄
  - _GLM-4-Voice dual-channel model with 400ms chunk interleaving and text guidance._
- **[2025-05] [NeurIPS'25]** **SALMONN-omni** - SALMONN-omni: A Standalone Speech LLM without Codec Injection for Full-duplex Conversation. [![arXiv-2505.17060](https://img.shields.io/badge/arXiv--2505.17060-b31b1b.svg)](https://arxiv.org/abs/2505.17060) 📄
  - _Uses a streaming speech encoder without adding audio codec tokens to the language model's vocabulary._
- **[2025-05] [Interspeech'25]** **SALM-Duplex** - SALM-Duplex: Efficient and Direct Duplex Modeling for Speech-to-Speech Language Model. [![arXiv-2505.15670](https://img.shields.io/badge/arXiv--2505.15670-b31b1b.svg)](https://arxiv.org/abs/2505.15670) [![Code-GitHub][im-code]](https://github.com/NVIDIA/NeMo) [![Docs-Link][im-docs]](https://docs.nvidia.com/nemo/speech/nightly/speechlm2/models.html) 🧩
  - _Direct duplex SpeechLM with asymmetric user/assistant audio channels._
- **[2025-02]** **DuplexMamba** - DuplexMamba: Enhancing Real-time Speech Conversations with Duplex and Streaming Capabilities. [![arXiv-2502.11123](https://img.shields.io/badge/arXiv--2502.11123-b31b1b.svg)](https://arxiv.org/abs/2502.11123) [![Code-GitHub][im-code]](https://github.com/khfs/DuplexMamba) [![HF-Model][im-hf]](https://huggingface.co/Xiangyu1/DuplexMamba) 🔓
  - _State-space duplex speech dialogue with efficient dual-stream processing._
- **[2025-01]** **MinMo** - MinMo: A Multimodal Large Language Model for Seamless Voice Interaction. [![arXiv-2501.06282](https://img.shields.io/badge/arXiv--2501.06282-b31b1b.svg)](https://arxiv.org/abs/2501.06282) [![Website-Link][im-web]](https://qwenaudio.github.io/minmo/) 📄
  - _Multimodal SLM paper exploring full-duplex voice interaction regimes._
- **[2024-11]** **Freeze-Omni** - Freeze-Omni: A Smart and Low Latency Speech-to-speech Dialogue Model with Frozen LLM. [![arXiv-2411.00774](https://img.shields.io/badge/arXiv--2411.00774-b31b1b.svg)](https://arxiv.org/abs/2411.00774) [![Code-GitHub][im-code]](https://github.com/VITA-MLLM/Freeze-Omni) [![HF-Model][im-hf]](https://huggingface.co/VITA-MLLM/Freeze-Omni) 🔓
  - _Combines external speech-onset detection with a learned three-state chunk classifier. The released speech modules require a separate Qwen2-7B-Instruct backbone._
- **[2024-10] [ACL'25]** **OmniFlatten** - OmniFlatten: An End-to-end GPT Model for Seamless Voice Conversation. [![arXiv-2410.17799](https://img.shields.io/badge/arXiv--2410.17799-b31b1b.svg)](https://arxiv.org/abs/2410.17799) [![Website-Link][im-web]](https://omniflatten.github.io/) 📄
  - _Flattens speech conversation into a single sequence for duplex GPT modeling._
- **[2024-09] [EMNLP'24]** **SyncLLM** - Beyond Turn-Based Interfaces: Synchronous LLMs as Full-Duplex Dialogue Agents. [![arXiv-2409.15594](https://img.shields.io/badge/arXiv--2409.15594-b31b1b.svg)](https://arxiv.org/abs/2409.15594) [![Website-Link][im-web]](https://syncllm.cs.washington.edu/) 📄
  - _Synchronous timeline tokens coordinate listening and speaking jointly._
- **[2024-06] [EMNLP'24]** **MiniCPM-Duplex** - Beyond the Turn-Based Game: Enabling Real-Time Conversations with Duplex Models. [![arXiv-2406.15718](https://img.shields.io/badge/arXiv--2406.15718-b31b1b.svg)](https://arxiv.org/abs/2406.15718) [![Code-GitHub][im-code]](https://github.com/thunlp/duplex-model) [![HF-Model][im-hf]](https://huggingface.co/xinrongzhang2022/MiniCPM-duplex) 🔓
  - _Time-division multiplexing over time slices lets a text LLM take new input while generating; not a complete S2S model with a built-in audio codec._

<a id="duplex-documented"></a>
### 2.4 Documented Full Duplex (Sync Undisclosed)

- **[2026-12]** **MOSS-Live 1.1** - MOSS-Live 1.1 with Proactive Vision and Asynchronous Tasks. [![Website-Link][im-web]](https://www.moss.cn/en/models/moss-live) [![Blog-Link][im-blog]](https://www.moss.cn/blog/moss-live-1-1-upgrade-outperforms-gpt-doubao-interaction) [![Docs-Link][im-docs]](https://platform.moss.cn/docs/models/moss-live-1.1) 🔒
  - _Dec 14 update: selects when to join a group conversation, watches for visual cues and delegates longer tasks. Video requires WebSocket; WebRTC is audio-only. The 1.0 ID now routes to 1.1._
- [⭐️] **[2026-12]** **Gemini Live Duplex 1** - Gemini Live Duplex 1 for Full-Duplex Audio and Video. [![Website-Link][im-web]](https://ai.google.dev/gemini-api/docs/changelog) [![Blog-Link][im-blog]](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-live-duplex-1/) [![Docs-Link][im-docs]](https://ai.google.dev/gemini-api/docs/live-api/duplex) 🔒
  - _Live Interactions API only (`v1beta`). Processes 200 ms audio frames and 1 FPS video while speaking; a bundled background model reasons and calls tools. Not the turn-based `gemini-live-1`._
- [⭐️] **[2026-12]** **GPT-Live-1.2** - OpenAI GPT-Live-1.2 with Live Video Input and Audio-Aware Delegation. [![Website-Link][im-web]](https://developers.openai.com/api/docs/guides/live-delegation) [![Blog-Link][im-blog]](https://developers.openai.com/api/docs/changelog) [![Docs-Link][im-docs]](https://developers.openai.com/api/docs/models/gpt-live-1.2) 🔒
  - _Adds WebRTC video and startup-only `speech_eagerness`. With `include_input_audio` enabled at session creation, Responses delegation sends the transcript plus up to the final 15 seconds of available caller audio from the latest turn. Off by default._
- **[2026-11]** **Fish Audio Live 3** - Fish Audio Live 3 Full-Duplex Voice Interaction Layer. [![Website-Link][im-web]](https://docs.fish.audio/developer-guide/getting-started/changelog) [![Blog-Link][im-blog]](https://fish.audio/blog/introducing-live-3/) [![Docs-Link][im-docs]](https://docs.fish.audio/features/duplex-api) 🔒
  - _Introduced Nov 10; Duplex API GA Dec 7. `live-3` manages turn-taking, speech and interruption reports while the application supplies reply text, dialogue policy and tools._
- [⭐️] **[2026-10]** **GPT-Live-1.1** - OpenAI GPT-Live-1.1 and GPT-Live-1.1 Quip. [![Website-Link][im-web]](https://deploymentsafety.openai.com/gpt-live-1-1) [![Blog-Link][im-blog]](https://developers.openai.com/api/docs/changelog) [![Docs-Link][im-docs]](https://developers.openai.com/api/docs/models/gpt-live-1.1) 🔒
  - _October product rollout; `gpt-live-1.1` reached the API on 2026-11-19 with improved multilingual transcription and accent consistency. WebRTC standby pauses inference until speech resumes._
- [⭐️] **[2026-08]** **SeedRealtime / Doubao-Seed-Realtime-1.0** - SeedRealtime: An Audio-Visual Full-Duplex LLM. [![Website-Link][im-web]](https://docs.volcengine.com/docs/doubao-voice/product-dynamics-1?lang=zh) [![Blog-Link][im-blog]](https://seed.bytedance.com/en/seedrealtime) [![Docs-Link][im-docs]](https://docs.volcengine.com/docs/doubao-voice/seedrealtime?lang=zh) 🔒
  - _Announced Aug 5; listed by Volcengine in November. `session.model=1.3.0.0` adds camera or screen frames (up to 2 FPS) to duplex speech for visual triggers and tool use._
- **[2026-07]** **GPT-Live-1 mini** - OpenAI GPT-Live-1 mini for ChatGPT Voice. [![Blog-Link][im-blog]](https://openai.com/index/introducing-gpt-live/) [![Docs-Link][im-docs]](https://deploymentsafety.openai.com/gpt-live-1-1) 🔒
  - _July ChatGPT Voice model succeeded by GPT-Live-1.1 Quip. These are product names, not documented Live API model IDs._
- [⭐️] **[2026-07]** **GPT-Live-1** - GPT-Live 1: Native Full-Duplex Voice with Backend Delegation. [![Website-Link][im-web]](https://developers.openai.com/api/docs/deprecations) [![Blog-Link][im-blog]](https://developers.openai.com/api/docs/changelog) [![Docs-Link][im-docs]](https://developers.openai.com/api/docs/models/gpt-live-1) 🔒
  - _Audio/text front-end with Responses or client delegation. API GA 2026-09-10; `gpt-live-1` was deprecated on 2026-12-01 with shutdown scheduled for 2027-06-01._
- [⭐️] **[2026-04]** **Seeduplex** - Doubao Seeduplex: Native Full-Duplex Speech Interaction Model. [![Blog-Link][im-blog]](https://research.doubao.com/en/seeduplex) 🔒
  - _ByteDance native full-duplex speech model for continuous bidirectional talk._

<a id="dual-system"></a>
## 🧠 3. Brain–Cerebellum Dual Systems

In a dual system the fast conversational front-end runs alongside a slower reasoner or agent and receives its results. A semantic Thinker plus an acoustic Talker alone is not enough. Section 3.3 also covers related routing and prefetch designs without continuous concurrency.

<a id="dual-concepts"></a>
### 3.1 Concepts & Research Designs

- **[2026-09]** **SALMONN-duo** - SALMONN-duo: Adaptive Dual-System Coordination for Full-Duplex Voice Agents. [![arXiv-2609.34247](https://img.shields.io/badge/arXiv--2609.34247-b31b1b.svg)](https://arxiv.org/abs/2609.34247) 📄
  - _The speech front-end interleaves 80 ms blocks, delegates selectively and integrates asynchronous results. No public implementation or checkpoint was verified._
- **[2025-10]** **Mind-Paced Speaking / Step-Audio R1.1** - Mind-Paced Speaking: A Dual-Brain Approach to Real-Time Reasoning in Spoken Language Models. [![arXiv-2510.09592](https://img.shields.io/badge/arXiv--2510.09592-b31b1b.svg)](https://arxiv.org/abs/2510.09592) [![Code-GitHub][im-code]](https://github.com/stepfun-ai/Step-Audio-R1) [![HF-Model][im-hf]](https://huggingface.co/stepfun-ai/Step-Audio-R1.1) 🔓
  - _Formulation and articulation share LLM weights. The Step-Audio R1.1 checkpoint released in January 2026 takes audio or text and outputs text; speech playback needs separate TTS._
- **[2025-02] [ACL'25]** **DPT-Agent** - Leveraging Dual Process Theory in Language Agent Framework for Real-time Simultaneous Human-AI Collaboration. [![arXiv-2502.11882](https://img.shields.io/badge/arXiv--2502.11882-b31b1b.svg)](https://arxiv.org/abs/2502.11882) [![Website-Link][im-web]](https://aclanthology.org/2025.acl-long.206/) [![Code-GitHub][im-code]](https://github.com/sjtu-marl/DPT-Agent) 🧩
  - _Combines fast action policies with asynchronous reflection for collaborative tasks. A design reference, not a speech model._
- [⭐️] **[2024-10] [NeurIPS'24 Workshop]** **Talker-Reasoner** - Agents Thinking Fast and Slow: A Talker-Reasoner Architecture. [![arXiv-2410.08328](https://img.shields.io/badge/arXiv--2410.08328-b31b1b.svg)](https://arxiv.org/abs/2410.08328) [![Website-Link][im-web]](https://openreview.net/forum?id=xPhcP6rbI4) 📄
  - _Canonical fast Talker + slow Reasoner dual-system for conversational agents._
- **[2024-10]** **Async-Tool FSM** - Asynchronous Tool Usage for Real-Time Agents. [![arXiv-2410.21620](https://img.shields.io/badge/arXiv--2410.21620-b31b1b.svg)](https://arxiv.org/abs/2410.21620) 📄
  - _Event-driven FSM runtime for non-blocking tools in realtime agents, effectively a System-2 running beside the talker._
- **[2021-10]** **SOFAI** - Thinking Fast and Slow in AI: the Role of Metacognition. [![arXiv-2110.01834](https://img.shields.io/badge/arXiv--2110.01834-b31b1b.svg)](https://arxiv.org/abs/2110.01834) [![Website-Link][im-web]](https://research.ibm.com/publications/thinking-fast-and-slow-in-ai-the-role-of-metacognition) 📄
  - _Cognitive dual-process architecture motivating fast/slow AI system designs._

<a id="dual-open"></a>
### 3.2 Released Dual-System Models & Runtimes

- **[2026-12]** **X-Live Dual** - X-Live: Concurrent Speaking and Acting in Real-Time Voice Agents. [![arXiv-2612.14829](https://img.shields.io/badge/arXiv--2612.14829-b31b1b.svg)](https://arxiv.org/abs/2612.14829) [![Website-Link][im-web]](https://hengtaowu.github.io/xlive/) [![Code-GitHub][im-code]](https://github.com/HengtaoWu/xlive) [![HF-Model][im-hf]](https://huggingface.co/HengtaoWu/X-Live-Dual) 🧩
  - _A cascaded voice front-end shares prefill across dialogue and gated tool branches. The latter can delegate, update, inspect or cancel a task during speech. Dual weights are gated; Base is ungated._
- **[2026-12]** **Sage-Interaction** - Sage-Interaction, an Omni Interaction Model with Agentic Task Delegation. [![arXiv-2612.02084](https://img.shields.io/badge/arXiv--2612.02084-b31b1b.svg)](https://arxiv.org/abs/2612.02084) [![Website-Link][im-web]](https://internlm.github.io/Sage-Interaction/) [![Code-GitHub][im-code]](https://github.com/InternLM/Sage-Interaction) [![HF-Model][im-hf]](https://huggingface.co/internlm/Sage-Interaction) 🔓
  - _Every audiovisual second the 9B front-end chooses listen, speak or delegate. The backend sees only the task request; its ID-tagged result returns as a tool message for the front-end to voice later._
- **[2026-12]** **LiveAct** - LiveAct: A Lightweight Agentic Full-Duplex Speech-to-Speech Framework. [![arXiv-2612.32383](https://img.shields.io/badge/arXiv--2612.32383-b31b1b.svg)](https://arxiv.org/abs/2612.32383) [![Code-GitHub][im-code]](https://github.com/ictnlp/LiveAct) [![HF-Model][im-hf]](https://huggingface.co/ICTNLP/LiveAct) 🔓
  - _A one-second loop sends unspoken task descriptions to a worker that binds tool arguments. Results rejoin at chunk boundaries. Released weights are LoRA and an audio projector for MiniCPM-o 4.5._
- **[2026-12]** **CPM-o Desktop** - OpenBMB Desktop Interaction Harness for Full-Duplex Speech and Background Agents. [![Website-Link][im-web]](https://openbmb.cn/en/application/cpm-o-desktop) [![Code-GitHub][im-code]](https://github.com/OpenBMB/CPM-o-Desktop) [![Docs-Link][im-docs]](https://openbmb.cn/docs/en/applications/cpmo-desktop/reference/config) 🧩
  - _Pairs a realtime speech endpoint with a separately configured task model or coding agent. The runtime controls permissions and returns a short spoken summary while keeping full results on screen._
- [⭐️] **[2026-12]** **AmphionLive-1.0** - AmphionLive: An Open-Source Full-Duplex Voice Interaction Agent. [![arXiv-2612.13684](https://img.shields.io/badge/arXiv--2612.13684-b31b1b.svg)](https://arxiv.org/abs/2612.13684) [![Website-Link][im-web]](https://amphionlive.github.io/) [![Code-GitHub][im-code]](https://github.com/AmphionTeam/AmphionLive) [![HF-Model][im-hf]](https://huggingface.co/AmphionLive/AmphionLive-1.0-9B) [![Data-Link][im-data]](https://huggingface.co/datasets/AmphionLive/EmiliaDuplex) 🔓
  - _An 80 ms yield head monitors interruptions even after text generation ends. The Thinker can call tools directly or delegate longer jobs to a backend agent; the streaming Talker is separate._
- **[2026-10]** **Jarvis** - Jarvis: Coordination Deserves a Brain of Its Own in Agentic Interactive Models. [![arXiv-2610.23804](https://img.shields.io/badge/arXiv--2610.23804-b31b1b.svg)](https://arxiv.org/abs/2610.23804) [![Website-Link][im-web]](https://amphionteam.github.io/Jarvis-Demo/) [![Code-GitHub][im-code]](https://github.com/AmphionTeam/Jarvis) 🧩
  - _Dual-system coordination harness for Jarvis-Audio/Omni; JEV selects typed, version-bound task operations, while code validates execution and result delivery._
- **[2026-10]** **DuplexAgent-RSI** - DuplexAgent-RSI: Recursive Harness Improvement for Full-Duplex Voice Agent Collaboration. [![arXiv-2610.11299](https://img.shields.io/badge/arXiv--2610.11299-b31b1b.svg)](https://arxiv.org/abs/2610.11299) [![Website-Link][im-web]](https://amphionteam.github.io/DuplexAgent-RSI-Demo/) [![Code-GitHub][im-code]](https://github.com/AmphionTeam/DuplexAgent-RSI) 🧩
  - _Six editable harness modules coordinate duplex speech and delegation. The November code release includes the simulator and a loop that revises the harness from timed failure traces._
- [⭐️] **[2026-09]** **qwen-audio-agent** - Qwen-Audio-Agent Technical Report. [![arXiv-2609.25195](https://img.shields.io/badge/arXiv--2609.25195-b31b1b.svg)](https://arxiv.org/abs/2609.25195) [![Code-GitHub][im-code]](https://github.com/QwenAudio/qwen-audio-agent) 🧩
  - _The runtime separates stopping speech from canceling a job, and finishing execution from delivering the result. The background agent has its own context and can request authorization._
- [⭐️] **[2026-09]** **Realtime-Venus** - Realtime-Venus: A full-duplex interaction system with asynchronous delegation. [![arXiv-2609.13814](https://img.shields.io/badge/arXiv--2609.13814-b31b1b.svg)](https://arxiv.org/abs/2609.13814) [![Website-Link][im-web]](https://realtime-venus.github.io/) [![Code-GitHub][im-code]](https://github.com/inclusionAI/Realtime-Venus) [![HF-Model][im-hf]](https://huggingface.co/inclusionAI/Realtime-Venus) 🔓
  - _Separate 9B Audio and Omni front-ends use one-second chunks on a shared timeline for input, speech and delegation events. A second loop executes tasks asynchronously._
- [⭐️] **[2026-09]** **Gander** - Multimodal Duplex Interaction Agent. [![arXiv-2609.08977](https://img.shields.io/badge/arXiv--2609.08977-b31b1b.svg)](https://arxiv.org/abs/2609.08977) [![Website-Link][im-web]](https://omni-interaction-gander.github.io/Omni-Interaction-Agent/) [![Code-GitHub][im-code]](https://github.com/Omni-Interaction-Gander/Omni-Interaction-Agent) [![HF-Model][im-hf]](https://huggingface.co/Gander-Omni/Gander) 🔓
  - _The MiniCPM-o 4.5 front-end interleaves audiovisual input, control tokens and replies in one-second units while the Brain handles longer tasks._
- **[2026-06]** **JoyAI-VL-Interaction** - JoyAI-VL-Interaction: Real-Time Vision-Language Interaction Intelligence. [![arXiv-2606.14777](https://img.shields.io/badge/arXiv--2606.14777-b31b1b.svg)](https://arxiv.org/abs/2606.14777) [![Code-GitHub][im-code]](https://github.com/jd-opensource/JoyAI-VL-Interaction) [![HF-Model][im-hf]](https://huggingface.co/jdopensource/JoyAI-VL-Interaction) [![Data-Link][im-data]](https://huggingface.co/datasets/jdopensource/JoyAI-VL-Interaction) 🔓
  - _The vision-language model decides each second whether to stay silent, respond or delegate. Voice interaction uses ASR and TTS around the model._
- **[2026-06]** **DuplexOmni** - DuplexOmni: Real-Time Listening, Seeing, Thinking, and Speaking for Full-Duplex Interaction. [![arXiv-2606.09186](https://img.shields.io/badge/arXiv--2606.09186-b31b1b.svg)](https://arxiv.org/abs/2606.09186) [![Code-GitHub][im-code]](https://github.com/MuyeHuang/DuplexOmni) [![HF-Model][im-hf]](https://huggingface.co/MuyeHuang/DuplexOmni) 🔓
  - _A streaming audiovisual interaction layer generates speech while a pluggable thinking layer handles complex reasoning and tools asynchronously._
- **[2026-04] [ICML'26]** **MoshiRAG** - MoshiRAG: Asynchronous Knowledge Retrieval for Full-Duplex Speech Language Models. [![arXiv-2604.12928](https://img.shields.io/badge/arXiv--2604.12928-b31b1b.svg)](https://arxiv.org/abs/2604.12928) [![Code-GitHub][im-code]](https://github.com/kyutai-labs/moshi-rag) [![HF-Model][im-hf]](https://huggingface.co/kyutai/moshika-rag-pytorch-bf16) [![Blog-Link][im-blog]](https://kyutai.org/blog/2026-04-30-moshi-rag/) 🔓
  - _A retrieval token triggers asynchronous lookup while the model speaks. A reference encoder feeds the result into the ongoing reply. The public checkpoint is the front-end only._
- **[2025-09] [ICASSP'26]** **KAME** - KAME: Tandem Architecture for Enhancing Knowledge in Real-Time Speech-to-Speech Conversational AI. [![arXiv-2510.02327](https://img.shields.io/badge/arXiv--2510.02327-b31b1b.svg)](https://arxiv.org/abs/2510.02327) [![Website-Link][im-web]](https://pub.sakana.ai/kame/) [![Code-GitHub][im-code]](https://github.com/SakanaAI/kame) [![HF-Model][im-hf]](https://huggingface.co/SakanaAI/kame) 🔓
  - _The released Moshi front-end starts answering while an external oracle prepares guidance. The reference system uses separate ASR and oracle services._

<a id="dual-cascade"></a>
### 3.3 Fast–Slow Cascades & Speculative Handoff

- **[2026-11]** **ReFrame** - ReFrame: Silence-Aware Compute Reclamation for Full-Duplex Speech Models. [![arXiv-2611.01835](https://img.shields.io/badge/arXiv--2611.01835-b31b1b.svg)](https://arxiv.org/abs/2611.01835) 📄
  - _Speculates across mutual silence and stable listening frames. The runtime spends recovered GPU time on resumable retrieval and language-model workers and injects timely results._
- **[2026-11]** **Local or Escalate?** - Local or Escalate? Post-Training Expert Routing for Real-Time Duplex Speech Models. [![arXiv-2611.01639](https://img.shields.io/badge/arXiv--2611.01639-b31b1b.svg)](https://arxiv.org/abs/2611.01639) 📄
  - _A probe reads frozen MiniCPM-o 4.5 states at the listen-to-speak transition to choose a local answer or escalation. Routing at a boundary does not require two continuously active models._
- **[2026-10]** **Heartbeat Thinking** - Heartbeat Thinking: Speculative Reasoning and Tool Execution While Listening in Realtime Voice Agents. [![arXiv-2610.26233](https://img.shields.io/badge/arXiv--2610.26233-b31b1b.svg)](https://arxiv.org/abs/2610.26233) 📄
  - _Periodic Thinker calls read partial transcripts without canceling previous calls. A shared record carries completed work to the end-of-turn Responder._
- **[2026-09]** **NVIDIA FB Tools** - A frontend-backend architecture for tool calls in full-duplex speech models. [![arXiv-2609.19334](https://img.shields.io/badge/arXiv--2609.19334-b31b1b.svg)](https://arxiv.org/abs/2609.19334) [![Website-Link][im-web]](https://huggingface.co/spaces/frontend-backend-duplex/demo) 📄
  - _The duplex front-end delegates via a token and forwards a transcript. It suppresses further speech while the tool runs and repeats the returned text. The public demo is recorded._
- **[2026-06] [Interspeech'26]** **Endpoint Anticipation** - Endpoint Anticipation for Low-Latency Spoken Dialogue. [![arXiv-2606.13450](https://img.shields.io/badge/arXiv--2606.13450-b31b1b.svg)](https://arxiv.org/abs/2606.13450) [![Code-GitHub][im-code]](https://github.com/bloodraven66/EndpointAnticipation) [![HF-Model][im-hf]](https://huggingface.co/viks66/endpoint-anticipation) 🔓
  - _Predicts a likely turn end so the backend can draft early. Playback waits for a confirmed endpoint._
- **[2026-03]** **VoiceAgentRAG** - VoiceAgentRAG: Solving the RAG Latency Bottleneck in Real-Time Voice Agents Using Dual-Agent Architectures. [![arXiv-2603.02206](https://img.shields.io/badge/arXiv--2603.02206-b31b1b.svg)](https://arxiv.org/abs/2603.02206) [![Code-GitHub][im-code]](https://github.com/SalesforceAIResearch/VoiceAgentRAG) 🧩
  - _The Slow Thinker predicts follow-up topics and prefetches documents into a semantic cache. The Fast Talker checks that cache on the next request; a miss triggers retrieval._
- **[2026-03] [EMNLP Findings'26]** **RelayS2S** - RelayS2S: A Dual-Path Speculative Generation for Real-Time Dialogue. [![arXiv-2603.23346](https://img.shields.io/badge/arXiv--2603.23346-b31b1b.svg)](https://arxiv.org/abs/2603.23346) [![Website-Link][im-web]](https://aclanthology.org/2026.findings-emnlp.1201/) [![Code-GitHub][im-code]](https://github.com/mailong25/relays2s) [![HF-Model][im-hf]](https://huggingface.co/mailong225/relays2s) 🔓
  - _A verifier gates the fast speech model's draft prefix. The slower ASR–LLM path continues from the committed words rather than revising audio already heard._
- **[2026-02]** **DDTSR** - Discourse-Aware Dual-Track Streaming Response for Low-Latency Spoken Dialogue Systems. [![arXiv-2602.23266](https://img.shields.io/badge/arXiv--2602.23266-b31b1b.svg)](https://arxiv.org/abs/2602.23266) 📄
  - _Small model emits connective speech while a slow track completes reasoning._
- **[2026-01] [EMNLP'26]** **LTS-VoiceAgent** - LTS-VoiceAgent: A Listen-Think-Speak Framework for Efficient Streaming Voice Interaction via Semantic Triggering and Incremental Reasoning. [![arXiv-2601.19952](https://img.shields.io/badge/arXiv--2601.19952-b31b1b.svg)](https://arxiv.org/abs/2601.19952) [![Website-Link][im-web]](https://aclanthology.org/2026.emnlp-main.1712/) 📄
  - _The Thinker updates state during listening. The Speaker speculates before turn end but waits for confirmation before playback._
- **[2025-11] [EMNLP Findings'26]** **ConvFill** - Thinking While Speaking: Inference-Time Knowledge Transfer for Responsive and Intelligent Conversational Voice Agents. [![arXiv-2511.07397](https://img.shields.io/badge/arXiv--2511.07397-b31b1b.svg)](https://arxiv.org/abs/2511.07397) [![Website-Link][im-web]](https://convfill.cs.washington.edu/) [![Code-GitHub][im-code]](https://github.com/vysri/conversational-infill) [![HF-Model][im-hf]](https://huggingface.co/vysri/Qwen-0.6B-ConvFill) [![Data-Link][im-data]](https://huggingface.co/datasets/zenglhardt/convfill-dataset) 🔓
  - _The released Talker incorporates knowledge chunks from an external Reasoner as it speaks._
- **[2025-10] [ASRU'25]** **AsyncVoice Agent** - AsyncVoice Agent: Real-Time Explanation for LLM Planning and Reasoning. [![arXiv-2510.16156](https://img.shields.io/badge/arXiv--2510.16156-b31b1b.svg)](https://arxiv.org/abs/2510.16156) 📄
  - _Streaming explanation voice track over a slower planning/reasoning backend._
- **[2025-09]** **FireRedChat** - FireRedChat: A Pluggable, Full-Duplex Voice Interaction System with Cascaded and Semi-Cascaded Implementations. [![arXiv-2509.06502](https://img.shields.io/badge/arXiv--2509.06502-b31b1b.svg)](https://arxiv.org/abs/2509.06502) [![Website-Link][im-web]](https://fireredteam.github.io/demos/firered_chat/) [![Code-GitHub][im-code]](https://github.com/FireRedTeam/FireRedChat) 🧩
  - _Cascaded/semi-cascaded duplex with turn controller, tools, and LiveKit hosting._
- **[2025-06]** **PredGen** - PredGen: Accelerated Inference of Large Language Models through Input-Time Speculation for Real-Time Speech Interaction. [![arXiv-2506.15556](https://img.shields.io/badge/arXiv--2506.15556-b31b1b.svg)](https://arxiv.org/abs/2506.15556) [![Code-GitHub][im-code]](https://github.com/jacklishufan/PredGen) 🧩
  - _Speculates during incremental input to reduce decoding latency. The study simulates streaming input rather than evaluating a complete duplex speech system._
- **[2024-09]** **Deepgram Voice Agent** - Deepgram Voice Agent API. [![Website-Link][im-web]](https://deepgram.com/blog/voice-agent-api-generally-available) [![Blog-Link][im-blog]](https://deepgram.com/blog/introducing-ai-voice-agent-api) [![Docs-Link][im-docs]](https://developers.deepgram.com/docs/voice-agent-llm-models) 🔒
  - _Early access began September 19, 2024; GA followed June 16, 2025. The STT–LLM–TTS pipeline supports managed LLMs or a custom reasoning endpoint._
- **[2024-06]** **LiveMind** - LiveMind: Low-latency Large Language Models with Simultaneous Inference. [![arXiv-2406.14319](https://img.shields.io/badge/arXiv--2406.14319-b31b1b.svg)](https://arxiv.org/abs/2406.14319) [![Code-GitHub][im-code]](https://github.com/ChuangtaoChen-TUM/LiveMind) 🧩
  - _Simultaneous inference during streaming input for low-latency responses._

<a id="dual-closed"></a>
### 3.4 Closed Dual-System Products

- **[2026-12]** **Muse Realtime Voice** - Meta Muse Realtime Voice with Client or Server Delegation. [![Blog-Link][im-blog]](https://dev.meta.ai/resources/blog/introducing-muse-realtime-voice) [![Docs-Link][im-docs]](https://dev.meta.ai/docs/muse-realtime-voice) 🔒
  - _`muse-realtime-voice-1.0` uses discrete speech turns. Optional delegation lets the conversation continue while a client agent or server-side Muse model works in the background._
- **[2026-12]** **MOSS-Live 1.1** - MOSS-Live 1.1 with Proactive Vision and Asynchronous Tasks. [![Website-Link][im-web]](https://www.moss.cn/en/models/moss-live) [![Blog-Link][im-blog]](https://www.moss.cn/blog/moss-live-1-1-upgrade-outperforms-gpt-doubao-interaction) [![Docs-Link][im-docs]](https://platform.moss.cn/docs/models/moss-live-1.1) 🔒
  - _Dec 14 update: selects when to join a group conversation, watches for visual cues and delegates longer tasks. Video requires WebSocket; WebRTC is audio-only. The 1.0 ID now routes to 1.1._
- [⭐️] **[2026-12]** **Inkling Interaction** - Thinking Machines Lab Inkling Interaction. [![Blog-Link][im-blog]](https://thinkingmachines.ai/news/inkling-interaction/) 🔒
  - _Each 200 ms micro-turn can fork parallel decoding branches that call tools or manage multiple backend sessions. Results merge into the live stream. US playground and limited partner API preview._
- [⭐️] **[2026-12]** **Gemini Live Duplex 1** - Gemini Live Duplex 1 for Full-Duplex Audio and Video. [![Website-Link][im-web]](https://ai.google.dev/gemini-api/docs/changelog) [![Blog-Link][im-blog]](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-live-duplex-1/) [![Docs-Link][im-docs]](https://ai.google.dev/gemini-api/docs/live-api/duplex) 🔒
  - _Live Interactions API only (`v1beta`). Processes 200 ms audio frames and 1 FPS video while speaking; a bundled background model reasons and calls tools. Not the turn-based `gemini-live-1`._
- **[2026-12]** **Gemini Live 1** - Gemini Live 1 for Turn-Based Realtime Audio and Video. [![Website-Link][im-web]](https://ai.google.dev/gemini-api/docs/models/gemini-live-1) [![Blog-Link][im-blog]](https://ai.google.dev/gemini-api/docs/changelog) [![Docs-Link][im-docs]](https://ai.google.dev/gemini-api/docs/live-api) 🔒
  - _GA Dec 16 on Live Interactions and BidiGenerateContent. VAD with barge-in, proactive video and background reasoning with spoken progress updates; conversation still uses discrete turns._
- **[2026-12]** **Gemini 4 Live** - Gemini 4 Live with Background Reasoning and Proactive Video. [![Website-Link][im-web]](https://ai.google.dev/gemini-api/docs/changelog) [![Docs-Link][im-docs]](https://ai.google.dev/gemini-api/docs/models/gemini-4-live) 🔒
  - _Dec 2 release: one endpoint for fast replies or background reasoning with asynchronous tools. Proactive Video can trigger speech on camera or screen changes._
- [⭐️] **[2026-12]** **GPT-Live-1.2** - OpenAI GPT-Live-1.2 with Live Video Input and Audio-Aware Delegation. [![Website-Link][im-web]](https://developers.openai.com/api/docs/guides/live-delegation) [![Blog-Link][im-blog]](https://developers.openai.com/api/docs/changelog) [![Docs-Link][im-docs]](https://developers.openai.com/api/docs/models/gpt-live-1.2) 🔒
  - _Adds WebRTC video and startup-only `speech_eagerness`. With `include_input_audio` enabled at session creation, Responses delegation sends the transcript plus up to the final 15 seconds of available caller audio from the latest turn. Off by default._
- **[2026-11]** **Resia Fullplex-1 / 1.1** - Resia Fullplex Voice Sessions with Asynchronous Delegation. [![Blog-Link][im-blog]](https://www.resia.ai/blog/fullplex-1) [![Docs-Link][im-docs]](https://docs.resia.ai/concepts/fullplex) 🔒
  - _Fullplex-1 launched Nov 19. Both versions delegate to client code or a backend assistant. In 1.1 a separate Jev model reads recent transcripts for turn decisions, falling back to the v1 controller._
- [⭐️] **[2026-11]** **Qwen-Audio-3.1-Live** - Qwen-Audio-3.1-Live with Interleaved Speech States and Asynchronous Delegation. [![Website-Link][im-web]](https://help.aliyun.com/zh/model-studio/qwen-audio-live) [![Blog-Link][im-blog]](https://qwenaudio.github.io/blog/qwen-audio-3-1-live/) [![Docs-Link][im-docs]](https://www.alibabacloud.com/help/en/model-studio/qwen-audio-live-client-events) 🔒
  - _`qwen-audio-3.1-live` is the service. Its duplex front-end interleaves audio and assistant state (`session.model=qwen-audio-4.0-realtime-preview`, `turn_detection.type=duplex`). Client apps return updates by `delegation_id`; Responses mode manages delivery on the server._
- **[2026-11]** **MAI Realtime 1** - Microsoft MAI Realtime 1 Speech-to-Speech Model. [![Website-Link][im-web]](https://microsoft.ai/models/mai-realtime-1/) [![Blog-Link][im-blog]](https://microsoft.ai/news/introducing-mai-realtime-1/) 🔒
  - _A fast dialogue system handles acknowledgments and interruptions and calls a stronger reasoning engine when needed. Announced Nov 17 for MAI Labs and a limited Foundry preview._
- **[2026-11]** **Higgs Realtime Duplex** - Higgs Realtime Duplex: Face to Face, Working in the Background. [![Website-Link][im-web]](https://www.boson.ai/higgs-realtime-duplex) [![Blog-Link][im-blog]](https://www.boson.ai/blog/higgs-realtime-duplex) 📄
  - _Technology preview, not the 1.5 API. The front-end aligns voice and visual events in 160 ms chunks, calls tools directly and selectively delegates harder requests._
- **[2026-10]** **Sesame Agents (Oct 2026)** - Sesame Agentic Voice Assistants with Updated Conversational Speech Model. [![Website-Link][im-web]](https://link.sesame.com/docs/) [![Blog-Link][im-blog]](https://www.sesame.com/journal/a-new-form-of-eyewear) [![Docs-Link][im-docs]](https://link.sesame.com/docs/changelog/) 🔒
  - _The October voice assistants gained computer and calendar tools. Sesame Link v0.1.43 (Nov 14) adds experimental voice control of Hermes and OpenCode sessions, including interruptions and approvals._
- [⭐️] **[2026-10]** **GPT-Live-1.1** - OpenAI GPT-Live-1.1 and GPT-Live-1.1 Quip. [![Website-Link][im-web]](https://deploymentsafety.openai.com/gpt-live-1-1) [![Blog-Link][im-blog]](https://developers.openai.com/api/docs/changelog) [![Docs-Link][im-docs]](https://developers.openai.com/api/docs/models/gpt-live-1.1) 🔒
  - _October product rollout; `gpt-live-1.1` reached the API on 2026-11-19 with improved multilingual transcription and accent consistency. WebRTC standby pauses inference until speech resumes._
- **[2026-10]** **Deepgram Think-Live** - Deepgram Voice Agent with Parallel Conversation and Reasoning Models. [![Blog-Link][im-blog]](https://deepgram.com/blog/voice-agents-that-keep-the-thread) [![Docs-Link][im-docs]](https://developers.deepgram.com/docs/voice-agent-think-live) 🔒
  - _In the STT–LLM–TTS cascade, `think_live` handles backchannels, silence and fillers while `think` reasons and calls functions. Both run alongside each other._
- **[2026-09]** **StepAudio 3 Realtime** - StepAudio 3 Realtime Technical Report. [![arXiv-2609.14005](https://img.shields.io/badge/arXiv--2609.14005-b31b1b.svg)](https://arxiv.org/abs/2609.14005) [![Website-Link][im-web]](https://platform.stepfun.ai/docs/en/announcements/stepaudio-3-release) [![Blog-Link][im-blog]](https://static.stepfun.com/blog/stepaudio3/realtime/) [![Docs-Link][im-docs]](https://platform.stepfun.ai/docs/en/guides/models/stepaudio-3-realtime) 🔒
  - _Two audio streams, private reasoning during speech and asynchronous task execution. `stepaudio-3-realtime` went GA on 2026-12-18; the `-preview` ID is scheduled to stop on 2026-12-31 (UTC+8)._
- [⭐️] **[2026-09]** **Gemini 3.8 Live Extended Thinking** - Gemini 3.8 Live with Extended Thinking. [![Website-Link][im-web]](https://ai.google.dev/gemini-api/docs/changelog) [![Docs-Link][im-docs]](https://ai.google.dev/gemini-api/docs/live-api/tools) 🔒
  - _Google launched `gemini-3.8-live-extended-thinking` separately from `gemini-3.8-live` on September 15, 2026. It can speak while reasoning and supports only asynchronous function calls. March’s `gemini-3.1-flash-live-preview` supports only synchronous calls._
- [⭐️] **[2026-07]** **GPT-Live-1** - GPT-Live 1: Native Full-Duplex Voice with Backend Delegation. [![Website-Link][im-web]](https://developers.openai.com/api/docs/deprecations) [![Blog-Link][im-blog]](https://developers.openai.com/api/docs/changelog) [![Docs-Link][im-docs]](https://developers.openai.com/api/docs/models/gpt-live-1) 🔒
  - _Audio/text front-end with Responses or client delegation. API GA 2026-09-10; `gpt-live-1` was deprecated on 2026-12-01 with shutdown scheduled for 2027-06-01._
- **[2026-05]** **TML-Interaction-Small** - Interaction Models: A Scalable Approach to Human-AI Collaboration. [![Blog-Link][im-blog]](https://thinkingmachines.ai/blog/interaction-models/) 🔒
  - _The May 11 research preview describes time-aligned micro-turns and a background reasoning model. Distinct from December's Inkling Interaction._

<a id="think-while"></a>
## 💭 4. Think-while-Listening / Speaking

Methods that use listening or speaking time for causal reasoning—within one model timeline—without waiting for a full user turn or a separate backend.

- [⭐️] **[2026-12]** **Sophon-Realtime v2** - Speak Early, Commit Late: An Anchor-Producer Architecture for Thinking While Speaking in a Full-Duplex Voice Model. [![arXiv-2612.12517](https://img.shields.io/badge/arXiv--2612.12517-b31b1b.svg)](https://arxiv.org/abs/2612.12517) [![Code-GitHub][im-code]](https://github.com/adventists-ai/sophon-realtime) [![HF-Model][im-hf]](https://huggingface.co/adventists-ai/Sophon-Realtime-v2-29B) 🔓
  - _One model plays both producer and anchor. The anchor paces clauses to playback and withholds numbers or verdicts until the producer's private reasoning supports them._
- **[2026-12]** **Higgs Realtime 1.5** - Boson Higgs Realtime 1.5 with Asynchronous Tools and Visual Input. [![Blog-Link][im-blog]](https://www.boson.ai/blog/higgs-realtime-1-5) [![Docs-Link][im-docs]](https://docs.boson.ai/models/higgs-realtime/overview) 🔒
  - _Dec 3 API update: adaptive reasoning behind a spoken reply, streamed camera frames and cancellable background calls. Canceling a pending request cannot undo a completed tool action._
- **[2026-12]** **Duplex-Text-2** - Streaming Text Dialogue with Inline Reasoning and Asynchronous Tools. [![HF-Model][im-hf]](https://huggingface.co/Trelis/Duplex-text-2) 🔓
  - _An 80 ms text clock interleaves speaker-tagged input, silent reasoning chunks and asynchronous tool results. Spoken deployment still requires streaming ASR and TTS._
- **[2026-10]** **RUBATO** - RUBATO: Decoupled Clocks Allow Full-Duplex Models to Think as Fast as They Can. [![arXiv-2610.14299](https://img.shields.io/badge/arXiv--2610.14299-b31b1b.svg)](https://arxiv.org/abs/2610.14299) 📄
  - _Multistream positional encoding with independent clocks so thinking can decode at hardware-adaptive rates while realtime audio stays steady._
- **[2026-10]** **Diffuplex** - Full-duplex Spoken Language Modeling with Discrete Diffusion. [![arXiv-2610.17780](https://img.shields.io/badge/arXiv--2610.17780-b31b1b.svg)](https://arxiv.org/abs/2610.17780) [![Website-Link][im-web]](https://cchen1436.github.io/diffuplex-website) 📄
  - _AR interaction policy plus parallel discrete diffusion for response content; distinct from University of Seoul DiffuPlex (rolling masked diffusion)._
- **[2026-09] [SLT'26]** **Think-Aloud SLM** - Spoken Language Models that Think Aloud. [![arXiv-2609.26488](https://img.shields.io/badge/arXiv--2609.26488-b31b1b.svg)](https://arxiv.org/abs/2609.26488) 📄
  - _A lightweight parallel stream turns selected reasoning milestones into brief spoken progress updates, not a verbatim reasoning transcript._
- **[2026-09]** **StepAudio 3 Realtime** - StepAudio 3 Realtime Technical Report. [![arXiv-2609.14005](https://img.shields.io/badge/arXiv--2609.14005-b31b1b.svg)](https://arxiv.org/abs/2609.14005) [![Website-Link][im-web]](https://platform.stepfun.ai/docs/en/announcements/stepaudio-3-release) [![Blog-Link][im-blog]](https://static.stepfun.com/blog/stepaudio3/realtime/) [![Docs-Link][im-docs]](https://platform.stepfun.ai/docs/en/guides/models/stepaudio-3-realtime) 🔒
  - _Two audio streams, private reasoning during speech and asynchronous task execution. `stepaudio-3-realtime` went GA on 2026-12-18; the `-preview` ID is scheduled to stop on 2026-12-31 (UTC+8)._
- **[2026-07]** **Grok Voice 2.0 (Think Fast)** - Grok Voice Reasoning While Speaking. [![Blog-Link][im-blog]](https://spacexsi.com/news/grok-voice-think-fast-2) [![Docs-Link][im-docs]](https://docs.grok.com/developers/release-notes) 🔒
  - _The July 29 announcement describes reasoning during speech and early tool calls, without specifying a separate background reasoner. Version 2.0 was deprecated Oct 14._
- **[2026-07] [ACL Findings'26]** **Dual-Reasoner** - Dual-Reasoner: Bridging Interleaved Atomicity and Streaming Latency via Thinking-while-Talking. [![Website-Link][im-web]](https://aclanthology.org/2026.findings-acl.199/) 📄
  - _Alternates reasoning and speech blocks within one model. A streaming mask schedules computation during playback._
- **[2026-05]** **Wait-Think-Answer** - Learning When to Think While Listening in Large Audio-Language Models. [![arXiv-2605.27190](https://img.shields.io/badge/arXiv--2605.27190-b31b1b.svg)](https://arxiv.org/abs/2605.27190) [![Code-GitHub][im-code]](https://github.com/realAllenSong/Learning-When-to-Think-While-Listening) [![Data-Link][im-data]](https://huggingface.co/datasets/Oulasong/SRQA_Audio) 🧩
  - _Learnable controller decides when to think during listening (Qwen2.5-Omni)._
- **[2026-03] [ICML'26]** **FLAIR** - The Silent Thought: Modeling Internal Cognition in Full-Duplex Spoken Dialogue Models via Latent Reasoning. [![arXiv-2603.17837](https://img.shields.io/badge/arXiv--2603.17837-b31b1b.svg)](https://arxiv.org/abs/2603.17837) [![Website-Link][im-web]](https://icml.cc/virtual/2026/poster/62081) 📄
  - _Recursively feeds latent representations back into the model during listening instead of decoding an explicit text reasoning trace._
- **[2025-10] [ICLR'26]** **Think-while-Listening** - Can Speech LLMs Think while Listening? [![arXiv-2510.07497](https://img.shields.io/badge/arXiv--2510.07497-b31b1b.svg)](https://arxiv.org/abs/2510.07497) 📄
  - _Adds text chain-of-thought during listening before spoken answers._
- **[2025-10] [ACL'26]** **SHANKS** - SHANKS: Simultaneous Hearing and Thinking for Spoken Language Models. [![arXiv-2510.06917](https://img.shields.io/badge/arXiv--2510.06917-b31b1b.svg)](https://arxiv.org/abs/2510.06917) [![Website-Link][im-web]](https://d223302.github.io/SHANKS/) 📄
  - _Uses listening time to reason about when to interrupt or initiate a tool call before the user finishes._
- **[2025-10]** **Mind-Paced Speaking / Step-Audio R1.1** - Mind-Paced Speaking: A Dual-Brain Approach to Real-Time Reasoning in Spoken Language Models. [![arXiv-2510.09592](https://img.shields.io/badge/arXiv--2510.09592-b31b1b.svg)](https://arxiv.org/abs/2510.09592) [![Code-GitHub][im-code]](https://github.com/stepfun-ai/Step-Audio-R1) [![HF-Model][im-hf]](https://huggingface.co/stepfun-ai/Step-Audio-R1.1) 🔓
  - _Formulation and articulation share LLM weights. The Step-Audio R1.1 checkpoint released in January 2026 takes audio or text and outputs text; speech playback needs separate TTS._
- **[2025-10] [SIGDIAL'26]** **CT-SDLM** - Chronological Thinking in Full-Duplex Spoken Dialogue Language Models. [![arXiv-2510.05150](https://img.shields.io/badge/arXiv--2510.05150-b31b1b.svg)](https://arxiv.org/abs/2510.05150) [![Website-Link][im-web]](https://aclanthology.org/2026.sigdial-1.33/) 📄
  - _Explicit chronological thinking tokens during full-duplex listening._
- **[2025-08]** **Mini-Omni-Reasoner** - Mini-Omni-Reasoner: Token-Level Thinking-in-Speaking in Large Speech Models. [![arXiv-2508.15827](https://img.shields.io/badge/arXiv--2508.15827-b31b1b.svg)](https://arxiv.org/abs/2508.15827) [![Website-Link][im-web]](https://github.com/xzf-thu/Mini-Omni-Reasoner) 📄
  - _Interleaves silent thinking tokens with spoken tokens during generation._
- **[2025-07] [ICLR'26]** **STITCH** - STITCH: Simultaneous Thinking and Talking with Chunked Reasoning for Spoken Language Models. [![arXiv-2507.15375](https://img.shields.io/badge/arXiv--2507.15375-b31b1b.svg)](https://arxiv.org/abs/2507.15375) [![Website-Link][im-web]](https://d223302.github.io/STITCH/) 📄
  - _Interleaves reasoning and spoken chunks so playback can overlap with computation for the next part of the answer._

<a id="agentic"></a>
## 🛠️ 5. Agentic Interactive Models & Harness

Interactive systems that call tools, retrieve knowledge, or run long tasks while conversation continues. A harness is the runtime that organizes context, tools, task state, permissions, and result delivery—outside (or around) the front-end model.

<a id="agentic-native"></a>
### 5.1 Native Tool / RAG / Action Channels

- [⭐️] **[2026-12]** **MiniCPM-o 5.5** - MiniCPM-o 5.5 Full-Duplex Omni Agent with OmniAgent-Flow. [![Website-Link][im-web]](https://github.com/OpenBMB/MiniCPM-o) [![Docs-Link][im-docs]](https://platform.modelbest.cn/console/docs/api/o5_5) 🔒
  - _OmniAgent-Flow interleaves speech, reasoning and tool calls across time slices. Set `fc_duplex: true` for tools and external events. The Dec 23 release is an API; CPM-o Desktop is a separate open runtime._
- **[2026-12]** **Higgs Realtime 1.5** - Boson Higgs Realtime 1.5 with Asynchronous Tools and Visual Input. [![Blog-Link][im-blog]](https://www.boson.ai/blog/higgs-realtime-1-5) [![Docs-Link][im-docs]](https://docs.boson.ai/models/higgs-realtime/overview) 🔒
  - _Dec 3 API update: adaptive reasoning behind a spoken reply, streamed camera frames and cancellable background calls. Canceling a pending request cannot undo a completed tool action._
- **[2026-12]** **HY Realtime** - Tencent Hunyuan End-to-End Voice Interaction via TRTC. [![Website-Link][im-web]](https://cloud.tencent.com/document/product/647/142547) [![Docs-Link][im-docs]](https://cloud.tencent.com/document/product/647/140385) 🔒
  - _Dec 21 TRTC documentation: `trtc-hy` supports semantic turn detection, reply preparation during input, search and function calls. The application supplies the MCP service; no video in this S2S mode._
- **[2026-12]** **Fish Audio Realtime1-Mini** - Realtime1-Mini Audio Reasoning and Tool Calling with Streaming Turn Detection. [![Code-GitHub][im-code]](https://github.com/fishaudio/fish-realtime) [![HF-Model][im-hf]](https://huggingface.co/fishaudio/realtime1-mini-thinker) [![Blog-Link][im-blog]](https://fish.audio/blog/fish-audio-realtime1-mini/) 🔓
  - _The open Thinker reads audio directly and emits text or tool calls. Self-hosting pairs it with ATD and streaming TTS; the hosted speech system uses the separate Live 3 model._
- **[2026-12]** **Duplex-Text-2** - Streaming Text Dialogue with Inline Reasoning and Asynchronous Tools. [![HF-Model][im-hf]](https://huggingface.co/Trelis/Duplex-text-2) 🔓
  - _An 80 ms text clock interleaves speaker-tagged input, silent reasoning chunks and asynchronous tool results. Spoken deployment still requires streaming ASR and TTS._
- **[2026-12]** **AmphionLive-VoiceControl-9B** - AmphionLive Streaming Voice Control for Desktop Actions. [![Code-GitHub][im-code]](https://github.com/AmphionTeam/AmphionLive) [![HF-Model][im-hf]](https://huggingface.co/AmphionLive/AmphionLive-VoiceControl-9B) 🔓
  - _The Dec 16 checkpoint listens every 80 ms but generates tool calls and display text at decoder speed. Its yield head stays active during generation; unlike AmphionLive-1.0 it has no Talker._
- [⭐️] **[2026-12]** **AmphionLive-1.0** - AmphionLive: An Open-Source Full-Duplex Voice Interaction Agent. [![arXiv-2612.13684](https://img.shields.io/badge/arXiv--2612.13684-b31b1b.svg)](https://arxiv.org/abs/2612.13684) [![Website-Link][im-web]](https://amphionlive.github.io/) [![Code-GitHub][im-code]](https://github.com/AmphionTeam/AmphionLive) [![HF-Model][im-hf]](https://huggingface.co/AmphionLive/AmphionLive-1.0-9B) [![Data-Link][im-data]](https://huggingface.co/datasets/AmphionLive/EmiliaDuplex) 🔓
  - _An 80 ms yield head monitors interruptions even after text generation ends. The Thinker can call tools directly or delegate longer jobs to a backend agent; the streaming Talker is separate._
- **[2026-11]** **ZPFly-Omni** - ZPFly-Omni Streaming Multimodal Dialogue with Spoken Tool Calling. [![HF-Model][im-hf]](https://huggingface.co/AustinZhang/ZPFly-Omni) 🔓
  - _Realtime-Venus-Omni adaptation for English and Chinese. One-second audio chunks, visual context and tool calls share the same front-end._
- **[2026-11]** **Duopra** - Duopra: From Full-Duplex Conversation to Full-Duplex Agency. [![arXiv-2611.25773](https://img.shields.io/badge/arXiv--2611.25773-b31b1b.svg)](https://arxiv.org/abs/2611.25773) [![Code-GitHub][im-code]](https://github.com/cyChen2003/duopra) [![HF-Model][im-hf]](https://huggingface.co/Chechen123/Duopra) 🧩
  - _One policy decides floor state, spoken words and unvoiced actions each second. Delegation is an optional tool on the same channel. Training code is public; checkpoint access is gated._
- **[2026-10]** **Rime Prism** - Rime Prism Speech-to-Speech Model with Editable Intermediate Text. [![Blog-Link][im-blog]](https://www.rime.ai/resources/prism-first-speech-to-speech-for-enterprise) [![Docs-Link][im-docs]](https://docs.rime.ai/docs/changelog) 🔒
  - _Tool calls run in parallel with speech. An intermediate text checkpoint lets the application inspect or rewrite what will be said before playback._
- **[2026-10]** **Phonic-1 / 1.1** - Phonic Speech-to-Speech Agents with Early Tool Execution. [![Website-Link][im-web]](https://phonic.ai/blog/phonic-1) [![Blog-Link][im-blog]](https://phonic.ai/blog/phonic-1-1) 🔒
  - _Phonic-1 (Oct 29) can initiate a tool call before the caller finishes. The Nov 23 update targets hesitation and competing background speech._
- **[2026-10]** **Nova 2.5 Sonic** - Amazon Nova 2.5 Sonic. [![Website-Link][im-web]](https://aws.amazon.com/about-aws/whats-new/2026/10/amazon-nova-2.5-Sonic/) [![Docs-Link][im-docs]](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-nova-2-5-sonic.html) 🔒
  - _`amazon.nova-2-5-sonic` uses Bedrock bidirectional streaming with configurable interruptions. Tool calls can run asynchronously while dialogue continues._
- **[2026-10]** **Heard Enough to Act** - Heard Enough to Act: Early Tool Calling in Spoken Dialogue Systems. [![arXiv-2610.34653](https://img.shields.io/badge/arXiv--2610.34653-b31b1b.svg)](https://arxiv.org/abs/2610.34653) 📄
  - _Synthetic dialogues label the earliest audio prefix that identifies a tool and all required arguments. A chunk-level policy marks readiness for a downstream call formatter._
- **[2026-10]** **Apriel Voice 27B Preview** - Apriel Voice 27B Preview: An Open Model for Speech, Reasoning, and Tool Use. [![arXiv-2610.40738](https://img.shields.io/badge/arXiv--2610.40738-b31b1b.svg)](https://arxiv.org/abs/2610.40738) [![HF-Model][im-hf]](https://huggingface.co/ServiceNow-AI/Apriel-Voice-27B-preview) 🔓
  - _Maps speech into a Gemma 4 backbone and generates text or structured tool calls. Turn control and speech synthesis remain application responsibilities._
- **[2026-09]** **StepAudio 3 Realtime** - StepAudio 3 Realtime Technical Report. [![arXiv-2609.14005](https://img.shields.io/badge/arXiv--2609.14005-b31b1b.svg)](https://arxiv.org/abs/2609.14005) [![Website-Link][im-web]](https://platform.stepfun.ai/docs/en/announcements/stepaudio-3-release) [![Blog-Link][im-blog]](https://static.stepfun.com/blog/stepaudio3/realtime/) [![Docs-Link][im-docs]](https://platform.stepfun.ai/docs/en/guides/models/stepaudio-3-realtime) 🔒
  - _Two audio streams, private reasoning during speech and asynchronous task execution. `stepaudio-3-realtime` went GA on 2026-12-18; the `-preview` ID is scheduled to stop on 2026-12-31 (UTC+8)._
- **[2026-09]** **Qwen3.8-Omni-Flash-Realtime** - Qwen3.8-Omni: Towards Native Omni-Modal Agents. [![arXiv-2609.25611](https://img.shields.io/badge/arXiv--2609.25611-b31b1b.svg)](https://arxiv.org/abs/2609.25611) [![Code-GitHub][im-code]](https://github.com/QwenLM/Qwen-Live-Harness) [![Docs-Link][im-docs]](https://www.alibabacloud.com/help/en/model-studio/qwen3-8-omni-flash-realtime) 🔒
  - _Streams audio and image frames, supports interruption and function or MCP tools, and returns audio and text. The standard `qwen3.8-omni-flash` endpoint outputs text only._
- [⭐️] **[2026-09]** **Qwen-Audio-3.1-Realtime** - Qwen-Audio-3.1-Realtime: Towards Reliable Agentic Voice Interaction. [![arXiv-2609.25176](https://img.shields.io/badge/arXiv--2609.25176-b31b1b.svg)](https://arxiv.org/abs/2609.25176) [![Website-Link][im-web]](https://qwenaudio.github.io/qwen-audio-3.1-realtime/) [![Blog-Link][im-blog]](https://qwenaudio.github.io/blog/qwen-audio-3-1-realtime/) [![Docs-Link][im-docs]](https://www.alibabacloud.com/help/en/model-studio/qwen-audio-3-1-realtime-flash) 🔒
  - _Plus and Flash (added 2026-10-27) separate turn control from reply generation. The report's persistent-task harness uses a 3.0 front-end; see 3.1 Live for integrated delegation._
- **[2026-09]** **NemotronLabs VoiceChat 11B** - NemotronLabs VoiceChat: An Open Full-duplex Speech-to-Speech Model with Tool Calling Capabilities. [![arXiv-2609.21967](https://img.shields.io/badge/arXiv--2609.21967-b31b1b.svg)](https://arxiv.org/abs/2609.21967) [![Code-GitHub][im-code]](https://github.com/NVIDIA-NeMo/Speech/tree/nemotron-labs-voicechat) [![HF-Model][im-hf]](https://huggingface.co/nvidia/NVIDIA-NemotronLabs-VoiceChat-11B) 🔓
  - _A streaming encoder feeds parallel assistant-text and function-call heads. An auxiliary RNN-T transcribes the user, and streaming TTS renders the reply._
- [⭐️] **[2026-07]** **gpt-realtime-2.1** - OpenAI GPT Realtime 2.1 / 2.1 mini. [![Website-Link][im-web]](https://developers.openai.com/api/docs/changelog) [![Docs-Link][im-docs]](https://developers.openai.com/api/docs/models/gpt-realtime-2.1) 🔒
  - _Released July 6 on `/v1/realtime` with configurable reasoning and tool use. This is a separate API from delegated GPT-Live sessions._
- **[2026-05]** **DuplexSLA** - DuplexSLA: A Full-Duplex Spoken Language Model with Synchronized Speech, Language, and Action. [![arXiv-2605.20755](https://img.shields.io/badge/arXiv--2605.20755-b31b1b.svg)](https://arxiv.org/abs/2605.20755) [![Code-GitHub][im-code]](https://github.com/hyzhang24/DuplexSLA) 🧩
  - _Jointly models user audio, assistant speech and structured actions in 160 ms chunks. The public resource includes DuplexSLA-Bench; full model weights were not verified._
- **[2026-04] [ACL'26]** **VoxMind** - VoxMind: An End-to-End Agentic Spoken Dialogue System. [![arXiv-2604.15710](https://img.shields.io/badge/arXiv--2604.15710-b31b1b.svg)](https://arxiv.org/abs/2604.15710) [![Code-GitHub][im-code]](https://github.com/MM-Speech/VoxMind) [![HF-Model][im-hf]](https://huggingface.co/leungtianle/VoxMind) 🔓
  - _End-to-end agentic spoken dialogue with planning and tool execution._
- **[2026-04] [ICML'26]** **MoshiRAG** - MoshiRAG: Asynchronous Knowledge Retrieval for Full-Duplex Speech Language Models. [![arXiv-2604.12928](https://img.shields.io/badge/arXiv--2604.12928-b31b1b.svg)](https://arxiv.org/abs/2604.12928) [![Code-GitHub][im-code]](https://github.com/kyutai-labs/moshi-rag) [![HF-Model][im-hf]](https://huggingface.co/kyutai/moshika-rag-pytorch-bf16) [![Blog-Link][im-blog]](https://kyutai.org/blog/2026-04-30-moshi-rag/) 🔓
  - _A retrieval token triggers asynchronous lookup while the model speaks. A reference encoder feeds the result into the ongoing reply. The public checkpoint is the front-end only._
- **[2025-12]** **Nova 2 Sonic** - Amazon Nova 2 Sonic: Bidirectional Speech with Async Tools. [![Website-Link][im-web]](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-nova-2-sonic.html) [![Docs-Link][im-docs]](https://docs.aws.amazon.com/nova/latest/nova2-userguide/sonic-async-tools.html) 🔒
  - _User corrections do not automatically cancel pending tool calls. Results still reach the model, which decides whether they remain relevant. Bedrock lists this version as active._
- **[2025-10] [ICML'26]** **Stream RAG** - Stream RAG: Instant and Accurate Spoken Dialogue Systems with Streaming Tool Usage. [![arXiv-2510.02044](https://img.shields.io/badge/arXiv--2510.02044-b31b1b.svg)](https://arxiv.org/abs/2510.02044) [![Website-Link][im-web]](https://proceedings.mlr.press/v306/arora26a.html) 📄
  - _Predicts and issues tool queries before the user finishes speaking, then incorporates retrieved text into the spoken reply._
- **[2025-07]** **Voxtral** - Voxtral. [![arXiv-2507.13264](https://img.shields.io/badge/arXiv--2507.13264-b31b1b.svg)](https://arxiv.org/abs/2507.13264) [![Website-Link][im-web]](https://huggingface.co/mistralai/Voxtral-Mini-3B-2507) [![HF-Model][im-hf]](https://huggingface.co/mistralai/Voxtral-Small-24B-2507) [![Blog-Link][im-blog]](https://mistral.ai/news/voxtral) 🔓
  - _Mini (3B) and Small (24B) take speech directly and generate text or function calls. Neither generates spoken replies._
- **[2025-07]** **Step-Audio 2** - Step-Audio 2 Technical Report. [![arXiv-2507.16632](https://img.shields.io/badge/arXiv--2507.16632-b31b1b.svg)](https://arxiv.org/abs/2507.16632) [![Website-Link][im-web]](https://chat.stepfun.com/research/en/step-audio2) [![Docs-Link][im-docs]](https://platform.stepfun.com/docs/zh/guides/models/deprecations) 🔒
  - _The full model supports native tool calls. StepFun listed 2026-12-24 as the planned retirement date for the hosted `step-audio-2` and `step-audio-2-mini` IDs, not a confirmed shutdown. The separate mini weights are unaffected._
- **[2025-06]** **UITron-Speech** - UITron-Speech: Towards Automated GUI Agents Based on Speech Instructions. [![arXiv-2506.11127](https://img.shields.io/badge/arXiv--2506.11127-b31b1b.svg)](https://arxiv.org/abs/2506.11127) [![Code-GitHub][im-code]](https://github.com/UITron-hub/UITron-Speech) [![HF-Model][im-hf]](https://huggingface.co/hj611/qwen25_omni_stage2_d1) 🔓
  - _Predicts GUI actions from a spoken instruction and a screenshot. The benchmarks use synthesized instructions, not continuous mid-action corrections._
- **[2025-02] [ACL'25]** **WavRAG** - WavRAG: Audio-Integrated Retrieval Augmented Generation for Spoken Dialogue Models. [![arXiv-2502.14727](https://img.shields.io/badge/arXiv--2502.14727-b31b1b.svg)](https://arxiv.org/abs/2502.14727) [![Website-Link][im-web]](https://aclanthology.org/2025.acl-long.613/) 📄
  - _WavRetriever searches a joint audio and text index directly from speech, without first transcribing the query._
- **[2025-01]** **GLM-Realtime** - Zhipu GLM-Realtime audiovisual API. [![Docs-Link][im-docs]](https://docs.bigmodel.cn/cn/guide/models/sound-and-video/glm-realtime) 🔒
  - _The WebSocket API accepts audio and video frames, supports function calls and offers server or client VAD. Barge-in support alone does not establish native speech duplex._
- **[2024-12]** **AsyncLM** - Asynchronous LLM Function Calling. [![arXiv-2412.07017](https://img.shields.io/badge/arXiv--2412.07017-b31b1b.svg)](https://arxiv.org/abs/2412.07017) 📄
  - _Non-blocking function calls with interrupt tokens when results return._

<a id="agentic-harness"></a>
### 5.2 Interaction Harness & Runtimes

- **[2026-12]** **X-Live Dual** - X-Live: Concurrent Speaking and Acting in Real-Time Voice Agents. [![arXiv-2612.14829](https://img.shields.io/badge/arXiv--2612.14829-b31b1b.svg)](https://arxiv.org/abs/2612.14829) [![Website-Link][im-web]](https://hengtaowu.github.io/xlive/) [![Code-GitHub][im-code]](https://github.com/HengtaoWu/xlive) [![HF-Model][im-hf]](https://huggingface.co/HengtaoWu/X-Live-Dual) 🧩
  - _A cascaded voice front-end shares prefill across dialogue and gated tool branches. The latter can delegate, update, inspect or cancel a task during speech. Dual weights are gated; Base is ungated._
- **[2026-12]** **SHINE / Talk2Switch** - Speak, Plan, Switch: A Benchmark and Interactive Agent Harness for Acting on Evolving User Intent. [![arXiv-2612.37610](https://img.shields.io/badge/arXiv--2612.37610-b31b1b.svg)](https://arxiv.org/abs/2612.37610) [![Website-Link][im-web]](https://geyi-fan.github.io/Talk2Switch/) 📄
  - _A versioned task manager rejects stale plans after spoken revisions. Talk2Switch tests whether a robot can switch goals from the physical state left by earlier actions, without resetting._
- **[2026-12]** **MiniSkydive** - MiniSkydive: Exploring Open-Source Full-Duplex Agents for Real-Time Computer Use and Interaction. [![arXiv-2612.35593](https://img.shields.io/badge/arXiv--2612.35593-b31b1b.svg)](https://arxiv.org/abs/2612.35593) [![Code-GitHub][im-code]](https://github.com/MiG-NJU/MiniSkydive) 🧩
  - _Separates continuous speech and screen perception from interruptible GUI execution. Fast actions and slower planning share one model context with on-demand recall of raw history._
- **[2026-12]** **LiveAct** - LiveAct: A Lightweight Agentic Full-Duplex Speech-to-Speech Framework. [![arXiv-2612.32383](https://img.shields.io/badge/arXiv--2612.32383-b31b1b.svg)](https://arxiv.org/abs/2612.32383) [![Code-GitHub][im-code]](https://github.com/ictnlp/LiveAct) [![HF-Model][im-hf]](https://huggingface.co/ICTNLP/LiveAct) 🔓
  - _A one-second loop sends unspoken task descriptions to a worker that binds tool arguments. Results rejoin at chunk boundaries. Released weights are LoRA and an audio projector for MiniCPM-o 4.5._
- **[2026-12]** **L3Voice-4B** - Mid-Layer Speech Alignment: From 2.4-Second Closed-Form Ridge to Local Full-Duplex Tool-Using Voice Agents. [![arXiv-2612.14970](https://img.shields.io/badge/arXiv--2612.14970-b31b1b.svg)](https://arxiv.org/abs/2612.14970) [![Code-GitHub][im-code]](https://github.com/aswincsekar/l3-voice) [![HF-Model][im-hf]](https://huggingface.co/aswincsekar/L3Voice-4B) 🔓
  - _The released bridge injects Whisper encoder features into layer 3 of a frozen Qwen3.5-4B. A local MLX runtime handles echo cancellation, interruptions and asynchronous tools._
- [⭐️] **[2026-12]** **Inkling Interaction** - Thinking Machines Lab Inkling Interaction. [![Blog-Link][im-blog]](https://thinkingmachines.ai/news/inkling-interaction/) 🔒
  - _Each 200 ms micro-turn can fork parallel decoding branches that call tools or manage multiple backend sessions. Results merge into the live stream. US playground and limited partner API preview._
- **[2026-12]** **CPM-o Desktop** - OpenBMB Desktop Interaction Harness for Full-Duplex Speech and Background Agents. [![Website-Link][im-web]](https://openbmb.cn/en/application/cpm-o-desktop) [![Code-GitHub][im-code]](https://github.com/OpenBMB/CPM-o-Desktop) [![Docs-Link][im-docs]](https://openbmb.cn/docs/en/applications/cpmo-desktop/reference/config) 🧩
  - _Pairs a realtime speech endpoint with a separately configured task model or coding agent. The runtime controls permissions and returns a short spoken summary while keeping full results on screen._
- [⭐️] **[2026-12]** **AmphionLive-1.0** - AmphionLive: An Open-Source Full-Duplex Voice Interaction Agent. [![arXiv-2612.13684](https://img.shields.io/badge/arXiv--2612.13684-b31b1b.svg)](https://arxiv.org/abs/2612.13684) [![Website-Link][im-web]](https://amphionlive.github.io/) [![Code-GitHub][im-code]](https://github.com/AmphionTeam/AmphionLive) [![HF-Model][im-hf]](https://huggingface.co/AmphionLive/AmphionLive-1.0-9B) [![Data-Link][im-data]](https://huggingface.co/datasets/AmphionLive/EmiliaDuplex) 🔓
  - _An 80 ms yield head monitors interruptions even after text generation ends. The Thinker can call tools directly or delegate longer jobs to a backend agent; the streaming Talker is separate._
- **[2026-12]** **ALICE / Project Alicization** - Project Alicization Technical Report: Building ALICE, a Modular Full-Duplex AI Companion with Long-Term Memory and Expressive Speech. [![arXiv-2612.28911](https://img.shields.io/badge/arXiv--2612.28911-b31b1b.svg)](https://arxiv.org/abs/2612.28911) [![Code-GitHub][im-code]](https://github.com/kkcc-1/Alicization) [![HF-Model][im-hf]](https://huggingface.co/kkcc-x/Alice-Live) 🧩
  - _Drafts speech speculatively but waits for the user to yield before external writes. Longer tasks use ACP. The linked weights cover TTS adapters and a style tagger, not the entire agent._
- [⭐️] **[2026-11]** **Qwen-Audio-3.1-Live** - Qwen-Audio-3.1-Live with Interleaved Speech States and Asynchronous Delegation. [![Website-Link][im-web]](https://help.aliyun.com/zh/model-studio/qwen-audio-live) [![Blog-Link][im-blog]](https://qwenaudio.github.io/blog/qwen-audio-3-1-live/) [![Docs-Link][im-docs]](https://www.alibabacloud.com/help/en/model-studio/qwen-audio-live-client-events) 🔒
  - _`qwen-audio-3.1-live` is the service. Its duplex front-end interleaves audio and assistant state (`session.model=qwen-audio-4.0-realtime-preview`, `turn_detection.type=duplex`). Client apps return updates by `delegation_id`; Responses mode manages delivery on the server._
- **[2026-10]** **SteerablePlex** - SteerablePlex: Can We Steer Full-Duplex Models? [![arXiv-2610.12201](https://img.shields.io/badge/arXiv--2610.12201-b31b1b.svg)](https://arxiv.org/abs/2610.12201) 📄
  - _Actor-director harness with online instruction injection and GDPO; introduces SimIF-Bench for simulator instruction following._
- **[2026-10]** **Sesame Agents (Oct 2026)** - Sesame Agentic Voice Assistants with Updated Conversational Speech Model. [![Website-Link][im-web]](https://link.sesame.com/docs/) [![Blog-Link][im-blog]](https://www.sesame.com/journal/a-new-form-of-eyewear) [![Docs-Link][im-docs]](https://link.sesame.com/docs/changelog/) 🔒
  - _The October voice assistants gained computer and calendar tools. Sesame Link v0.1.43 (Nov 14) adds experimental voice control of Hermes and OpenCode sessions, including interruptions and approvals._
- **[2026-10]** **Jarvis** - Jarvis: Coordination Deserves a Brain of Its Own in Agentic Interactive Models. [![arXiv-2610.23804](https://img.shields.io/badge/arXiv--2610.23804-b31b1b.svg)](https://arxiv.org/abs/2610.23804) [![Website-Link][im-web]](https://amphionteam.github.io/Jarvis-Demo/) [![Code-GitHub][im-code]](https://github.com/AmphionTeam/Jarvis) 🧩
  - _Dual-system coordination harness for Jarvis-Audio/Omni; JEV selects typed, version-bound task operations, while code validates execution and result delivery._
- **[2026-10]** **Heartbeat Thinking** - Heartbeat Thinking: Speculative Reasoning and Tool Execution While Listening in Realtime Voice Agents. [![arXiv-2610.26233](https://img.shields.io/badge/arXiv--2610.26233-b31b1b.svg)](https://arxiv.org/abs/2610.26233) 📄
  - _Periodic Thinker calls read partial transcripts without canceling previous calls. A shared record carries completed work to the end-of-turn Responder._
- **[2026-10]** **DuplexAgent-RSI** - DuplexAgent-RSI: Recursive Harness Improvement for Full-Duplex Voice Agent Collaboration. [![arXiv-2610.11299](https://img.shields.io/badge/arXiv--2610.11299-b31b1b.svg)](https://arxiv.org/abs/2610.11299) [![Website-Link][im-web]](https://amphionteam.github.io/DuplexAgent-RSI-Demo/) [![Code-GitHub][im-code]](https://github.com/AmphionTeam/DuplexAgent-RSI) 🧩
  - _Six editable harness modules coordinate duplex speech and delegation. The November code release includes the simulator and a loop that revises the harness from timed failure traces._
- [⭐️] **[2026-09]** **qwen-audio-agent** - Qwen-Audio-Agent Technical Report. [![arXiv-2609.25195](https://img.shields.io/badge/arXiv--2609.25195-b31b1b.svg)](https://arxiv.org/abs/2609.25195) [![Code-GitHub][im-code]](https://github.com/QwenAudio/qwen-audio-agent) 🧩
  - _The runtime separates stopping speech from canceling a job, and finishing execution from delivering the result. The background agent has its own context and can request authorization._
- **[2026-09]** **Venus Harness** - Realtime-Venus Harness: Dual-Loop Task Execution and Speech Delivery. [![Code-GitHub][im-code]](https://github.com/inclusionAI/Realtime-Venus) 🧩
  - _Runtime organizing Venus task loops, permissions, and speech delivery._
- **[2026-09]** **Gander Runtime** - Gander Agent Orchestration Runtime. [![Code-GitHub][im-code]](https://github.com/Omni-Interaction-Gander/Omni-Interaction-Agent) 🧩
  - _Task state machine, permissions, context, and delivery for Gander._
- [⭐️] **[2026-08]** **Qwen-Live-Harness** - Qwen-Live-Harness: Realtime Perception, Watch, and Task Delegation. [![Code-GitHub][im-code]](https://github.com/QwenLM/Qwen-Live-Harness) 🧩
  - _Realtime perception + proactive watch + task delegation runtime._
- **[2026-07]** **Qwen-MM-Plugins** - Qwen-MM-Plugins: Multimodal Tools for Existing Agent Harnesses. [![Code-GitHub][im-code]](https://github.com/QwenLM/Qwen-MM-Plugins) 🧩
  - _Plugin pack adding multimodal tools into existing agent harnesses._
- **[2026-07]** **Cicero** - Cicero: Self-Hosted Voice Client for Coding Agent Harnesses. [![Code-GitHub][im-code]](https://github.com/5uck1ess/cicero) 🧩
  - _Local voice client for Claude Code, Codex, Gemini, or ACP harnesses._
- **[2026-07]** **AnovaX** - AnovaX: A Local, Multi-Agent Voice Assistant with LLM Planning, Typed Executors, and Adaptive Recovery. [![arXiv-2607.15367](https://img.shields.io/badge/arXiv--2607.15367-b31b1b.svg)](https://arxiv.org/abs/2607.15367) 📄
  - _Local multi-agent voice assistant with typed executors and adaptive recovery._
- **[2026-03]** **StreamingClaw** - StreamingClaw Technical Report. [![arXiv-2603.22120](https://img.shields.io/badge/arXiv--2603.22120-b31b1b.svg)](https://arxiv.org/abs/2603.22120) [![Website-Link][im-web]](https://jackyu6.github.io/StreamingClaw-Page/) 📄
  - _A monitoring agent watches live video for requested events and triggers alerts or tools. The report describes vision and text input with synthesized speech output._
- **[2026-03]** **DuplexCascade** - DuplexCascade: Full-Duplex Speech-to-Speech Dialogue with VAD-Free Cascaded ASR-LLM-TTS Pipeline and Micro-Turn Optimization. [![arXiv-2603.09180](https://img.shields.io/badge/arXiv--2603.09180-b31b1b.svg)](https://arxiv.org/abs/2603.09180) [![Code-GitHub][im-code]](https://github.com/sbintuitions/DuplexCascade) 🧩
  - _VAD-free cascaded duplex system using micro-turn control policies._
- **[2025-12]** **gamechat** - gamechat: Voice Supervisor for Coding Agents. [![Code-GitHub][im-code]](https://github.com/zdql/gamechat) 🧩
  - _Realtime voice front-end delegates named tasks to Claude Code/Codex._
- **[2025-12]** **XTalk** - X-Talk: On the Underestimated Potential of Modular Speech-to-Speech Dialogue System. [![arXiv-2512.18706](https://img.shields.io/badge/arXiv--2512.18706-b31b1b.svg)](https://arxiv.org/abs/2512.18706) [![Code-GitHub][im-code]](https://github.com/xcc-zach/xtalk) 🧩
  - _System-level full-duplex voice interaction with engineered sync layers._
- **[2025-10]** **VoiceMode** - VoiceMode: MCP Voice Tools for Coding Agents. [![Website-Link][im-web]](https://voicemode.dev) [![Code-GitHub][im-code]](https://github.com/mbailey/voicemode) 🧩
  - _MCP server/plugin adding voice conversation tools to coding agents._
- **[2025-09]** **Strands BidiAgent** - AWS Strands BidiAgent for Bidirectional Voice Agents. [![Blog-Link][im-blog]](https://strandsagents.com/blog/bidi-agents-now-ga/) [![Docs-Link][im-docs]](https://strandsagents.com/docs/user-guide/sdk/bidi/) 🧩
  - _Bidirectional streaming, barge-in, and concurrent tools in Strands. Generally available as of 2026-10-05 for Nova Sonic, OpenAI, and Gemini voice models._
- **[2025-09]** **Letta Voice** - Letta Stateful Voice Agents with Sleep-Time Memory Compute. [![Code-GitHub][im-code]](https://github.com/letta-ai/letta-voice) 🧩
  - _Voice agents with sleep-time background memory/compute loops._
- **[2025-09]** **FireRedChat** - FireRedChat: A Pluggable, Full-Duplex Voice Interaction System with Cascaded and Semi-Cascaded Implementations. [![arXiv-2509.06502](https://img.shields.io/badge/arXiv--2509.06502-b31b1b.svg)](https://arxiv.org/abs/2509.06502) [![Website-Link][im-web]](https://fireredteam.github.io/demos/firered_chat/) [![Code-GitHub][im-code]](https://github.com/FireRedTeam/FireRedChat) 🧩
  - _Cascaded/semi-cascaded duplex with turn controller, tools, and LiveKit hosting._
- **[2025-06]** **CleanS2S** - CleanS2S: Single-file Framework for Proactive Speech-to-Speech Interaction. [![arXiv-2506.01268](https://img.shields.io/badge/arXiv--2506.01268-b31b1b.svg)](https://arxiv.org/abs/2506.01268) [![Code-GitHub][im-code]](https://github.com/opendilab/CleanS2S) 🧩
  - _Open active/real-time speech-to-speech pipeline with duplex control modules._
- **[2025-06]** **Cartesia Line** - Cartesia Line Voice Agent SDK. [![Code-GitHub][im-code]](https://github.com/cartesia-ai/line) [![Docs-Link][im-docs]](https://docs.cartesia.ai/line/sdk/overview) 🧩
  - _SDK where background tools survive interruptions during speech._
- **[2025-06]** **AURA** - AURA: Agent for Understanding, Reasoning, and Automated Tool Use in Voice-Driven Tasks. [![arXiv-2506.23049](https://img.shields.io/badge/arXiv--2506.23049-b31b1b.svg)](https://arxiv.org/abs/2506.23049) [![Code-GitHub][im-code]](https://github.com/Sentientia/Aura) 🧩
  - _A ReAct agent reasons over speech transcripts and invokes tools. A separate synthesizer voices its replies._
- **[2025-05]** **Unmute** - Kyutai Unmute: Low-Latency Modular Speech Interaction Stack. [![Website-Link][im-web]](https://kyutai.org/unmute/) [![Code-GitHub][im-code]](https://github.com/kyutai-labs/unmute) [![Blog-Link][im-blog]](https://kyutai.org/blog/2025-07-03-tts-unmute-open-source/) 🧩
  - _Streaming ASR detects when the user yields the turn. TTS starts before the text LLM finishes. Announced May 22, 2025; code released July 3._
- **[2025-05]** **Google ADK Live** - Google ADK Live / Streaming Agent Runtime. [![Docs-Link][im-docs]](https://adk.dev/streaming/) 🧩
  - _Bidirectional streaming agent runtime in Google Agent Development Kit._
- **[2025-05]** **GenAI Processors** - Google GenAI Processors for Live Async Function Calling. [![Code-GitHub][im-code]](https://github.com/google-gemini/genai-processors) [![Docs-Link][im-docs]](https://google-gemini.github.io/genai-processors/) 🧩
  - _Open library for composing Live API streams with async function calling._
- **[2025-05]** **Azure Voice Live** - Microsoft Azure Voice Live API. [![Blog-Link][im-blog]](https://devblogs.microsoft.com/foundry/whats-new-in-microsoft-foundry-ignite-2026/) [![Docs-Link][im-docs]](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/voice-live-how-to) 🔒
  - _Foundry voice agents reached GA in November. The separate `microsoft-realtime-flash-1` preview accepts speech and text and renders output via Azure TTS; it is not MAI Realtime 1._
- **[2025-04]** **OpenAI Chat-Supervisor** - OpenAI Realtime Agents: Chat-Supervisor Pattern. [![Code-GitHub][im-code]](https://github.com/openai/openai-realtime-agents) 🧩
  - _Realtime model handles talk; text supervisor runs tools/workflows._
- **[2025-03]** **WebNav** - WebNav: An Intelligent Agent for Voice-Controlled Web Navigation. [![arXiv-2503.13843](https://img.shields.io/badge/arXiv--2503.13843-b31b1b.svg)](https://arxiv.org/abs/2503.13843) 📄
  - _Whisper transcribes commands. A controller plans from screenshots and numbered page elements, and a second LLM formats browser actions._
- **[2025-03]** **OpenAvatarChat** - OpenAvatarChat: Real-Time Digital Human Interaction System. [![Code-GitHub][im-code]](https://github.com/HumanAIGC-Engineering/OpenAvatarChat) 🧩
  - _Open realtime digital-human conversational interaction system._
- **[2025-03]** **OpenAI Agents SDK Voice** - OpenAI Agents SDK Voice Workflows. [![Docs-Link][im-docs]](https://openai.github.io/openai-agents-python/voice/quickstart/) 🧩
  - _VoicePipeline transcribes speech, runs an agent workflow with tools and handoffs, then streams synthesized audio._
- **[2025-02]** **FastRTC** - FastRTC: Interactive Audio/Video Transport for Agents. [![Code-GitHub][im-code]](https://github.com/gradio-app/fastrtc) 🧩
  - _Interactive audio/video transport and callback layer for voice agents._
- **[2024-10]** **HF speech-to-speech** - Hugging Face speech-to-speech Realtime Pipeline. [![Code-GitHub][im-code]](https://github.com/huggingface/speech-to-speech) 🧩
  - _Community modular realtime speech-to-speech pipeline templates._
- **[2024-10]** **Async-Tool FSM** - Asynchronous Tool Usage for Real-Time Agents. [![arXiv-2410.21620](https://img.shields.io/badge/arXiv--2410.21620-b31b1b.svg)](https://arxiv.org/abs/2410.21620) 📄
  - _Event-driven FSM runtime for non-blocking tools in realtime agents, effectively a System-2 running beside the talker._
- **[2024-08]** **TEN** - TEN Framework / TEN Agent: Realtime Multimodal Agents. [![Code-GitHub][im-code]](https://github.com/TEN-framework/ten-framework) 🧩
  - _Composable realtime multimodal agent framework and reference agents._
- **[2024-05]** **Pipecat** - Pipecat: Composable Realtime Voice & Multimodal Agent Framework. [![Code-GitHub][im-code]](https://github.com/pipecat-ai/pipecat) [![Docs-Link][im-docs]](https://docs.pipecat.ai/overview/introduction) 🧩
  - _Composable pipeline framework for realtime voice and multimodal agents._
- **[2024-01]** **LiveKit Agents** - LiveKit Agents: Realtime Voice Agent Framework. [![Code-GitHub][im-code]](https://github.com/livekit/agents) [![Docs-Link][im-docs]](https://docs.livekit.io/agents/) 🧩
  - _Voice agent framework and guides for turn detection, interruptions, tool execution and realtime model integration. The chosen model and session configuration determine duplex behaviour._
- **[2023-11]** **Open-LLM-VTuber** - Open-LLM-VTuber. [![Code-GitHub][im-code]](https://github.com/Open-LLM-VTuber/Open-LLM-VTuber) 🧩
  - _Useful for studying the product shell; not a new speech foundation model._
- **[2023-04]** **AudioGPT** - AudioGPT: Understanding and Generating Speech, Music, Sound, and Talking Head. [![arXiv-2304.12995](https://img.shields.io/badge/arXiv--2304.12995-b31b1b.svg)](https://arxiv.org/abs/2304.12995) [![Code-GitHub][im-code]](https://github.com/AIGC-Audio/AudioGPT) 🧩
  - _A text LLM selects and chains separate tools for speech recognition, speech synthesis, music and sound processing._

<a id="agentic-frameworks"></a>
### 5.3 Voice Agent Frameworks & SDKs

- **[2026-11]** **EMIP** - EMIP: Embodied Multi-Party Interaction Platform. [![arXiv-2611.29333](https://img.shields.io/badge/arXiv--2611.29333-b31b1b.svg)](https://arxiv.org/abs/2611.29333) [![Code-GitHub][im-code]](https://github.com/AI-Humans-Lab/EMIP-Embodied-Multi-Party-Interaction-Platform) 🧩
  - _Shared virtual environment for humans and agents to talk and act concurrently. MCP interfaces expose observations, actions and audio I/O; this is a platform, not a robot checkpoint._
- **[2025-12]** **XTalk** - X-Talk: On the Underestimated Potential of Modular Speech-to-Speech Dialogue System. [![arXiv-2512.18706](https://img.shields.io/badge/arXiv--2512.18706-b31b1b.svg)](https://arxiv.org/abs/2512.18706) [![Code-GitHub][im-code]](https://github.com/xcc-zach/xtalk) 🧩
  - _System-level full-duplex voice interaction with engineered sync layers._
- **[2025-09]** **Strands BidiAgent** - AWS Strands BidiAgent for Bidirectional Voice Agents. [![Blog-Link][im-blog]](https://strandsagents.com/blog/bidi-agents-now-ga/) [![Docs-Link][im-docs]](https://strandsagents.com/docs/user-guide/sdk/bidi/) 🧩
  - _Bidirectional streaming, barge-in, and concurrent tools in Strands. Generally available as of 2026-10-05 for Nova Sonic, OpenAI, and Gemini voice models._
- **[2025-09]** **FireRedChat** - FireRedChat: A Pluggable, Full-Duplex Voice Interaction System with Cascaded and Semi-Cascaded Implementations. [![arXiv-2509.06502](https://img.shields.io/badge/arXiv--2509.06502-b31b1b.svg)](https://arxiv.org/abs/2509.06502) [![Website-Link][im-web]](https://fireredteam.github.io/demos/firered_chat/) [![Code-GitHub][im-code]](https://github.com/FireRedTeam/FireRedChat) 🧩
  - _Cascaded/semi-cascaded duplex with turn controller, tools, and LiveKit hosting._
- **[2025-06]** **CleanS2S** - CleanS2S: Single-file Framework for Proactive Speech-to-Speech Interaction. [![arXiv-2506.01268](https://img.shields.io/badge/arXiv--2506.01268-b31b1b.svg)](https://arxiv.org/abs/2506.01268) [![Code-GitHub][im-code]](https://github.com/opendilab/CleanS2S) 🧩
  - _Open active/real-time speech-to-speech pipeline with duplex control modules._
- **[2025-05]** **Unmute** - Kyutai Unmute: Low-Latency Modular Speech Interaction Stack. [![Website-Link][im-web]](https://kyutai.org/unmute/) [![Code-GitHub][im-code]](https://github.com/kyutai-labs/unmute) [![Blog-Link][im-blog]](https://kyutai.org/blog/2025-07-03-tts-unmute-open-source/) 🧩
  - _Streaming ASR detects when the user yields the turn. TTS starts before the text LLM finishes. Announced May 22, 2025; code released July 3._
- **[2025-05]** **Google ADK Live** - Google ADK Live / Streaming Agent Runtime. [![Docs-Link][im-docs]](https://adk.dev/streaming/) 🧩
  - _Bidirectional streaming agent runtime in Google Agent Development Kit._
- **[2025-03]** **OpenAvatarChat** - OpenAvatarChat: Real-Time Digital Human Interaction System. [![Code-GitHub][im-code]](https://github.com/HumanAIGC-Engineering/OpenAvatarChat) 🧩
  - _Open realtime digital-human conversational interaction system._
- **[2025-03]** **OpenAI Agents SDK Voice** - OpenAI Agents SDK Voice Workflows. [![Docs-Link][im-docs]](https://openai.github.io/openai-agents-python/voice/quickstart/) 🧩
  - _VoicePipeline transcribes speech, runs an agent workflow with tools and handoffs, then streams synthesized audio._
- **[2025-02]** **FastRTC** - FastRTC: Interactive Audio/Video Transport for Agents. [![Code-GitHub][im-code]](https://github.com/gradio-app/fastrtc) 🧩
  - _Interactive audio/video transport and callback layer for voice agents._
- **[2024-10]** **HF speech-to-speech** - Hugging Face speech-to-speech Realtime Pipeline. [![Code-GitHub][im-code]](https://github.com/huggingface/speech-to-speech) 🧩
  - _Community modular realtime speech-to-speech pipeline templates._
- **[2024-08]** **TEN** - TEN Framework / TEN Agent: Realtime Multimodal Agents. [![Code-GitHub][im-code]](https://github.com/TEN-framework/ten-framework) 🧩
  - _Composable realtime multimodal agent framework and reference agents._
- **[2024-05]** **Pipecat** - Pipecat: Composable Realtime Voice & Multimodal Agent Framework. [![Code-GitHub][im-code]](https://github.com/pipecat-ai/pipecat) [![Docs-Link][im-docs]](https://docs.pipecat.ai/overview/introduction) 🧩
  - _Composable pipeline framework for realtime voice and multimodal agents._
- **[2024-01]** **LiveKit Agents** - LiveKit Agents: Realtime Voice Agent Framework. [![Code-GitHub][im-code]](https://github.com/livekit/agents) [![Docs-Link][im-docs]](https://docs.livekit.io/agents/) 🧩
  - _Voice agent framework and guides for turn detection, interruptions, tool execution and realtime model integration. The chosen model and session configuration determine duplex behaviour._
- **[2023-11]** **Open-LLM-VTuber** - Open-LLM-VTuber. [![Code-GitHub][im-code]](https://github.com/Open-LLM-VTuber/Open-LLM-VTuber) 🧩
  - _Useful for studying the product shell; not a new speech foundation model._

<a id="agentic-memory"></a>
### 5.4 Memory for Interactive Agents

- **[2026-12]** **MiniSkydive** - MiniSkydive: Exploring Open-Source Full-Duplex Agents for Real-Time Computer Use and Interaction. [![arXiv-2612.35593](https://img.shields.io/badge/arXiv--2612.35593-b31b1b.svg)](https://arxiv.org/abs/2612.35593) [![Code-GitHub][im-code]](https://github.com/MiG-NJU/MiniSkydive) 🧩
  - _Separates continuous speech and screen perception from interruptible GUI execution. Fast actions and slower planning share one model context with on-demand recall of raw history._
- **[2026-12]** **ALICE / Project Alicization** - Project Alicization Technical Report: Building ALICE, a Modular Full-Duplex AI Companion with Long-Term Memory and Expressive Speech. [![arXiv-2612.28911](https://img.shields.io/badge/arXiv--2612.28911-b31b1b.svg)](https://arxiv.org/abs/2612.28911) [![Code-GitHub][im-code]](https://github.com/kkcc-1/Alicization) [![HF-Model][im-hf]](https://huggingface.co/kkcc-x/Alice-Live) 🧩
  - _Drafts speech speculatively but waits for the user to yield before external writes. Longer tasks use ACP. The linked weights cover TTS adapters and a style tagger, not the entire agent._
- **[2026-10]** **Two-Resolution Context** - Diagnosing and Mitigating Long-Session Degradation in Full-Duplex Speech Models. [![arXiv-2610.34991](https://img.shields.io/badge/arXiv--2610.34991-b31b1b.svg)](https://arxiv.org/abs/2610.34991) [![Website-Link][im-web]](https://kimjunho333.github.io/dmlsd-fdsm/) [![Code-GitHub][im-code]](https://github.com/KIMJUNHO333/dmlsd-fdsm-code) 🧩
  - _Retains recent speech in full and compresses older context. A closed-loop simulator tracks responsiveness, spoken content and voice consistency across long sessions._
- **[2026-10]** **PERSIST** - PERSIST: Who-What-When Memory Across Sessions for Full-Duplex Spoken Dialogue. [![arXiv-2610.07725](https://img.shields.io/badge/arXiv--2610.07725-b31b1b.svg)](https://arxiv.org/abs/2610.07725) 📄
  - _Persistent Who-What-When memory with 3W joint scoring and SpokenTrace diagnostic benchmark; reuses dialogue-backbone features for low-latency retrieval._
- **[2026-10]** **OneStreamer** - OneStreamer: Unifying Perception, Memory, and Proactive Response in Streaming Video Interaction. [![arXiv-2610.01762](https://img.shields.io/badge/arXiv--2610.01762-b31b1b.svg)](https://arxiv.org/abs/2610.01762) [![Code-GitHub][im-code]](https://github.com/MCG-NJU/OneStreamer) [![HF-Model][im-hf]](https://huggingface.co/MCG-NJU/OneStreamer-4B) 🔓
  - _4B streaming video LLM with proactive hierarchical caption memory and state-transition learning; OneStreamer-1M training set spans over one million records._
- **[2026-10]** **DuplexLedger** - DuplexLedger: Benchmarking Transactional Memory in Full-Duplex Speech Agents. [![arXiv-2610.27581](https://img.shields.io/badge/arXiv--2610.27581-b31b1b.svg)](https://arxiv.org/abs/2610.27581) [![Code-GitHub][im-code]](https://github.com/lyx-researcher/DuplexLedger) [![Data-Link][im-data]](https://huggingface.co/datasets/dontdef/DuplexLedger) 🧩
  - _In 1,094 synthetic English and Chinese sessions, checks which facts should be written, updated, ignored or retained through interruptions, backchannels and side talk._
- **[2026-08]** **VoiceMem** - VoiceMem: Streaming Dual-Brain Memory for Real-Time Interaction. [![arXiv-2608.26005](https://img.shields.io/badge/arXiv--2608.26005-b31b1b.svg)](https://arxiv.org/abs/2608.26005) 📄
  - _Streaming factual/emotion memory banks within duplex speech latency._
- **[2026-03]** **VoiceAgentRAG** - VoiceAgentRAG: Solving the RAG Latency Bottleneck in Real-Time Voice Agents Using Dual-Agent Architectures. [![arXiv-2603.02206](https://img.shields.io/badge/arXiv--2603.02206-b31b1b.svg)](https://arxiv.org/abs/2603.02206) [![Code-GitHub][im-code]](https://github.com/SalesforceAIResearch/VoiceAgentRAG) 🧩
  - _The Slow Thinker predicts follow-up topics and prefetches documents into a semantic cache. The Fast Talker checks that cache on the next request; a miss triggers retrieval._
- **[2025-09]** **EgoMem** - EgoMem: Lifelong Memory Agent for Full-duplex Omnimodal Models. [![arXiv-2509.11914](https://img.shields.io/badge/arXiv--2509.11914-b31b1b.svg)](https://arxiv.org/abs/2509.11914) [![Data-Link][im-data]](https://huggingface.co/datasets/yqyao/EgoMem-eval) 🧩
  - _Face and voice retrieval, duplex dialogue and memory updates run asynchronously. The release contains evaluation data with clean and noisy speech, not model weights._

<a id="agentic-computer-use"></a>
### 5.5 Voice-Driven Computer Use

- **[2026-12]** **Skydive-Neo** - Skydive-Neo: An Open-Source Native Full-Duplex Voice Computer-Use Agent. [![arXiv-2612.36607](https://img.shields.io/badge/arXiv--2612.36607-b31b1b.svg)](https://arxiv.org/abs/2612.36607) 📄
  - _A causal audio adapter connects speech and GUI observations to a frozen VLM for action decoding. The paper reports synthesized-voice OSWorld trials; public code and weights could not be verified._
- **[2026-12]** **Skydive** - OpenAI Skydive for Real-Time Desktop Control. [![Blog-Link][im-blog]](https://openai.com/index/meet-skydive/) [![Docs-Link][im-docs]](https://help.openai.com/en/articles/20001745-using-skydive-on-mac-and-windows) 🔒
  - _Can act before the user finishes speaking and follow corrections during execution. The documented feedback is on-screen text and annotations. This demonstrates concurrent listening and acting, not simultaneous listening and speaking._
- **[2026-12]** **MiniSkydive** - MiniSkydive: Exploring Open-Source Full-Duplex Agents for Real-Time Computer Use and Interaction. [![arXiv-2612.35593](https://img.shields.io/badge/arXiv--2612.35593-b31b1b.svg)](https://arxiv.org/abs/2612.35593) [![Code-GitHub][im-code]](https://github.com/MiG-NJU/MiniSkydive) 🧩
  - _Separates continuous speech and screen perception from interruptible GUI execution. Fast actions and slower planning share one model context with on-demand recall of raw history._
- **[2026-12]** **AmphionLive-VoiceControl-9B** - AmphionLive Streaming Voice Control for Desktop Actions. [![Code-GitHub][im-code]](https://github.com/AmphionTeam/AmphionLive) [![HF-Model][im-hf]](https://huggingface.co/AmphionLive/AmphionLive-VoiceControl-9B) 🔓
  - _The Dec 16 checkpoint listens every 80 ms but generates tool calls and display text at decoder speed. Its yield head stays active during generation; unlike AmphionLive-1.0 it has no Talker._
- **[2025-06]** **UITron-Speech** - UITron-Speech: Towards Automated GUI Agents Based on Speech Instructions. [![arXiv-2506.11127](https://img.shields.io/badge/arXiv--2506.11127-b31b1b.svg)](https://arxiv.org/abs/2506.11127) [![Code-GitHub][im-code]](https://github.com/UITron-hub/UITron-Speech) [![HF-Model][im-hf]](https://huggingface.co/hj611/qwen25_omni_stage2_d1) 🔓
  - _Predicts GUI actions from a spoken instruction and a screenshot. The benchmarks use synthesized instructions, not continuous mid-action corrections._
- **[2025-03]** **WebNav** - WebNav: An Intelligent Agent for Voice-Controlled Web Navigation. [![arXiv-2503.13843](https://img.shields.io/badge/arXiv--2503.13843-b31b1b.svg)](https://arxiv.org/abs/2503.13843) 📄
  - _Whisper transcribes commands. A controller plans from screenshots and numbered page elements, and a second LLM formats browser actions._

<a id="streaming-omni"></a>
## 👁️ 6. Streaming Omni & Proactive Vision

Continuous perception, deciding when to respond and generating speech are distinct capabilities. Query-driven video QA is listed separately from models that decide when to intervene.

<a id="streaming-omni-assistants"></a>
### 6.1 Streaming / Duplex Omni Assistants

- **[2026-12]** **Sage-Interaction** - Sage-Interaction, an Omni Interaction Model with Agentic Task Delegation. [![arXiv-2612.02084](https://img.shields.io/badge/arXiv--2612.02084-b31b1b.svg)](https://arxiv.org/abs/2612.02084) [![Website-Link][im-web]](https://internlm.github.io/Sage-Interaction/) [![Code-GitHub][im-code]](https://github.com/InternLM/Sage-Interaction) [![HF-Model][im-hf]](https://huggingface.co/internlm/Sage-Interaction) 🔓
  - _Every audiovisual second the 9B front-end chooses listen, speak or delegate. The backend sees only the task request; its ID-tagged result returns as a tool message for the front-end to voice later._
- **[2026-12]** **Movens-Live** - Movens-Live: Humanoid Full-Duplex Interaction with Concurrent Speech and Whole-Body Motion. [![arXiv-2612.33213](https://img.shields.io/badge/arXiv--2612.33213-b31b1b.svg)](https://arxiv.org/abs/2612.33213) [![Code-GitHub][im-code]](https://github.com/yediong/Movens-Live) [![HF-Model][im-hf]](https://huggingface.co/Tinghong-Ye66/Movens-Live) 🔓
  - _Speech and motion share audiovisual perception but keep separate memories. Writing behaviour states back reduces premature takeovers. Cross-event transition learning smooths motion when a new spoken instruction interrupts it. Requires Qwen2.5-Omni-3B._
- [⭐️] **[2026-12]** **MiniCPM-o 5.5** - MiniCPM-o 5.5 Full-Duplex Omni Agent with OmniAgent-Flow. [![Website-Link][im-web]](https://github.com/OpenBMB/MiniCPM-o) [![Docs-Link][im-docs]](https://platform.modelbest.cn/console/docs/api/o5_5) 🔒
  - _OmniAgent-Flow interleaves speech, reasoning and tool calls across time slices. Set `fc_duplex: true` for tools and external events. The Dec 23 release is an API; CPM-o Desktop is a separate open runtime._
- **[2026-12]** **MOSS-Live 1.1** - MOSS-Live 1.1 with Proactive Vision and Asynchronous Tasks. [![Website-Link][im-web]](https://www.moss.cn/en/models/moss-live) [![Blog-Link][im-blog]](https://www.moss.cn/blog/moss-live-1-1-upgrade-outperforms-gpt-doubao-interaction) [![Docs-Link][im-docs]](https://platform.moss.cn/docs/models/moss-live-1.1) 🔒
  - _Dec 14 update: selects when to join a group conversation, watches for visual cues and delegates longer tasks. Video requires WebSocket; WebRTC is audio-only. The 1.0 ID now routes to 1.1._
- [⭐️] **[2026-12]** **Inkling Interaction** - Thinking Machines Lab Inkling Interaction. [![Blog-Link][im-blog]](https://thinkingmachines.ai/news/inkling-interaction/) 🔒
  - _Each 200 ms micro-turn can fork parallel decoding branches that call tools or manage multiple backend sessions. Results merge into the live stream. US playground and limited partner API preview._
- **[2026-12]** **Higgs Realtime 1.5** - Boson Higgs Realtime 1.5 with Asynchronous Tools and Visual Input. [![Blog-Link][im-blog]](https://www.boson.ai/blog/higgs-realtime-1-5) [![Docs-Link][im-docs]](https://docs.boson.ai/models/higgs-realtime/overview) 🔒
  - _Dec 3 API update: adaptive reasoning behind a spoken reply, streamed camera frames and cancellable background calls. Canceling a pending request cannot undo a completed tool action._
- [⭐️] **[2026-12]** **Gemini Live Duplex 1** - Gemini Live Duplex 1 for Full-Duplex Audio and Video. [![Website-Link][im-web]](https://ai.google.dev/gemini-api/docs/changelog) [![Blog-Link][im-blog]](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-live-duplex-1/) [![Docs-Link][im-docs]](https://ai.google.dev/gemini-api/docs/live-api/duplex) 🔒
  - _Live Interactions API only (`v1beta`). Processes 200 ms audio frames and 1 FPS video while speaking; a bundled background model reasons and calls tools. Not the turn-based `gemini-live-1`._
- **[2026-12]** **Gemini Live 1** - Gemini Live 1 for Turn-Based Realtime Audio and Video. [![Website-Link][im-web]](https://ai.google.dev/gemini-api/docs/models/gemini-live-1) [![Blog-Link][im-blog]](https://ai.google.dev/gemini-api/docs/changelog) [![Docs-Link][im-docs]](https://ai.google.dev/gemini-api/docs/live-api) 🔒
  - _GA Dec 16 on Live Interactions and BidiGenerateContent. VAD with barge-in, proactive video and background reasoning with spoken progress updates; conversation still uses discrete turns._
- [⭐️] **[2026-12]** **GPT-Live-1.2** - OpenAI GPT-Live-1.2 with Live Video Input and Audio-Aware Delegation. [![Website-Link][im-web]](https://developers.openai.com/api/docs/guides/live-delegation) [![Blog-Link][im-blog]](https://developers.openai.com/api/docs/changelog) [![Docs-Link][im-docs]](https://developers.openai.com/api/docs/models/gpt-live-1.2) 🔒
  - _Adds WebRTC video and startup-only `speech_eagerness`. With `include_input_audio` enabled at session creation, Responses delegation sends the transcript plus up to the final 15 seconds of available caller audio from the latest turn. Off by default._
- **[2026-12]** **D2-Omni** - Can Your Large Language Model Play Rock Paper Scissors with You? [![arXiv-2612.31981](https://img.shields.io/badge/arXiv--2612.31981-b31b1b.svg)](https://arxiv.org/abs/2612.31981) [![Website-Link][im-web]](https://penguinfish1688.github.io/D2-Omni/) [![HF-Model][im-hf]](https://huggingface.co/penguinfish1688/D2-Omni-mix-v2-step3000) 🔓
  - _Adds 1 FPS vision to D2 while keeping 80 ms speech updates. The linked experimental checkpoint is not identified as the exact evaluation build._
- **[2026-12]** **Bandera** - Bandera: A Cascaded Multimodal Full-Duplex System with Audio-Visual Turn-Taking. [![arXiv-2612.37717](https://img.shields.io/badge/arXiv--2612.37717-b31b1b.svg)](https://arxiv.org/abs/2612.37717) 📄
  - _A VLM specifies which events to watch. A separate audiovisual turn model continuously chooses speak, wait or interrupt, with external ASR and TTS._
- **[2026-11]** **ZPFly-Omni** - ZPFly-Omni Streaming Multimodal Dialogue with Spoken Tool Calling. [![HF-Model][im-hf]](https://huggingface.co/AustinZhang/ZPFly-Omni) 🔓
  - _Realtime-Venus-Omni adaptation for English and Chinese. One-second audio chunks, visual context and tool calls share the same front-end._
- **[2026-11]** **Higgs Realtime Duplex** - Higgs Realtime Duplex: Face to Face, Working in the Background. [![Website-Link][im-web]](https://www.boson.ai/higgs-realtime-duplex) [![Blog-Link][im-blog]](https://www.boson.ai/blog/higgs-realtime-duplex) 📄
  - _Technology preview, not the 1.5 API. The front-end aligns voice and visual events in 160 ms chunks, calls tools directly and selectively delegates harder requests._
- **[2026-11]** **Duo v1** - Duo: A Reciprocal World Model for Full-Duplex Interaction. [![arXiv-2611.15131](https://img.shields.io/badge/arXiv--2611.15131-b31b1b.svg)](https://arxiv.org/abs/2611.15131) [![Website-Link][im-web]](https://duo-v1.github.io/) [![Code-GitHub][im-code]](https://github.com/inclusionAI/Duo) [![HF-Model][im-hf]](https://huggingface.co/inclusionAI/Duo-1.0-causal-base) 🔓
  - _An Intent model decides how to participate while Realization generates causal audio and video chunks. Both sides can act at once. This is distinct from MiniCPM-Duo._
- **[2026-11]** **AURA 2.0 (Video)** - Beyond Answering: Learning to Speak First and Act in Streaming Video. [![arXiv-2611.17048](https://img.shields.io/badge/arXiv--2611.17048-b31b1b.svg)](https://arxiv.org/abs/2611.17048) [![Website-Link][im-web]](https://aurateam2026.github.io/Aura-2.0/) [![Code-GitHub][im-code]](https://github.com/aurateam2026/Aura2.0) [![HF-Model][im-hf]](https://huggingface.co/aurateam/AURA_2) 🔓
  - _Can initiate a conversation from live visual cues and replace an ongoing response when the scene changes. Speech is supplied by external ASR and TTS._
- **[2026-10]** **JAVIS** - JAVIS: Joint Audio-Visual Interaction and Streaming for Real-Time Conversational Agents. [![arXiv-2610.22499](https://img.shields.io/badge/arXiv--2610.22499-b31b1b.svg)](https://arxiv.org/abs/2610.22499) [![Website-Link][im-web]](https://mm.kaist.ac.kr/projects/JAVIS) 📄
  - _End-to-end streaming framework where a Joint Refined Head feeds dedicated speech and face branches from a shared LLM representation; includes JAVIS-Syn corpus._
- **[2026-10]** **EgoVoice** - EgoVoice: Proactive Spoken Assistance from Egocentric Multimodal Streams. [![arXiv-2610.12248](https://img.shields.io/badge/arXiv--2610.12248-b31b1b.svg)](https://arxiv.org/abs/2610.12248) [![Website-Link][im-web]](https://egocentricvoice.github.io/) 📄
  - _Framework for training and evaluating proactive egocentric spoken assistants that decide when and what to say from first-person video and audio._
- [⭐️] **[2026-09]** **Realtime-Venus** - Realtime-Venus: A full-duplex interaction system with asynchronous delegation. [![arXiv-2609.13814](https://img.shields.io/badge/arXiv--2609.13814-b31b1b.svg)](https://arxiv.org/abs/2609.13814) [![Website-Link][im-web]](https://realtime-venus.github.io/) [![Code-GitHub][im-code]](https://github.com/inclusionAI/Realtime-Venus) [![HF-Model][im-hf]](https://huggingface.co/inclusionAI/Realtime-Venus) 🔓
  - _Separate 9B Audio and Omni front-ends use one-second chunks on a shared timeline for input, speech and delegation events. A second loop executes tasks asynchronously._
- **[2026-09]** **Qwen3.8-Omni-Flash-Realtime** - Qwen3.8-Omni: Towards Native Omni-Modal Agents. [![arXiv-2609.25611](https://img.shields.io/badge/arXiv--2609.25611-b31b1b.svg)](https://arxiv.org/abs/2609.25611) [![Code-GitHub][im-code]](https://github.com/QwenLM/Qwen-Live-Harness) [![Docs-Link][im-docs]](https://www.alibabacloud.com/help/en/model-studio/qwen3-8-omni-flash-realtime) 🔒
  - _Streams audio and image frames, supports interruption and function or MCP tools, and returns audio and text. The standard `qwen3.8-omni-flash` endpoint outputs text only._
- [⭐️] **[2026-09]** **Gander** - Multimodal Duplex Interaction Agent. [![arXiv-2609.08977](https://img.shields.io/badge/arXiv--2609.08977-b31b1b.svg)](https://arxiv.org/abs/2609.08977) [![Website-Link][im-web]](https://omni-interaction-gander.github.io/Omni-Interaction-Agent/) [![Code-GitHub][im-code]](https://github.com/Omni-Interaction-Gander/Omni-Interaction-Agent) [![HF-Model][im-hf]](https://huggingface.co/Gander-Omni/Gander) 🔓
  - _The MiniCPM-o 4.5 front-end interleaves audiovisual input, control tokens and replies in one-second units while the Brain handles longer tasks._
- [⭐️] **[2026-08]** **SeedRealtime / Doubao-Seed-Realtime-1.0** - SeedRealtime: An Audio-Visual Full-Duplex LLM. [![Website-Link][im-web]](https://docs.volcengine.com/docs/doubao-voice/product-dynamics-1?lang=zh) [![Blog-Link][im-blog]](https://seed.bytedance.com/en/seedrealtime) [![Docs-Link][im-docs]](https://docs.volcengine.com/docs/doubao-voice/seedrealtime?lang=zh) 🔒
  - _Announced Aug 5; listed by Volcengine in November. `session.model=1.3.0.0` adds camera or screen frames (up to 2 FPS) to duplex speech for visual triggers and tool use._
- **[2026-06]** **Wan-Streamer** - Wan-Streamer v0.1: End-to-end Real-time Interactive Foundation Models. [![arXiv-2606.25041](https://img.shields.io/badge/arXiv--2606.25041-b31b1b.svg)](https://arxiv.org/abs/2606.25041) 📄
  - _End-to-end realtime interactive omni streaming prototype._
- **[2026-06]** **JoyAI-VL-Interaction** - JoyAI-VL-Interaction: Real-Time Vision-Language Interaction Intelligence. [![arXiv-2606.14777](https://img.shields.io/badge/arXiv--2606.14777-b31b1b.svg)](https://arxiv.org/abs/2606.14777) [![Code-GitHub][im-code]](https://github.com/jd-opensource/JoyAI-VL-Interaction) [![HF-Model][im-hf]](https://huggingface.co/jdopensource/JoyAI-VL-Interaction) [![Data-Link][im-data]](https://huggingface.co/datasets/jdopensource/JoyAI-VL-Interaction) 🔓
  - _The vision-language model decides each second whether to stay silent, respond or delegate. Voice interaction uses ASR and TTS around the model._
- **[2026-06]** **DuplexOmni** - DuplexOmni: Real-Time Listening, Seeing, Thinking, and Speaking for Full-Duplex Interaction. [![arXiv-2606.09186](https://img.shields.io/badge/arXiv--2606.09186-b31b1b.svg)](https://arxiv.org/abs/2606.09186) [![Code-GitHub][im-code]](https://github.com/MuyeHuang/DuplexOmni) [![HF-Model][im-hf]](https://huggingface.co/MuyeHuang/DuplexOmni) 🔓
  - _A streaming audiovisual interaction layer generates speech while a pluggable thinking layer handles complex reasoning and tools asynchronously._
- **[2026-04]** **Qwen3.5-Omni** - Qwen3.5-Omni Technical Report. [![arXiv-2604.15804](https://img.shields.io/badge/arXiv--2604.15804-b31b1b.svg)](https://arxiv.org/abs/2604.15804) [![Docs-Link][im-docs]](https://www.alibabacloud.com/help/en/model-studio/qwen3-5-omni-plus-realtime) 🔒
  - _Alibaba documents function calling, web search and semantic interruption for the hosted Plus Realtime API. These features do not establish a full-duplex model architecture._
- [⭐️] **[2026-04]** **MiniCPM-o 4.5** - MiniCPM-o 4.5: Towards Real-Time Full-Duplex Omni-Modal Interaction. [![arXiv-2604.27393](https://img.shields.io/badge/arXiv--2604.27393-b31b1b.svg)](https://arxiv.org/abs/2604.27393) [![Code-GitHub][im-code]](https://github.com/OpenBMB/MiniCPM-o) [![HF-Model][im-hf]](https://huggingface.co/openbmb/MiniCPM-o-4_5) 🔓
  - _9B omni model with time-multiplexed audio/video/output streams on device._
- **[2026-01]** **ROMA** - ROMA: Real-time Omni-Multimodal Assistant with Interactive Streaming Understanding. [![arXiv-2601.10323](https://img.shields.io/badge/arXiv--2601.10323-b31b1b.svg)](https://arxiv.org/abs/2601.10323) [![Website-Link][im-web]](https://eureka-maggie.github.io/ROMA_show/) [![Code-GitHub][im-code]](https://github.com/Eureka-Maggie/ROMA) [![HF-Model][im-hf]](https://huggingface.co/EurekaTian/ROMA) [![Data-Link][im-data]](https://huggingface.co/datasets/EurekaTian/ROMA_proactive) 🔓
  - _A Speak Head decides whether to respond to each second of audiovisual input. The checkpoint includes the Thinker, Talker and waveform synthesis modules._
- **[2025-10]** **Ming-flash-omni** - Ming-Flash-Omni: Large MoE Omni Generation Models. [![Code-GitHub][im-code]](https://github.com/inclusionAI/Ming) [![HF-Model][im-hf]](https://huggingface.co/inclusionAI/Ming-flash-omni-2.0) 🔓
  - _The October 2025 preview preceded the linked February 2026 release. Version 2.0 uses a shared generation channel for speech, sounds and music._
- **[2025-10]** **LongCat-Flash-Omni** - LongCat-Flash-Omni Technical Report. [![arXiv-2511.00279](https://img.shields.io/badge/arXiv--2511.00279-b31b1b.svg)](https://arxiv.org/abs/2511.00279) [![Code-GitHub][im-code]](https://github.com/meituan-longcat/LongCat-Flash-Omni) [![HF-Model][im-hf]](https://huggingface.co/meituan-longcat/LongCat-Flash-Omni) 🔓
  - _Interleaves audio and video features in chunks and streams the generated speech._
- **[2025-09]** **X-Streamer** - X-Streamer: Unified Human World Modeling with Audiovisual Interaction. [![arXiv-2509.21574](https://img.shields.io/badge/arXiv--2509.21574-b31b1b.svg)](https://arxiv.org/abs/2509.21574) [![Website-Link][im-web]](https://byteaigc.github.io/X-Streamer/) 📄
  - _Given a portrait, an Actor decodes the Thinker's hidden states into synchronized text, speech and video chunks for a live avatar._
- [⭐️] **[2025-09]** **Qwen3-Omni** - Qwen3-Omni Technical Report. [![arXiv-2509.17765](https://img.shields.io/badge/arXiv--2509.17765-b31b1b.svg)](https://arxiv.org/abs/2509.17765) [![Code-GitHub][im-code]](https://github.com/QwenLM/Qwen3-Omni) [![HF-Model][im-hf]](https://huggingface.co/Qwen/Qwen3-Omni-30B-A3B-Instruct) [![Docs-Link][im-docs]](https://github.com/QwenLM/Qwen3-Omni/blob/main/cookbooks/audio_function_call.ipynb) 🔓
  - _The Instruct model streams text and speech. The audio function-calling example produces structured calls for an application to execute._
- **[2025-06]** **Stream-Omni** - Stream-Omni: Simultaneous Multimodal Interactions with Large Language-Vision-Speech Model. [![arXiv-2506.13642](https://img.shields.io/badge/arXiv--2506.13642-b31b1b.svg)](https://arxiv.org/abs/2506.13642) [![Code-GitHub][im-code]](https://github.com/ictnlp/Stream-Omni) [![HF-Model][im-hf]](https://huggingface.co/ICTNLP/stream-omni-8b) 🔓
  - _Shows the input transcript and response text during speech interaction. These intermediate outputs are distinct from listening while speaking._
- **[2025-03]** **Qwen2.5-Omni** - Qwen2.5-Omni Technical Report. [![arXiv-2503.20215](https://img.shields.io/badge/arXiv--2503.20215-b31b1b.svg)](https://arxiv.org/abs/2503.20215) [![Code-GitHub][im-code]](https://github.com/QwenLM/Qwen2.5-Omni) [![HF-Model][im-hf]](https://huggingface.co/Qwen/Qwen2.5-Omni-7B) [![Blog-Link][im-blog]](https://qwenlm.github.io/blog/qwen2.5-omni/) 🔓
  - _The Talker streams speech tokens from the Thinker’s text and hidden states. These are two parts of one model, not separate dialogue agents._
- **[2025-03] [CVPR'26]** **MoshiVis** - Vision-Speech Models: Teaching Speech Models to Converse about Images. [![arXiv-2503.15633](https://img.shields.io/badge/arXiv--2503.15633-b31b1b.svg)](https://arxiv.org/abs/2503.15633) [![Website-Link][im-web]](https://kyutai.org/moshivis/) [![Code-GitHub][im-code]](https://github.com/kyutai-labs/moshivis) [![HF-Model][im-hf]](https://huggingface.co/kyutai/moshika-vis-pytorch-bf16) 🔓
  - _Gated cross-attention lets Moshi discuss an image while listening and speaking simultaneously. The checkpoint bundles the vision encoder._
- **[2025-01]** **VITA-1.5** - VITA-1.5: Towards GPT-4o Level Real-Time Vision and Speech Interaction. [![arXiv-2501.01957](https://img.shields.io/badge/arXiv--2501.01957-b31b1b.svg)](https://arxiv.org/abs/2501.01957) [![Code-GitHub][im-code]](https://github.com/VITA-MLLM/VITA) [![HF-Model][im-hf]](https://huggingface.co/VITA-MLLM/VITA-1.5) 🔓
  - _Upgraded dual-model omni interaction with streaming speech and vision._
- **[2025-01]** **GLM-Realtime** - Zhipu GLM-Realtime audiovisual API. [![Docs-Link][im-docs]](https://docs.bigmodel.cn/cn/guide/models/sound-and-video/glm-realtime) 🔒
  - _The WebSocket API accepts audio and video frames, supports function calls and offers server or client VAD. Barge-in support alone does not establish native speech duplex._
- **[2024-12]** **IXC2.5-OL** - InternLM-XComposer2.5-OmniLive: A Comprehensive Multimodal System for Long-term Streaming Video and Audio Interactions. [![arXiv-2412.09596](https://img.shields.io/badge/arXiv--2412.09596-b31b1b.svg)](https://arxiv.org/abs/2412.09596) [![Code-GitHub][im-code]](https://github.com/InternLM/InternLM-XComposer/tree/main/InternLM-XComposer-2.5-OmniLive) [![HF-Model][im-hf]](https://huggingface.co/internlm/internlm-xcomposer2d5-ol-7b) 🔓
  - _Perception keeps updating short- and long-term memory from live audio and video. User queries trigger a separate reasoning module._

<a id="when-to-speak"></a>
### 6.2 Visual Response Timing & Proactive Commentary

- **[2026-12]** **MIRAGE** - MIRAGE: Unlocking Proactive Video Understanding from Image Streams. [![arXiv-2612.11602](https://img.shields.io/badge/arXiv--2612.11602-b31b1b.svg)](https://arxiv.org/abs/2612.11602) [![Code-GitHub][im-code]](https://github.com/kyutai-labs/mirage) [![HF-Model][im-hf]](https://huggingface.co/kyutai/mirage-Qwen3.5-9B) [![Blog-Link][im-blog]](https://kyutai.org/blog/2026-12-08-mirage/) 🔓
  - _Predicts reply or silence on each incoming frame using cross-attention. The model consumes images and text; the demo gets its voice from Unmute._
- **[2026-12]** **Gemini 4 Live** - Gemini 4 Live with Background Reasoning and Proactive Video. [![Website-Link][im-web]](https://ai.google.dev/gemini-api/docs/changelog) [![Docs-Link][im-docs]](https://ai.google.dev/gemini-api/docs/models/gemini-4-live) 🔒
  - _Dec 2 release: one endpoint for fast replies or background reasoning with asynchronous tools. Proactive Video can trigger speech on camera or screen changes._
- **[2026-12]** **BLIP-Live-Jev** - BLIP-Live-Jev: Learning Jev-Style Response Decision Controller for Proactive Streaming Video Assistance. [![arXiv-2612.07612](https://img.shields.io/badge/arXiv--2612.07612-b31b1b.svg)](https://arxiv.org/abs/2612.07612) [![Code-GitHub][im-code]](https://github.com/SalesforceAIResearch/BLIPLiveJev) [![HF-Model][im-hf]](https://huggingface.co/Salesforce/BLIP-Live-Jev) 🔓
  - _A controller, not an answer generator: it predicts Silence, Hold or Response and selects when to invoke a separate model._
- **[2026-11]** **AURA 2.0 (Video)** - Beyond Answering: Learning to Speak First and Act in Streaming Video. [![arXiv-2611.17048](https://img.shields.io/badge/arXiv--2611.17048-b31b1b.svg)](https://arxiv.org/abs/2611.17048) [![Website-Link][im-web]](https://aurateam2026.github.io/Aura-2.0/) [![Code-GitHub][im-code]](https://github.com/aurateam2026/Aura2.0) [![HF-Model][im-hf]](https://huggingface.co/aurateam/AURA_2) 🔓
  - _Can initiate a conversation from live visual cues and replace an ongoing response when the scene changes. Speech is supplied by external ASR and TTS._
- **[2026-10]** **OneStreamer** - OneStreamer: Unifying Perception, Memory, and Proactive Response in Streaming Video Interaction. [![arXiv-2610.01762](https://img.shields.io/badge/arXiv--2610.01762-b31b1b.svg)](https://arxiv.org/abs/2610.01762) [![Code-GitHub][im-code]](https://github.com/MCG-NJU/OneStreamer) [![HF-Model][im-hf]](https://huggingface.co/MCG-NJU/OneStreamer-4B) 🔓
  - _4B streaming video LLM with proactive hierarchical caption memory and state-transition learning; OneStreamer-1M training set spans over one million records._
- **[2026-10]** **EgoVoice** - EgoVoice: Proactive Spoken Assistance from Egocentric Multimodal Streams. [![arXiv-2610.12248](https://img.shields.io/badge/arXiv--2610.12248-b31b1b.svg)](https://arxiv.org/abs/2610.12248) [![Website-Link][im-web]](https://egocentricvoice.github.io/) 📄
  - _Framework for training and evaluating proactive egocentric spoken assistants that decide when and what to say from first-person video and audio._
- [⭐️] **[2026-08]** **SeedRealtime / Doubao-Seed-Realtime-1.0** - SeedRealtime: An Audio-Visual Full-Duplex LLM. [![Website-Link][im-web]](https://docs.volcengine.com/docs/doubao-voice/product-dynamics-1?lang=zh) [![Blog-Link][im-blog]](https://seed.bytedance.com/en/seedrealtime) [![Docs-Link][im-docs]](https://docs.volcengine.com/docs/doubao-voice/seedrealtime?lang=zh) 🔒
  - _Announced Aug 5; listed by Volcengine in November. `session.model=1.3.0.0` adds camera or screen frames (up to 2 FPS) to duplex speech for visual triggers and tool use._
- **[2026-06]** **JoyAI-VL-Interaction** - JoyAI-VL-Interaction: Real-Time Vision-Language Interaction Intelligence. [![arXiv-2606.14777](https://img.shields.io/badge/arXiv--2606.14777-b31b1b.svg)](https://arxiv.org/abs/2606.14777) [![Code-GitHub][im-code]](https://github.com/jd-opensource/JoyAI-VL-Interaction) [![HF-Model][im-hf]](https://huggingface.co/jdopensource/JoyAI-VL-Interaction) [![Data-Link][im-data]](https://huggingface.co/datasets/jdopensource/JoyAI-VL-Interaction) 🔓
  - _The vision-language model decides each second whether to stay silent, respond or delegate. Voice interaction uses ASR and TTS around the model._
- **[2026-03]** **StreamingClaw** - StreamingClaw Technical Report. [![arXiv-2603.22120](https://img.shields.io/badge/arXiv--2603.22120-b31b1b.svg)](https://arxiv.org/abs/2603.22120) [![Website-Link][im-web]](https://jackyu6.github.io/StreamingClaw-Page/) 📄
  - _A monitoring agent watches live video for requested events and triggers alerts or tools. The report describes vision and text input with synthesized speech output._
- **[2026-03]** **Proact-VL** - Proact-VL: A Proactive VideoLLM for Real-Time AI Companions. [![arXiv-2603.03447](https://img.shields.io/badge/arXiv--2603.03447-b31b1b.svg)](https://arxiv.org/abs/2603.03447) 📄
  - _Proactive VideoLLM tuned for realtime companion interventions._
- **[2026-01]** **ROMA** - ROMA: Real-time Omni-Multimodal Assistant with Interactive Streaming Understanding. [![arXiv-2601.10323](https://img.shields.io/badge/arXiv--2601.10323-b31b1b.svg)](https://arxiv.org/abs/2601.10323) [![Website-Link][im-web]](https://eureka-maggie.github.io/ROMA_show/) [![Code-GitHub][im-code]](https://github.com/Eureka-Maggie/ROMA) [![HF-Model][im-hf]](https://huggingface.co/EurekaTian/ROMA) [![Data-Link][im-data]](https://huggingface.co/datasets/EurekaTian/ROMA_proactive) 🔓
  - _A Speak Head decides whether to respond to each second of audiovisual input. The checkpoint includes the Thinker, Talker and waveform synthesis modules._
- **[2025-12]** **Streamo** - Streaming Video Instruction Tuning. [![arXiv-2512.21334](https://img.shields.io/badge/arXiv--2512.21334-b31b1b.svg)](https://arxiv.org/abs/2512.21334) [![Website-Link][im-web]](https://jiaerxia.github.io/Streamo/) [![Code-GitHub][im-code]](https://github.com/maifoundations/Streamo) [![HF-Model][im-hf]](https://huggingface.co/JiaerX/Streamo_3B) 🔓
  - _The 3B model predicts response-state tokens to stay silent, wait for more visual evidence or respond as the video unfolds._
- **[2025-12] [ICLR'26]** **MMDuet2** - MMDuet2: Enhancing Proactive Interaction of Video MLLMs with Multi-Turn Reinforcement Learning. [![arXiv-2512.06810](https://img.shields.io/badge/arXiv--2512.06810-b31b1b.svg)](https://arxiv.org/abs/2512.06810) [![Website-Link][im-web]](https://iclr.cc/virtual/2026/poster/10007101) [![Code-GitHub][im-code]](https://github.com/yellow-binary-tree/MMDuet2) [![HF-Model][im-hf]](https://huggingface.co/wangyueqian/MMDuet2) 🔓
  - _Multi-turn reinforcement learning teaches the model to generate a reply or `NO REPLY` as frames arrive, without a hand-tuned trigger threshold._
- **[2025-11] [NeurIPS'25]** **LiveStar** - LiveStar: Live Streaming Assistant for Real-World Online Video Understanding. [![arXiv-2511.05299](https://img.shields.io/badge/arXiv--2511.05299-b31b1b.svg)](https://arxiv.org/abs/2511.05299) [![Code-GitHub][im-code]](https://github.com/sotayang/LiveStar) [![HF-Model][im-hf]](https://huggingface.co/yzy666/LiveStar_8B) 🔓
  - _Streaming verification decoding uses a single forward pass to decide whether to update the narration or remain silent._
- **[2025-10] [ICLR'26]** **StreamingVLM** - StreamingVLM: Real-Time Understanding for Infinite Video Streams. [![arXiv-2510.09608](https://img.shields.io/badge/arXiv--2510.09608-b31b1b.svg)](https://arxiv.org/abs/2510.09608) [![Website-Link][im-web]](https://hanlab.mit.edu/projects/streamingvlm) [![Code-GitHub][im-code]](https://github.com/mit-han-lab/streaming-vlm) [![HF-Model][im-hf]](https://huggingface.co/mit-han-lab/StreamingVLM) 🔓
  - _Learns per-second commentary with an ellipsis for silence. The KV cache retains a short window of video and a longer history of text._
- **[2025-08] [EMNLP Findings'26]** **StreamAgent** - StreamAgent: Towards Anticipatory Agents for Streaming Video Understanding. [![arXiv-2508.01875](https://img.shields.io/badge/arXiv--2508.01875-b31b1b.svg)](https://arxiv.org/abs/2508.01875) [![Website-Link][im-web]](https://aclanthology.org/2026.findings-emnlp.65/) 📄
  - _After a question, the agent predicts where and when evidence will appear and can defer its answer until later frames resolve the question._
- **[2025-06] [EMNLP'25]** **ProAssist** - Proactive Assistant Dialogue Generation from Streaming Egocentric Videos. [![arXiv-2506.05904](https://img.shields.io/badge/arXiv--2506.05904-b31b1b.svg)](https://arxiv.org/abs/2506.05904) [![Website-Link][im-web]](https://pro-assist.github.io/) [![Code-GitHub][im-code]](https://github.com/pro-assist/ProAssist) [![HF-Model][im-hf]](https://huggingface.co/594zyc/ProAssist-Model-L4096-I5) 🧩
  - _Tracks progress in first-person video to decide when to offer guidance or stay silent. The public adapter requires the gated Llama 3.1 8B Instruct base._
- **[2025-05] [NeurIPS'25]** **StreamBridge** - StreamBridge: Turning Your Offline Video Large Language Model into a Proactive Streaming Assistant. [![arXiv-2505.05467](https://img.shields.io/badge/arXiv--2505.05467-b31b1b.svg)](https://arxiv.org/abs/2505.05467) [![Code-GitHub][im-code]](https://github.com/apple-aiml-research/ml-streambridge) 🧩
  - _A separate activation model decides when an offline video LLM should respond from compressed memory. The authors released code and synthetic data but withheld weights over video copyright restrictions._
- **[2025-04] [ACM MM'25]** **TimeChat-Online** - TimeChat-Online: 80% Visual Tokens are Naturally Redundant in Streaming Videos. [![arXiv-2504.17343](https://img.shields.io/badge/arXiv--2504.17343-b31b1b.svg)](https://arxiv.org/abs/2504.17343) [![Website-Link][im-web]](https://timechat-online.github.io/) [![Code-GitHub][im-code]](https://github.com/yaolinli/TimeChat-Online) [![HF-Model][im-hf]](https://huggingface.co/wyccccc/TimeChatOnline-7B) 🔓
  - _Drops redundant visual tokens between frames. A dip in the drop rate signals a scene change and can trigger a response without a new question._
- **[2025-04] [CVPR'25]** **LiveCC** - LiveCC: Learning Video LLM with Streaming Speech Transcription at Scale. [![arXiv-2504.16030](https://img.shields.io/badge/arXiv--2504.16030-b31b1b.svg)](https://arxiv.org/abs/2504.16030) [![Website-Link][im-web]](https://showlab.github.io/livecc/) [![Code-GitHub][im-code]](https://github.com/showlab/livecc) [![HF-Model][im-hf]](https://huggingface.co/chenjoya/LiveCC-7B-Instruct) 🔓
  - _Learns live commentary from video frames interleaved with timestamped speech transcripts. An ellipsis marks intervals with no words._
- **[2025-03] [ICCV'25]** **ViSpeak** - ViSpeak: Visual Instruction Feedback in Streaming Videos. [![arXiv-2503.12769](https://img.shields.io/badge/arXiv--2503.12769-b31b1b.svg)](https://arxiv.org/abs/2503.12769) [![Code-GitHub][im-code]](https://github.com/HumanMLLM/ViSpeak) [![HF-Model][im-hf]](https://huggingface.co/fushh7/ViSpeak-s3) 🔓
  - _The stage-three checkpoint learns to respond to visual instructions, such as greeting a user who waves at the camera._
- **[2025-03] [ICCV'25]** **StreamMind** - StreamMind: Unlocking Full Frame Rate Streaming Video Dialogue through Event-Gated Cognition. [![arXiv-2503.06220](https://img.shields.io/badge/arXiv--2503.06220-b31b1b.svg)](https://arxiv.org/abs/2503.06220) [![Code-GitHub][im-code]](https://github.com/xinding-bot/StreamMind) 🧩
  - _An event gate decides when new video warrants a response. Training, evaluation and serving code are public; no trained checkpoint was verified._
- **[2025-03] [CVPR'25]** **LION-FS** - LION-FS: Fast & Slow Video-Language Thinker as Online Video Assistant. [![arXiv-2503.03663](https://img.shields.io/badge/arXiv--2503.03663-b31b1b.svg)](https://arxiv.org/abs/2503.03663) [![Code-GitHub][im-code]](https://github.com/iLearn-Lab/CVPR25-LION-FS) 🧩
  - _A fast path decides frame by frame whether to respond. A slower path examines keyframes in detail to generate the reply._
- **[2025-03]** **AssistPDA** - AssistPDA: An Online Video Surveillance Assistant for Video Anomaly Prediction, Detection, and Analysis. [![arXiv-2503.21904](https://img.shields.io/badge/arXiv--2503.21904-b31b1b.svg)](https://arxiv.org/abs/2503.21904) 📄
  - _A threshold on the streaming EOS probability triggers anomaly forecasts or alerts. The model answers follow-up questions about the event on demand._
- **[2025-02] [NAACL Findings'25]** **EgoSpeak** - EgoSpeak: Learning When to Speak for Egocentric Conversational Agents in the Wild. [![arXiv-2502.14892](https://img.shields.io/badge/arXiv--2502.14892-b31b1b.svg)](https://arxiv.org/abs/2502.14892) [![Website-Link][im-web]](https://jun297.github.io/EgoSpeak/) [![Code-GitHub][im-code]](https://github.com/jun297/EgoSpeak) [![HF-Model][im-hf]](https://huggingface.co/kjunh/EgoSpeak) 🔓
  - _Predicts when the camera wearer will start speaking from first-person audio and video. The released models predict timing, not the words to say._
- **[2025-01] [CVPR'25]** **Dispider** - Dispider: Enabling Video LLMs with Active Real-Time Interaction via Disentangled Perception, Decision, and Reaction. [![arXiv-2501.03218](https://img.shields.io/badge/arXiv--2501.03218-b31b1b.svg)](https://arxiv.org/abs/2501.03218) [![Code-GitHub][im-code]](https://github.com/Mark12Ding/Dispider) [![HF-Model][im-hf]](https://huggingface.co/Mar2Ding/Dispider) 🔓
  - _A 1.5B model maintains temporal memory and decides when to invoke a 7B response model. The checkpoint includes both._
- **[2024-11] [EMNLP Findings'25]** **MMDuet** - VideoLLM Knows When to Speak: Enhancing Time-Sensitive Video Comprehension with Video-Text Duet Interaction Format. [![arXiv-2411.17991](https://img.shields.io/badge/arXiv--2411.17991-b31b1b.svg)](https://arxiv.org/abs/2411.17991) [![Website-Link][im-web]](https://aclanthology.org/2025.findings-emnlp.336/) [![Code-GitHub][im-code]](https://github.com/yellow-binary-tree/MMDuet) [![HF-Model][im-hf]](https://huggingface.co/wangyueqian/MMDuet) 🔓
  - _Two heads score each frame for new information and relevance to the query to decide when to reply. The released adapter requires LLaVA-OneVision-Qwen2-7B-OV._
- [⭐️] **[2024-06] [CVPR'24]** **VideoLLM-online** - VideoLLM-online: Online Video Large Language Model for Streaming Video. [![arXiv-2406.11816](https://img.shields.io/badge/arXiv--2406.11816-b31b1b.svg)](https://arxiv.org/abs/2406.11816) [![Website-Link][im-web]](https://showlab.github.io/videollm-online/) [![Code-GitHub][im-code]](https://github.com/showlab/videollm-online) [![HF-Model][im-hf]](https://huggingface.co/chenjoya/videollm-online-8b-v1plus) 🧩
  - _A streaming EOS prediction after each frame determines whether to wait or respond. Hugging Face automatically approves requests for the v1+ adapter; the Llama 3 8B Instruct base requires separate approval._

<a id="streaming-video-qa"></a>
### 6.3 Query-Driven Streaming Video QA

- **[2025-10] [ICML'26]** **video-SALMONN S** - video-SALMONN S: Memory-Enhanced Streaming Audio-Visual LLM. [![arXiv-2510.11129](https://img.shields.io/badge/arXiv--2510.11129-b31b1b.svg)](https://arxiv.org/abs/2510.11129) [![Code-GitHub][im-code]](https://github.com/bytedance/SALMONN/tree/video-salmonn-S) [![HF-Model][im-hf]](https://huggingface.co/tsinghua-ee/video_SALMONN_S) 🔓
  - _Test-time training updates long-term memory as video arrives. A question selects relevant cached context. Both the base model and the LoRA adapter with the memory layer are public._
- **[2025-03] [ICLR'25]** **ReKV** - Streaming Video Question-Answering with In-context Video KV-Cache Retrieval. [![arXiv-2503.00540](https://img.shields.io/badge/arXiv--2503.00540-b31b1b.svg)](https://arxiv.org/abs/2503.00540) [![Code-GitHub][im-code]](https://github.com/Becomebright/ReKV) 🧩
  - _A training-free method for existing video LLMs. It offloads video KV caches as frames arrive and retrieves relevant entries when the user asks a question._
- **[2025-01]** **VideoChat-Online** - Online Video Understanding: OVBench and VideoChat-Online. [![arXiv-2501.00584](https://img.shields.io/badge/arXiv--2501.00584-b31b1b.svg)](https://arxiv.org/abs/2501.00584) [![Code-GitHub][im-code]](https://github.com/MCG-NJU/VideoChat-Online) [![HF-Model][im-hf]](https://huggingface.co/MCG-NJU/VideoChatOnline-4B) 🔓
  - _A pyramid memory bank retains visual details at multiple time scales for questions asked during playback. The model has no built-in proactive trigger._
- **[2024-12]** **StreamChat** - StreamChat: Chatting with Streaming Video. [![arXiv-2412.08646](https://img.shields.io/badge/arXiv--2412.08646-b31b1b.svg)](https://arxiv.org/abs/2412.08646) [![Website-Link][im-web]](https://jihaonew.github.io/projects/streamchat.html) 📄
  - _After a user asks a question, each decoding step attends to the latest video frames so the answer can reflect changes during generation._
- **[2024-06]** **Flash-VStream** - Flash-VStream: Memory-Based Real-Time Understanding for Long Video Streams. [![arXiv-2406.08085](https://img.shields.io/badge/arXiv--2406.08085-b31b1b.svg)](https://arxiv.org/abs/2406.08085) [![Website-Link][im-web]](https://invinciblewyq.github.io/vstream-page/) [![Code-GitHub][im-code]](https://github.com/IVGSZ/Flash-VStream/tree/main/Flash-VStream-LLaVA) [![HF-Model][im-hf]](https://huggingface.co/IVGSZ/Flash-VStream-7b) 🔓
  - _One process continuously writes video frames to STAR memory. A separate process reads it when the user asks a question. The linked weights are the 2024 LLaVA version._

<a id="embodied"></a>
## 🤖 7. Embodied Interaction

Distinguish speech and motion, hierarchical control, and the ability to revise an action in progress. Two control rates alone do not imply live correction; a spoken command does not imply speech output.

<a id="embodied-duplex"></a>
### 7.1 Full-Duplex Embodied Models

- **[2026-12]** **Movens-Live** - Movens-Live: Humanoid Full-Duplex Interaction with Concurrent Speech and Whole-Body Motion. [![arXiv-2612.33213](https://img.shields.io/badge/arXiv--2612.33213-b31b1b.svg)](https://arxiv.org/abs/2612.33213) [![Code-GitHub][im-code]](https://github.com/yediong/Movens-Live) [![HF-Model][im-hf]](https://huggingface.co/Tinghong-Ye66/Movens-Live) 🔓
  - _Speech and motion share audiovisual perception but keep separate memories. Writing behaviour states back reduces premature takeovers. Cross-event transition learning smooths motion when a new spoken instruction interrupts it. Requires Qwen2.5-Omni-3B._
- **[2026-11]** **EMIP** - EMIP: Embodied Multi-Party Interaction Platform. [![arXiv-2611.29333](https://img.shields.io/badge/arXiv--2611.29333-b31b1b.svg)](https://arxiv.org/abs/2611.29333) [![Code-GitHub][im-code]](https://github.com/AI-Humans-Lab/EMIP-Embodied-Multi-Party-Interaction-Platform) 🧩
  - _Shared virtual environment for humans and agents to talk and act concurrently. MCP interfaces expose observations, actions and audio I/O; this is a platform, not a robot checkpoint._
- **[2026-11]** **EIP** - Embodied Interaction Policy: A Unified Model for Full-Duplex Human-Robot Interaction. [![arXiv-2611.27327](https://img.shields.io/badge/arXiv--2611.27327-b31b1b.svg)](https://arxiv.org/abs/2611.27327) [![Website-Link][im-web]](https://youqiang-gui.github.io/EIP/) [![Code-GitHub][im-code]](https://github.com/Youqiang-Gui/EIP) 🧩
  - _Joint attention couples speech and motion experts to coordinate gestures during listening, speaking and interruptions. Training and offline inference code require external checkpoints._
- **[2026-10]** **ELLSA 2** - Full-Duplex Interaction with Speech, Expressions and Gestures. [![arXiv-2610.21452](https://img.shields.io/badge/arXiv--2610.21452-b31b1b.svg)](https://arxiv.org/abs/2610.21452) [![Code-GitHub][im-code]](https://github.com/bytedance/SALMONN/tree/ELLSA2) [![HF-Model][im-hf]](https://huggingface.co/tsinghua-ee/ELLSA2) 🔓
  - _End-to-end full-duplex speech with streaming gesture and expression generation; releases standalone generator checkpoints and ELLSA2 branch code._
- **[2026-09]** **MIRA** - MIRA: Real-Time Full-Duplex Human-Robot Interaction for Embodied Companions. [![arXiv-2609.24547](https://img.shields.io/badge/arXiv--2609.24547-b31b1b.svg)](https://arxiv.org/abs/2609.24547) [![Website-Link][im-web]](https://gagajian.github.io/MIRA/) 📄
  - _A fast gate can stop speech and gestures during a user interruption. A slower dialogue policy decides whether to answer or resume the interrupted response._
- **[2025-10]** **VITA-E** - VITA-E: Natural Embodied Interaction with Concurrent Seeing, Hearing, Speaking, and Acting. [![arXiv-2510.21817](https://img.shields.io/badge/arXiv--2510.21817-b31b1b.svg)](https://arxiv.org/abs/2510.21817) [![Code-GitHub][im-code]](https://github.com/Tencent/VITA/tree/VITA-E) [![HF-Model][im-hf]](https://huggingface.co/VITA-MLLM/VITA-E) 🔓
  - _While the active model executes a task, a listening model monitors new commands. Robot trials include spoken task switches and emergency stops._
- **[2025-10] [ICLR'26]** **ELLSA** - End-to-end Listen, Look, Speak and Act. [![arXiv-2510.16756](https://img.shields.io/badge/arXiv--2510.16756-b31b1b.svg)](https://arxiv.org/abs/2510.16756) [![Code-GitHub][im-code]](https://github.com/bytedance/SALMONN/tree/ELLSA) [![HF-Model][im-hf]](https://huggingface.co/tsinghua-ee/ELLSA) 🧩
  - _Answers questions while acting but cancels the action on a spoken stop command. The ELLSA checkpoint is public; the published inference setup also requires gated Llama 3.1 8B Instruct._
- **[2025-06]** **RoboEgo** - RoboEgo System Card: An Omnimodal Model with Native Full Duplexity. [![arXiv-2506.01934](https://img.shields.io/badge/arXiv--2506.01934-b31b1b.svg)](https://arxiv.org/abs/2506.01934) 📄
  - _Separate decoders generate speech, text and robot actions from a shared state. The public FLM-Audio variant covers audio and language, not the full robot model._

<a id="embodied-dual-vla"></a>
### 7.2 Hierarchical & Fast–Slow Robot Control

- **[2025-10]** **Gemini Robotics** - Gemini Robotics 1.5: Pushing the Frontier of Generalist Robots with Advanced Embodied Reasoning, Thinking, and Motion Transfer. [![arXiv-2510.03342](https://img.shields.io/badge/arXiv--2510.03342-b31b1b.svg)](https://arxiv.org/abs/2510.03342) 🔒
  - _Orchestrator plans/tools; thinking action model executes motor skills._
- **[2025-06] [NeurIPS'25]** **Fast-in-Slow** - Fast-in-Slow: A Dual-System Foundation Model Unifying Fast Manipulation within Slow Reasoning. [![arXiv-2506.01953](https://img.shields.io/badge/arXiv--2506.01953-b31b1b.svg)](https://arxiv.org/abs/2506.01953) [![Website-Link][im-web]](https://fast-in-slow.github.io) [![Code-GitHub][im-code]](https://github.com/CHEN-H01/Fast-in-Slow) [![HF-Model][im-hf]](https://huggingface.co/chenhao01/fisvla) 🔓
  - _FiS-VLA reuses the final transformer blocks of the slower vision-language model for fast action generation. The release includes the pretrained policy._
- **[2025-05]** **RoboOS** - RoboOS: A Hierarchical Embodied Framework for Cross-Embodiment and Multi-Agent Collaboration. [![arXiv-2505.03673](https://img.shields.io/badge/arXiv--2505.03673-b31b1b.svg)](https://arxiv.org/abs/2505.03673) [![Code-GitHub][im-code]](https://github.com/FlagOpen/RoboOS) 🧩
  - _Explicit brain–cerebellum hierarchy for cross-embodiment collaboration._
- **[2025-03]** **GR00T N1** - GR00T N1: An Open Foundation Model for Generalist Humanoid Robots. [![arXiv-2503.14734](https://img.shields.io/badge/arXiv--2503.14734-b31b1b.svg)](https://arxiv.org/abs/2503.14734) [![Code-GitHub][im-code]](https://github.com/NVIDIA/Isaac-GR00T/releases/tag/n1-release) [![HF-Model][im-hf]](https://huggingface.co/nvidia/GR00T-N1-2B) [![Blog-Link][im-blog]](https://developer.nvidia.com/blog/accelerate-generalist-humanoid-robot-development-with-nvidia-isaac-gr00t-n1/) 🔓
  - _In the original N1 model, a 10 Hz vision-language module conditions a diffusion transformer that generates motor actions at 120 Hz._
- [⭐️] **[2025-02] [ICML'25]** **Hi Robot** - Hi Robot: Open-Ended Instruction Following with Hierarchical Vision-Language-Action Models. [![arXiv-2502.19417](https://img.shields.io/badge/arXiv--2502.19417-b31b1b.svg)](https://arxiv.org/abs/2502.19417) [![Website-Link][im-web]](https://www.pi.website/research/hirobot) 📄
  - _A high-level VLM grounds corrections such as “that's not trash” in the current scene and revises the next instruction for the π0 controller._
- **[2025-02]** **Helix** - Helix: A Vision-Language-Action Model for Generalist Humanoid Control. [![Blog-Link][im-blog]](https://www.figure.ai/news/helix) 🔒
  - _7B System-2 latent updater with 200Hz System-1 humanoid control._
- **[2024-10]** **RoboDual** - Towards Synergistic, Generalized, and Efficient Dual-System for Robotic Manipulation. [![arXiv-2410.08001](https://img.shields.io/badge/arXiv--2410.08001-b31b1b.svg)](https://arxiv.org/abs/2410.08001) [![Website-Link][im-web]](https://huggingface.co/qwbu/RoboDual-Specialist) [![Code-GitHub][im-code]](https://github.com/OpenDriveLab/RoboDual) [![HF-Model][im-hf]](https://huggingface.co/qwbu/RoboDual-OpenVLA-Generalist) 🔓
  - _A slow OpenVLA generalist supplies task features and discretized actions to a faster diffusion specialist. The two CALVIN checkpoints are released separately._
- **[2024-03] [RSS'24]** **YAY Robot** - Yell At Your Robot: Improving On-the-Fly from Language Corrections. [![arXiv-2403.12910](https://img.shields.io/badge/arXiv--2403.12910-b31b1b.svg)](https://arxiv.org/abs/2403.12910) [![Website-Link][im-web]](https://yay-robot.github.io/) [![Code-GitHub][im-code]](https://github.com/yay-robot/yay_robot) 🧩
  - _Spoken corrections temporarily override the high-level policy and guide the low-level controller. The same corrections later train the high-level policy._

<a id="embodied-interjections"></a>
### 7.3 Mid-Task Interruption & Language Corrections

- **[2026-12]** **SHINE / Talk2Switch** - Speak, Plan, Switch: A Benchmark and Interactive Agent Harness for Acting on Evolving User Intent. [![arXiv-2612.37610](https://img.shields.io/badge/arXiv--2612.37610-b31b1b.svg)](https://arxiv.org/abs/2612.37610) [![Website-Link][im-web]](https://geyi-fan.github.io/Talk2Switch/) 📄
  - _A versioned task manager rejects stale plans after spoken revisions. Talk2Switch tests whether a robot can switch goals from the physical state left by earlier actions, without resetting._
- **[2026-12]** **Movens-Live** - Movens-Live: Humanoid Full-Duplex Interaction with Concurrent Speech and Whole-Body Motion. [![arXiv-2612.33213](https://img.shields.io/badge/arXiv--2612.33213-b31b1b.svg)](https://arxiv.org/abs/2612.33213) [![Code-GitHub][im-code]](https://github.com/yediong/Movens-Live) [![HF-Model][im-hf]](https://huggingface.co/Tinghong-Ye66/Movens-Live) 🔓
  - _Speech and motion share audiovisual perception but keep separate memories. Writing behaviour states back reduces premature takeovers. Cross-event transition learning smooths motion when a new spoken instruction interrupts it. Requires Qwen2.5-Omni-3B._
- **[2026-03] [IJRR'26]** **HEAR** - Towards the Vision-Sound-Language-Action Paradigm: The HEAR Framework for Sound-Centric Manipulation. [![arXiv-2603.16086](https://img.shields.io/badge/arXiv--2603.16086-b31b1b.svg)](https://arxiv.org/abs/2603.16086) [![Website-Link][im-web]](https://hear.irmv.top/) [![Code-GitHub][im-code]](https://github.com/IRMVLab/HEAR) [![HF-Model][im-hf]](https://huggingface.co/biubiu2/HEAR-Qwen3-Omni-30B-A3B-Instruct-Pruned) [![Data-Link][im-data]](https://huggingface.co/datasets/biubiu2/OpenX-Sound) 🧩
  - _Streaming audio memory preserves cues between control updates. HEAR-Bench tests a spoken reset during motion and corrections conveyed by intonation. The linked weights are a backbone, not a trained control policy._
- **[2025-10]** **VITA-E** - VITA-E: Natural Embodied Interaction with Concurrent Seeing, Hearing, Speaking, and Acting. [![arXiv-2510.21817](https://img.shields.io/badge/arXiv--2510.21817-b31b1b.svg)](https://arxiv.org/abs/2510.21817) [![Code-GitHub][im-code]](https://github.com/Tencent/VITA/tree/VITA-E) [![HF-Model][im-hf]](https://huggingface.co/VITA-MLLM/VITA-E) 🔓
  - _While the active model executes a task, a listening model monitors new commands. Robot trials include spoken task switches and emergency stops._
- **[2025-10] [ICLR'26]** **ELLSA** - End-to-end Listen, Look, Speak and Act. [![arXiv-2510.16756](https://img.shields.io/badge/arXiv--2510.16756-b31b1b.svg)](https://arxiv.org/abs/2510.16756) [![Code-GitHub][im-code]](https://github.com/bytedance/SALMONN/tree/ELLSA) [![HF-Model][im-hf]](https://huggingface.co/tsinghua-ee/ELLSA) 🧩
  - _Answers questions while acting but cancels the action on a spoken stop command. The ELLSA checkpoint is public; the published inference setup also requires gated Llama 3.1 8B Instruct._
- **[2025-06]** **SwitchVLA** - SwitchVLA: Execution-Aware Task Switching for Vision-Language-Action Models. [![arXiv-2506.03574](https://img.shields.io/badge/arXiv--2506.03574-b31b1b.svg)](https://arxiv.org/abs/2506.03574) [![Website-Link][im-web]](https://switchvla.github.io/) 📄
  - _When a new instruction arrives during manipulation, the policy uses the current contact phase to switch tasks without a separate planner._
- **[2025-05] [ICLR'26]** **OneTwoVLA** - OneTwoVLA: A Unified Vision-Language-Action Model with Adaptive Reasoning. [![arXiv-2505.11917](https://img.shields.io/badge/arXiv--2505.11917-b31b1b.svg)](https://arxiv.org/abs/2505.11917) [![Website-Link][im-web]](https://one-two-vla.github.io/) [![Code-GitHub][im-code]](https://github.com/Fanqi-Lin/OneTwoVLA) [![Data-Link][im-data]](https://huggingface.co/datasets/Richard-Nai/onetwovla-dataset) 🧩
  - _A single policy accepts text corrections and switches between reasoning and acting. The robot pauses for two to three seconds during reasoning, rather than running both loops concurrently._
- [⭐️] **[2025-02] [ICML'25]** **Hi Robot** - Hi Robot: Open-Ended Instruction Following with Hierarchical Vision-Language-Action Models. [![arXiv-2502.19417](https://img.shields.io/badge/arXiv--2502.19417-b31b1b.svg)](https://arxiv.org/abs/2502.19417) [![Website-Link][im-web]](https://www.pi.website/research/hirobot) 📄
  - _A high-level VLM grounds corrections such as “that's not trash” in the current scene and revises the next instruction for the π0 controller._
- **[2024-03] [RSS'24]** **YAY Robot** - Yell At Your Robot: Improving On-the-Fly from Language Corrections. [![arXiv-2403.12910](https://img.shields.io/badge/arXiv--2403.12910-b31b1b.svg)](https://arxiv.org/abs/2403.12910) [![Website-Link][im-web]](https://yay-robot.github.io/) [![Code-GitHub][im-code]](https://github.com/yay-robot/yay_robot) 🧩
  - _Spoken corrections temporarily override the high-level policy and guide the low-level controller. The same corrections later train the high-level policy._

<a id="embodied-instruction"></a>
### 7.4 Voice-Conditioned Actions

- **[2025-10]** **RoboOmni** - RoboOmni: Proactive Robot Manipulation in Omni-modal Context. [![arXiv-2510.23763](https://img.shields.io/badge/arXiv--2510.23763-b31b1b.svg)](https://arxiv.org/abs/2510.23763) [![Website-Link][im-web]](https://openmoss.github.io/RoboOmni/) [![Code-GitHub][im-code]](https://github.com/OpenMOSS/RoboOmni) [![HF-Model][im-hf]](https://huggingface.co/OpenMOSS-Team/RoboOmni) 🔓
  - _Infers the intended action from dialogue, environmental sounds and visual cues. It can ask for clarification before acting; this is distinct from changing tasks mid-execution._
- **[2025-02]** **VLAS** - VLAS: Vision-Language-Action Model With Speech Instructions For Customized Robot Manipulation. [![arXiv-2502.13508](https://img.shields.io/badge/arXiv--2502.13508-b31b1b.svg)](https://arxiv.org/abs/2502.13508) [![Code-GitHub][im-code]](https://github.com/whichwhichgone/VLAS) 🧩
  - _Uses spoken instructions and speaker identity to personalize robot actions. The experiments test instruction following, not mid-task corrections._

<a id="cross-cutting"></a>
## 🔬 8. Cross-Cutting Technical Themes

Methods that cut across model families: turn-taking, RL alignment for duplex behaviour, expressive control, simultaneous interpretation, multi-party interaction, and low-latency decoding.

<a id="turn-taking-methods"></a>
### 8.1 Turn-Taking, Backchannel & Interruption

- [⭐️] **[2026-12]** **Sophon-Realtime v2** - Speak Early, Commit Late: An Anchor-Producer Architecture for Thinking While Speaking in a Full-Duplex Voice Model. [![arXiv-2612.12517](https://img.shields.io/badge/arXiv--2612.12517-b31b1b.svg)](https://arxiv.org/abs/2612.12517) [![Code-GitHub][im-code]](https://github.com/adventists-ai/sophon-realtime) [![HF-Model][im-hf]](https://huggingface.co/adventists-ai/Sophon-Realtime-v2-29B) 🔓
  - _One model plays both producer and anchor. The anchor paces clauses to playback and withholds numbers or verdicts until the producer's private reasoning supports them._
- **[2026-12]** **RWKV-Duplex** - RWKV-7 Duplex Chinese Voice Assistant with Five-State Turn Control. [![Code-GitHub][im-code]](https://github.com/w1c2j3/RWKV-Duplex) [![HF-Model][im-hf]](https://huggingface.co/RWKV-Agent-Lab/RWKV-Duplex-OpenSource) 🔓
  - _Separate control and content paths consume continuous SenseVoice features without an ASR transcript. A five-state controller coordinates the 1.5B RWKV model and streaming Qwen3-TTS._
- **[2026-12]** **Fish Audio ATD** - Fish Audio Automatic Turn Detection Technical Report. [![arXiv-2612.21921](https://img.shields.io/badge/arXiv--2612.21921-b31b1b.svg)](https://arxiv.org/abs/2612.21921) [![Code-GitHub][im-code]](https://github.com/fishaudio/fish-realtime) [![HF-Model][im-hf]](https://huggingface.co/fishaudio/realtime1-mini-atd) 🔓
  - _Reads 320 ms of caller audio plus a playback flag. An early endpoint can trigger a draft that is discarded if the caller resumes; backchannels are distinct from interruptions._
- **[2026-12]** **Duplex-Qwen3-4B** - Duplex-Qwen3-4B: A Full-Duplex Language Model That Listens While It Speaks. [![arXiv-2612.28729](https://img.shields.io/badge/arXiv--2612.28729-b31b1b.svg)](https://arxiv.org/abs/2612.28729) [![HF-Model][im-hf]](https://huggingface.co/aradhye/duplex-qwen3-4b) [![Data-Link][im-data]](https://huggingface.co/datasets/aradhye/duplex-conversations) 🔓
  - _Two timed text streams, one token or silence per 80 ms frame. The release contains the Qwen3 adapters and timing heads, not a speech encoder or synthesizer; evaluation uses synthetic dialogue and self-play._
- **[2026-12]** **Bandera** - Bandera: A Cascaded Multimodal Full-Duplex System with Audio-Visual Turn-Taking. [![arXiv-2612.37717](https://img.shields.io/badge/arXiv--2612.37717-b31b1b.svg)](https://arxiv.org/abs/2612.37717) 📄
  - _A VLM specifies which events to watch. A separate audiovisual turn model continuously chooses speak, wait or interrupt, with external ASR and TTS._
- **[2026-12]** **BRIDGE** - Known in Latent, Lost in Decoding: The Representation--Execution Gap in Full-Duplex Speech. [![arXiv-2612.07578](https://img.shields.io/badge/arXiv--2612.07578-b31b1b.svg)](https://arxiv.org/abs/2612.07578) 📄
  - _Two gates read changes in frozen hidden states. One decides whether to yield during playback; the other suppresses bystanders or initiates a reply while listening._
- **[2026-11]** **SAVA** - Semantic Acoustic Voice Activity: Streaming Speech and End-of-Turn Detection. [![Code-GitHub][im-code]](https://github.com/inworld-ai/sava) [![HF-Model][im-hf]](https://huggingface.co/inworld/sava) [![Blog-Link][im-blog]](https://inworld.ai/blog/introducing-sava) 🔓
  - _One streaming network estimates two separate probabilities, speech activity and turn completion, so a pause need not trigger a reply._
- **[2026-11]** **Omni-JEV** - Omni-JEV: Text and Dual-Stream Speech Decisions. [![arXiv-2611.13777](https://img.shields.io/badge/arXiv--2611.13777-b31b1b.svg)](https://arxiv.org/abs/2611.13777) 📄
  - _At a segment boundary, user and assistant audio plus playback context determine whether to listen, start, continue, stop or recover. Evaluated as a decision policy, not a speech generator._
- **[2026-10]** **XTurnix** - XTurnix: Large-Scale Self-Supervised Turn Control through Two-State Binary Decisions. [![arXiv-2610.04400](https://img.shields.io/badge/arXiv--2610.04400-b31b1b.svg)](https://arxiv.org/abs/2610.04400) [![Code-GitHub][im-code]](https://github.com/xcc-zach/xturnix) [![HF-Model][im-hf]](https://huggingface.co/xcczach/xturnix-pt) 🔓
  - _Compact text turn controller with state-conditioned keep/start/stop actions, pretrained on 5.5M self-supervised examples._
- **[2026-10]** **Window Likelihood** - Integrate the Reward, Don't Sample It: Window Likelihood for Interruptions and Backchannels in Full-Duplex Speech Models. [![arXiv-2610.35581](https://img.shields.io/badge/arXiv--2610.35581-b31b1b.svg)](https://arxiv.org/abs/2610.35581) 📄
  - _Computes the probability of stopping within a short window instead of sampling stop decisions. Evaluates missed interruptions and false stops on backchannels separately._
- **[2026-10]** **VoxTurn** - VoxTurn: Answering Several Turn-Taking Questions in One Pass with One Model. [![arXiv-2610.21150](https://img.shields.io/badge/arXiv--2610.21150-b31b1b.svg)](https://arxiv.org/abs/2610.21150) [![Website-Link][im-web]](https://swagshaw.github.io/voxturn/) [![HF-Model][im-hf]](https://huggingface.co/AustinXiao/voxturn) [![Docs-Link][im-docs]](https://huggingface.co/AustinXiao/voxturn/blob/main/voxturn.py) 🧩
  - _Scores turn completion and interruption intent in one pass. The release includes inference code, LoRA weights, a projector and a scoring head; it downloads the open Qwen3-ASR backbone separately._
- **[2026-10]** **Tyger** - Tyger: Open-Weight Streaming ASR with Full-Duplex Turn Control. [![Website-Link][im-web]](https://www.nineninesix.ai/) [![Code-GitHub][im-code]](https://github.com/nineninesix-ai/tyger-s2s) [![HF-Model][im-hf]](https://huggingface.co/nineninesix/tyger) 🔓
  - _Nemotron streaming ASR plus a 14M causal GRU that classifies endpoint, barge-in, and backchannel every 80 ms; tyger-s2s is the accompanying local voice-agent stack._
- **[2026-10]** **Initiative Vector** - Reference-Guided Turn-Taking Style Transfer for Full-Duplex Spoken Language Models. [![arXiv-2610.20763](https://img.shields.io/badge/arXiv--2610.20763-b31b1b.svg)](https://arxiv.org/abs/2610.20763) [![Website-Link][im-web]](https://elpsykongloo.github.io/initiative-vector/) 📄
  - _Identifies a late-layer initiative vector that steers speech ratio and turn-taking style without retraining._
- **[2026-09]** **BC-Head** - Controlling Backchannels in Streamable Full-duplex Models. [![arXiv-2609.29418](https://img.shields.io/badge/arXiv--2609.29418-b31b1b.svg)](https://arxiv.org/abs/2609.29418) 📄
  - _Dedicated head for controllable backchannels in streamable duplex models._
- **[2026-08]** **X2-Turn** - X2-Turn: Frame-Synchronous Dual-Head Modeling for Joint Streaming ASR and Turn State Prediction. [![arXiv-2608.10878](https://img.shields.io/badge/arXiv--2608.10878-b31b1b.svg)](https://arxiv.org/abs/2608.10878) [![Code-GitHub][im-code]](https://github.com/X-Square-Robot/X2-Turn) [![HF-Model][im-hf]](https://huggingface.co/x-square-robot/X2-Turn-4B-0812) 🔓
  - _Streams Chinese and English transcripts and predicts silence, ongoing speech, turn completion or a backchannel every 80 ms._
- **[2026-06] [Interspeech'26]** **Endpoint Anticipation** - Endpoint Anticipation for Low-Latency Spoken Dialogue. [![arXiv-2606.13450](https://img.shields.io/badge/arXiv--2606.13450-b31b1b.svg)](https://arxiv.org/abs/2606.13450) [![Code-GitHub][im-code]](https://github.com/bloodraven66/EndpointAnticipation) [![HF-Model][im-hf]](https://huggingface.co/viks66/endpoint-anticipation) 🔓
  - _Predicts a likely turn end so the backend can draft early. Playback waits for a confirmed endpoint._
- **[2026-06]** **Audio-Interaction** - Audio Interaction Model. [![arXiv-2606.05121](https://img.shields.io/badge/arXiv--2606.05121-b31b1b.svg)](https://arxiv.org/abs/2606.05121) [![Website-Link][im-web]](https://xzf-thu.github.io/Audio-Interaction/) [![Code-GitHub][im-code]](https://github.com/xzf-thu/Audio-Interaction) [![HF-Model][im-hf]](https://huggingface.co/zhifeixie/AudioInteraction) [![Data-Link][im-data]](https://huggingface.co/datasets/zhifeixie/StreamAudio-2M) 🔓
  - _The streaming backbone used in EIP chooses silence or a text response from successive audio chunks. Standalone output is text, not synthesized speech._
- **[2026-04]** **TurnSense** - TurnSense and TurnSense 1.1: Three-Class Semantic Turn Detection for Chinese and English Speech Interaction. [![Code-GitHub][im-code]](https://github.com/Bairong-Xdynamics/TurnSense) [![HF-Model][im-hf]](https://huggingface.co/brgroup/TurnSense) 🔓
  - _Classifies input as complete, incomplete or invalid. Version 1.1 improves English turn detection; the host application decides whether to interrupt._
- **[2026-03]** **SoulX-Duplug** - SoulX-Duplug: Plug-and-Play Streaming State Prediction Module for Realtime Full-Duplex Speech Conversation. [![arXiv-2603.14877](https://img.shields.io/badge/arXiv--2603.14877-b31b1b.svg)](https://arxiv.org/abs/2603.14877) [![Code-GitHub][im-code]](https://github.com/Soul-AILab/SoulX-Duplug) [![HF-Model][im-hf]](https://huggingface.co/Soul-AILab/SoulX-Duplug-0.6B) 🔓
  - _Transcribes incoming speech chunks and signals when the system can take the turn. The plugin does not generate the spoken reply._
- **[2026-03]** **DualTurn** - DualTurn: Learning Turn-Taking from Dual-Channel Generative Speech Pretraining. [![arXiv-2603.08216](https://img.shields.io/badge/arXiv--2603.08216-b31b1b.svg)](https://arxiv.org/abs/2603.08216) [![HF-Model][im-hf]](https://huggingface.co/anyreach-ai/dualturn-qwen2.5-mimi-0.5B) 🧩
  - _Predicts turn boundaries, pauses and backchannels from two audio channels. The author provides inference code and an intermediate checkpoint, with final weights listed as pending._
- **[2025-10]** **Deepgram Flux** - Deepgram Flux STT with integrated turn detection. [![Blog-Link][im-blog]](https://deepgram.com/blog/introducing-flux-conversational-speech-recognition) [![Docs-Link][im-docs]](https://developers.deepgram.com/docs/flux/feature-overview) 🔒
  - _Launched October 1, 2025. The same streaming model transcribes speech and detects turn endings from acoustic and semantic context._
- **[2025-09]** **Smart Turn v3** - Pipecat Smart Turn v3: Semantic End-of-Turn Detection. [![Code-GitHub][im-code]](https://github.com/pipecat-ai/smart-turn) [![HF-Model][im-hf]](https://huggingface.co/pipecat-ai/smart-turn-v3) [![Blog-Link][im-blog]](https://www.daily.co/blog/announcing-smart-turn-v3-with-cpu-inference-in-just-12ms/) 🔓
  - _A Whisper Tiny encoder estimates turn completion from up to eight seconds of audio. A separate VAD detects pauses._
- **[2025-09]** **EasyTurn** - Easy Turn: Integrating Acoustic and Linguistic Modalities for Robust Turn-Taking in Full-Duplex Spoken Dialogue Systems. [![arXiv-2509.23938](https://img.shields.io/badge/arXiv--2509.23938-b31b1b.svg)](https://arxiv.org/abs/2509.23938) [![Code-GitHub][im-code]](https://github.com/ASLP-lab/Easy-Turn) [![HF-Model][im-hf]](https://huggingface.co/ASLP-lab/Easy-Turn) 🔓
  - _Combines acoustic and linguistic cues to distinguish complete and incomplete turns, backchannels and requests to wait._
- **[2025-06]** **NAC Endpointer** - Streaming Endpointer for Spoken Dialogue using Neural Audio Codecs and Label-Delayed Training. [![arXiv-2506.07081](https://img.shields.io/badge/arXiv--2506.07081-b31b1b.svg)](https://arxiv.org/abs/2506.07081) 📄
  - _A streaming endpointer trained with delayed labels on neural audio codec features._
- **[2025-04]** **TEN Turn Detection** - TEN Turn Detection Module. [![Code-GitHub][im-code]](https://github.com/TEN-framework/ten-turn-detection) [![HF-Model][im-hf]](https://huggingface.co/TEN-framework/TEN_Turn_Detection) 🔓
  - _Classifies Chinese or English text as finished, unfinished or an explicit request to wait. Speech input requires transcription first._
- **[2025-03]** **SpeculativeETD** - Speculative End-Turn Detector for Efficient Speech Chatbot Assistant. [![arXiv-2503.23439](https://img.shields.io/badge/arXiv--2503.23439-b31b1b.svg)](https://arxiv.org/abs/2503.23439) 📄
  - _Collaborative on-device/server end-turn detection for duplex pipelines._
- **[2024-12]** **LiveKit Turn Detector** - LiveKit Turn Detector: Semantic Turn-Taking Model. [![Code-GitHub][im-code]](https://github.com/livekit/agents/tree/main/livekit-plugins/livekit-plugins-turn-detector) [![HF-Model][im-hf]](https://huggingface.co/livekit/turn-detector) [![Blog-Link][im-blog]](https://livekit.com/blog/using-a-transformer-to-improve-end-of-turn-detection) [![Docs-Link][im-docs]](https://docs.livekit.io/agents/logic/turns/turn-detector/) 🔓
  - _The open checkpoint predicts turn completion from transcripts. LiveKit deprecated this plugin in favor of a separate audio-based detector._
- **[2024-10]** **Mini-Omni2** - Mini-Omni2: Towards Open-source GPT-4o with Vision, Speech and Duplex Capabilities. [![arXiv-2410.11190](https://img.shields.io/badge/arXiv--2410.11190-b31b1b.svg)](https://arxiv.org/abs/2410.11190) [![Code-GitHub][im-code]](https://github.com/gpt-omni/mini-omni2) [![HF-Model][im-hf]](https://huggingface.co/gpt-omni/mini-omni2) 🔓
  - _Demonstrates interruption by a spoken stop command. This is narrower than general turn-taking under overlapping speech._
- **[2024-01] [IWSDS'24]** **VAP-Realtime** - Real-time and Continuous Turn-taking Prediction Using Voice Activity Projection. [![arXiv-2401.04868](https://img.shields.io/badge/arXiv--2401.04868-b31b1b.svg)](https://arxiv.org/abs/2401.04868) [![Website-Link][im-web]](https://github.com/inokoj/VAP-Realtime/tree/main/asset/vap) [![Code-GitHub][im-code]](https://github.com/inokoj/VAP-Realtime) [![HF-Model][im-hf]](https://huggingface.co/maai-kyoto/vap_en) [![Docs-Link][im-docs]](https://github.com/MaAI-Kyoto/MaAI) 🔓
  - _Continuously predicts who will speak next from two audio channels. The original repository includes checkpoints; the linked English weights are from its successor, MaAI._
- **[2023-05] [Interspeech'23]** **Semantic VAD** - Semantic VAD: Low-Latency Voice Activity Detection for Speech Interaction. [![arXiv-2305.12450](https://img.shields.io/badge/arXiv--2305.12450-b31b1b.svg)](https://arxiv.org/abs/2305.12450) 📄
  - _Low-latency semantic voice activity detection for dialogue agents._
- [⭐️] **[2022-05]** **VAP** - Voice Activity Projection: Self-supervised Learning of Turn-taking Events. [![arXiv-2205.09812](https://img.shields.io/badge/arXiv--2205.09812-b31b1b.svg)](https://arxiv.org/abs/2205.09812) [![Website-Link][im-web]](https://github.com/ErikEkstedt/VAP/tree/main/example/checkpoints) [![Code-GitHub][im-code]](https://github.com/ErikEkstedt/VAP) 🔓
  - _Predicts future voice activity for turn-taking. The authors’ stereo implementation includes trained weights and takes one audio channel per speaker._
- **[2020-10]** **TurnGPT** - TurnGPT: a Transformer-based Language Model for Predicting Turn-taking in Spoken Dialog. [![arXiv-2010.10874](https://img.shields.io/badge/arXiv--2010.10874-b31b1b.svg)](https://arxiv.org/abs/2010.10874) [![Code-GitHub][im-code]](https://github.com/ErikEkstedt/TurnGPT) 🧩
  - _Predicts turn shifts from dialogue text. The repository provides fine-tuning code but does not link a trained TurnGPT checkpoint._

<a id="duplex-alignment"></a>
### 8.2 Interaction Alignment & RL

- **[2026-11]** **Omni-JEV** - Omni-JEV: Text and Dual-Stream Speech Decisions. [![arXiv-2611.13777](https://img.shields.io/badge/arXiv--2611.13777-b31b1b.svg)](https://arxiv.org/abs/2611.13777) 📄
  - _At a segment boundary, user and assistant audio plus playback context determine whether to listen, start, continue, stop or recover. Evaluated as a decision policy, not a speech generator._
- **[2026-11]** **Duopra** - Duopra: From Full-Duplex Conversation to Full-Duplex Agency. [![arXiv-2611.25773](https://img.shields.io/badge/arXiv--2611.25773-b31b1b.svg)](https://arxiv.org/abs/2611.25773) [![Code-GitHub][im-code]](https://github.com/cyChen2003/duopra) [![HF-Model][im-hf]](https://huggingface.co/Chechen123/Duopra) 🧩
  - _One policy decides floor state, spoken words and unvoiced actions each second. Delegation is an optional tool on the same channel. Training code is public; checkpoint access is gated._
- **[2026-10]** **Window Likelihood** - Integrate the Reward, Don't Sample It: Window Likelihood for Interruptions and Backchannels in Full-Duplex Speech Models. [![arXiv-2610.35581](https://img.shields.io/badge/arXiv--2610.35581-b31b1b.svg)](https://arxiv.org/abs/2610.35581) 📄
  - _Computes the probability of stopping within a short window instead of sampling stop decisions. Evaluates missed interruptions and false stops on backchannels separately._
- **[2026-10]** **SteerablePlex** - SteerablePlex: Can We Steer Full-Duplex Models? [![arXiv-2610.12201](https://img.shields.io/badge/arXiv--2610.12201-b31b1b.svg)](https://arxiv.org/abs/2610.12201) 📄
  - _Actor-director harness with online instruction injection and GDPO; introduces SimIF-Bench for simulator instruction following._
- **[2026-10]** **HiPLEX** - HiPLEX: Hierarchical Policy Factorization for Full Duplex Speech Language Models. [![arXiv-2610.07727](https://img.shields.io/badge/arXiv--2610.07727-b31b1b.svg)](https://arxiv.org/abs/2610.07727) 📄
  - _RL factorization into a control policy (when) and a conditional content policy (what), with event-causal timing advantages._
- **[2026-06]** **Multi-Faceted RL** - Multi-Faceted Interactivity Alignment in Full-Duplex Speech Models. [![arXiv-2606.11167](https://img.shields.io/badge/arXiv--2606.11167-b31b1b.svg)](https://arxiv.org/abs/2606.11167) [![Website-Link][im-web]](https://huggingface.co/kyutai/personaplex-rl-seamless) [![HF-Model][im-hf]](https://huggingface.co/kyutai/moshika-rl-seamless) 🧩
  - _Separate rewards for pauses, turn-taking, backchannels and interruptions. Both Moshika and PersonaPlex RL checkpoints require acceptance of access terms._
- **[2026-04]** **WavAlign** - WavAlign: Enhancing Intelligence and Expressiveness in Spoken Dialogue Models via Adaptive Hybrid Post-Training. [![arXiv-2604.14932](https://img.shields.io/badge/arXiv--2604.14932-b31b1b.svg)](https://arxiv.org/abs/2604.14932) 📄
  - _Alignment methods improving intelligence and expressiveness of SDMs._
- **[2026-04]** **DualAxisRM** - Dual-Axis Generative Reward Model Toward Semantic and Turn-taking Robustness in Interactive Spoken Dialogue Models. [![arXiv-2604.14920](https://img.shields.io/badge/arXiv--2604.14920-b31b1b.svg)](https://arxiv.org/abs/2604.14920) 📄
  - _Generative reward model scoring semantics and turn-taking jointly._
- **[2026-04]** **ASPIRin** - ASPIRin: Action Space Projection for Interactivity-Optimized Reinforcement Learning in Full-Duplex Speech Language Models. [![arXiv-2604.10065](https://img.shields.io/badge/arXiv--2604.10065-b31b1b.svg)](https://arxiv.org/abs/2604.10065) 📄
  - _Projects speak/silence actions to optimize duplex interactivity._
- **[2025-10] [COLM'25]** **ORISE** - ORISE: Reinforcement Learning Enhanced Full-Duplex Spoken Dialogue LMs. [![Docs-Link][im-docs]](https://openreview.net/forum?id=QbLbXz8Idp) 📄
  - _Uses automatic evaluation of generated speech as an online reinforcement learning signal for turn-taking, interruptions and backchannels._
- **[2025-06]** **Moshi-Align** - Aligning Spoken Dialogue Models from User Interactions. [![arXiv-2506.21463](https://img.shields.io/badge/arXiv--2506.21463-b31b1b.svg)](https://arxiv.org/abs/2506.21463) 📄
  - _DPO on timing preference pairs to align duplex spoken dialogue models._
- **[2025-05]** **WavReward** - WavReward: Spoken Dialogue Models With Generalist Reward Evaluators. [![arXiv-2505.09558](https://img.shields.io/badge/arXiv--2505.09558-b31b1b.svg)](https://arxiv.org/abs/2505.09558) [![Website-Link][im-web]](https://github.com/jishengpeng/WavReward) 📄
  - _Evaluates spoken responses from audio. The authors’ repository announces a future release but does not provide the evaluator._

<a id="expressive"></a>
### 8.3 Expressive, Empathetic & Persona Control

- **[2026-11]** **EIP** - Embodied Interaction Policy: A Unified Model for Full-Duplex Human-Robot Interaction. [![arXiv-2611.27327](https://img.shields.io/badge/arXiv--2611.27327-b31b1b.svg)](https://arxiv.org/abs/2611.27327) [![Website-Link][im-web]](https://youqiang-gui.github.io/EIP/) [![Code-GitHub][im-code]](https://github.com/Youqiang-Gui/EIP) 🧩
  - _Joint attention couples speech and motion experts to coordinate gestures during listening, speaking and interruptions. Training and offline inference code require external checkpoints._
- **[2026-10]** **JAVIS** - JAVIS: Joint Audio-Visual Interaction and Streaming for Real-Time Conversational Agents. [![arXiv-2610.22499](https://img.shields.io/badge/arXiv--2610.22499-b31b1b.svg)](https://arxiv.org/abs/2610.22499) [![Website-Link][im-web]](https://mm.kaist.ac.kr/projects/JAVIS) 📄
  - _End-to-end streaming framework where a Joint Refined Head feeds dedicated speech and face branches from a shared LLM representation; includes JAVIS-Syn corpus._
- **[2026-10]** **Initiative Vector** - Reference-Guided Turn-Taking Style Transfer for Full-Duplex Spoken Language Models. [![arXiv-2610.20763](https://img.shields.io/badge/arXiv--2610.20763-b31b1b.svg)](https://arxiv.org/abs/2610.20763) [![Website-Link][im-web]](https://elpsykongloo.github.io/initiative-vector/) 📄
  - _Identifies a late-layer initiative vector that steers speech ratio and turn-taking style without retraining._
- **[2026-10]** **EchoChat** - EchoChat: Structured Cognitive Reasoning in Empathetic Spoken Dialogue. [![arXiv-2610.04826](https://img.shields.io/badge/arXiv--2610.04826-b31b1b.svg)](https://arxiv.org/abs/2610.04826) 📄
  - _Structured cognitive reasoning pipeline for empathetic spoken dialogue beyond direct emotion-to-response mapping._
- **[2026-10] [ACM MM 2026]** **EMODE** - EMODE: Dynamic Para-Semantic Experts for Emotion-Aware Speech Language Modeling. [![arXiv-2610.06956](https://img.shields.io/badge/arXiv--2610.06956-b31b1b.svg)](https://arxiv.org/abs/2610.06956) 📄
  - _Dynamic Para-Semantic Experts decompose semantic and paralinguistic pathways; introduces bilingual MEPA benchmark._
- **[2026-10]** **ELLSA 2** - Full-Duplex Interaction with Speech, Expressions and Gestures. [![arXiv-2610.21452](https://img.shields.io/badge/arXiv--2610.21452-b31b1b.svg)](https://arxiv.org/abs/2610.21452) [![Code-GitHub][im-code]](https://github.com/bytedance/SALMONN/tree/ELLSA2) [![HF-Model][im-hf]](https://huggingface.co/tsinghua-ee/ELLSA2) 🔓
  - _End-to-end full-duplex speech with streaming gesture and expression generation; releases standalone generator checkpoints and ELLSA2 branch code._
- **[2026-09]** **SteerDuplex** - SteerDuplex: Steerable Duplex Speech Dialogue Models. [![arXiv-2609.12623](https://img.shields.io/badge/arXiv--2609.12623-b31b1b.svg)](https://arxiv.org/abs/2609.12623) [![Website-Link][im-web]](https://github.com/Utkarsh4430/SteerDuplex) 📄
  - _Controllable Moshi-family duplex model with steered conversational behaviours._
- **[2026-08]** **JoyAI-Talker** - JoyAI-Talker: Full-Duplex Speech Interactive Large Model Built for Empathetic Voice Agents. [![arXiv-2608.01119](https://img.shields.io/badge/arXiv--2608.01119-b31b1b.svg)](https://arxiv.org/abs/2608.01119) [![Website-Link][im-web]](https://research.joyai.com/joyai-talker) 📄
  - _Joy-Duplex uses interaction-state tokens for turn control. The Thinker and Talker handle semantics and expressive speech; this is not the JoyAI-VL-Interaction checkpoint._
- [⭐️] **[2026-02]** **PersonaPlex** - PersonaPlex: Voice and Role Control for Full Duplex Conversational Speech Models. [![arXiv-2602.06053](https://img.shields.io/badge/arXiv--2602.06053-b31b1b.svg)](https://arxiv.org/abs/2602.06053) [![Website-Link][im-web]](https://research.nvidia.com/labs/adlr/personaplex/) [![Code-GitHub][im-code]](https://github.com/NVIDIA/personaplex) [![HF-Model][im-hf]](https://huggingface.co/nvidia/personaplex-7b-v1) 🧩
  - _Moshi-style dual-channel dialogue with text role prompts and audio voice prompts. Code is public; Hugging Face requires sign-in and acceptance of the NVIDIA Open Model License for weights._
- **[2026-01] [ACL Findings'26]** **F-Actor** - F-Actor: Controllable Conversational Behaviour in Full-Duplex Models. [![arXiv-2601.11329](https://img.shields.io/badge/arXiv--2601.11329-b31b1b.svg)](https://arxiv.org/abs/2601.11329) [![Website-Link][im-web]](https://huggingface.co/JSALT2026-Conv-AI-Simulator/f-actor-mimi-behavior-sd) [![Code-GitHub][im-code]](https://github.com/MaikeZuefle/f-actor) [![HF-Model][im-hf]](https://huggingface.co/maikezu/f-actor) [![Docs-Link][im-docs]](https://arxiv.org/abs/2609.29418) 🔓
  - _Instructions control who starts and how often to backchannel or interrupt. The original NanoCodec model is offline; the follow-up replaces it with causal Mimi for streaming._
- **[2025-08]** **OSUM-EChat** - OSUM-EChat: Enhancing End-to-End Empathetic Spoken Chatbot via Understanding-Driven Spoken Dialogue. [![arXiv-2508.09600](https://img.shields.io/badge/arXiv--2508.09600-b31b1b.svg)](https://arxiv.org/abs/2508.09600) [![Code-GitHub][im-code]](https://github.com/ASLP-lab/OSUM/tree/main/OSUM-EChat) [![HF-Model][im-hf]](https://huggingface.co/ASLP-lab/OSUM-EChat) 🔓
  - _Uses paralinguistic cues to shape empathetic replies. Released variants represent these cues with natural language or tags._
- **[2025-07]** **OpenS2S** - OpenS2S: Advancing Fully Open-Source End-to-End Empathetic Large Speech Language Model. [![arXiv-2507.05177](https://img.shields.io/badge/arXiv--2507.05177-b31b1b.svg)](https://arxiv.org/abs/2507.05177) [![Code-GitHub][im-code]](https://github.com/CASIA-LM/OpenS2S) [![HF-Model][im-hf]](https://huggingface.co/CASIA-LM/OpenS2S) [![Data-Link][im-data]](https://huggingface.co/datasets/CASIA-LM/OpenS2S_Datasets) 🔓
  - _A streaming decoder predicts speech tokens from the language model’s hidden states. Waveform synthesis uses the separately distributed GLM-4-Voice decoder._
- **[2025-01] [NeurIPS'25]** **OpenOmni** - OpenOmni: Advancing Open-Source Omnimodal Large Language Models with Progressive Multimodal Alignment and Real-Time Self-Aware Emotional Speech Synthesis. [![arXiv-2501.04561](https://img.shields.io/badge/arXiv--2501.04561-b31b1b.svg)](https://arxiv.org/abs/2501.04561) [![Code-GitHub][im-code]](https://github.com/RainBowLuoCS/OpenOmni) [![HF-Model][im-hf]](https://huggingface.co/Tongyi-ConvAI/OpenOmni) 🔓
  - _Aligns image and speech inputs with a text model for expressive speech synthesis. The release includes Qwen2 weights, modality projectors and an autoregressive speech generator._
- **[2025-01]** **LUCY** - LUCY: Linguistic Understanding and Control Yielding Early Stage of Her. [![arXiv-2501.16327](https://img.shields.io/badge/arXiv--2501.16327-b31b1b.svg)](https://arxiv.org/abs/2501.16327) [![Code-GitHub][im-code]](https://github.com/VITA-MLLM/LUCY) [![HF-Model][im-hf]](https://huggingface.co/VITA-MLLM/LUCY-Audio-Encoder-110kh) [![Data-Link][im-data]](https://huggingface.co/datasets/VITA-MLLM/Emotion_NaturalConv_FunctionCall) 🧩
  - _The paper evaluates emotion control and function calling. The authors link code, training data and an aligned audio encoder, not a full dialogue checkpoint._
- **[2024-09]** **EMOVA** - EMOVA: Empowering Language Models to See, Hear and Speak with Vivid Emotions. [![arXiv-2409.18042](https://img.shields.io/badge/arXiv--2409.18042-b31b1b.svg)](https://arxiv.org/abs/2409.18042) [![Website-Link][im-web]](https://huggingface.co/Emova-ollm/emova_speech_tokenizer_hf) [![Code-GitHub][im-code]](https://github.com/emova-ollm/EMOVA) [![HF-Model][im-hf]](https://huggingface.co/Emova-ollm/emova-qwen-2-5-7b-hf) 🔓
  - _Uses a separate speech tokenizer and style controls for speaker, pitch and emotion in Chinese and English replies._

<a id="simul-s2st"></a>
### 8.4 Simultaneous Speech Translation

- **[2026-12]** **Gemini 4 Live Translate** - Gemini 4 Live Translate for Streaming Speech-to-Speech Translation. [![Website-Link][im-web]](https://ai.google.dev/gemini-api/docs/changelog) [![Docs-Link][im-docs]](https://ai.google.dev/gemini-api/docs/models/gemini-4-live-translate) 🔒
  - _Dedicated live speech translation model released Dec 2. Matches the speaker’s voice by default or uses a preset; distinct from the conversational `gemini-4-live`._
- **[2026-09]** **FAST-CAP** - All In Good Time: Causality-Aware Framework for LLM-Based Simultaneous Speech-to-Speech Translation. [![arXiv-2609.30416](https://img.shields.io/badge/arXiv--2609.30416-b31b1b.svg)](https://arxiv.org/abs/2609.30416) 📄
  - _Causality-aware LLM framework for simultaneous speech translation._
- **[2026-06]** **Gemini 3.5 Live Translate Preview** - Gemini Live Speech Translation Preview. [![Docs-Link][im-docs]](https://ai.google.dev/gemini-api/docs/deprecations) 🔒
  - _Google recommends `gemini-4-live-translate` for `gemini-3.5-live-translate-preview` but has not announced a shutdown date._
- **[2026-05]** **GPT-Realtime-Translate** - OpenAI realtime speech translation SKU. [![Docs-Link][im-docs]](https://developers.openai.com/api/docs/models/gpt-realtime-translate) 🔒
  - _Realtime translation-oriented endpoint; not a general duplex chat model._
- **[2026-02]** **Hibiki-Zero** - Simultaneous Speech-to-Speech Translation Without Aligned Data. [![arXiv-2602.11072](https://img.shields.io/badge/arXiv--2602.11072-b31b1b.svg)](https://arxiv.org/abs/2602.11072) [![Code-GitHub][im-code]](https://github.com/kyutai-labs/hibiki-zero) [![HF-Model][im-hf]](https://huggingface.co/kyutai/hibiki-zero-3b-pytorch-bf16) [![Blog-Link][im-blog]](https://kyutai.org/blog/2026-02-12-hibiki-zero/) 🔓
  - _Translates French, Spanish, Portuguese or German speech into English in real time without requiring word-level alignment during training._
- **[2025-09]** **qwen3-livetranslate** - Qwen3 live speech translation model/API. [![Website-Link][im-web]](https://www.alibabacloud.com/en/notice/detail?id=2345) [![Docs-Link][im-docs]](https://www.alibabacloud.com/help/en/model-studio/model-depreciation) 🔒
  - _`qwen3-livetranslate-flash-realtime` retired on 2026-10-10. `qwen3-livetranslate-flash` and its `-2025-12-01` snapshot are scheduled for shutdown on 2027-03-01._
- **[2025-07]** **StreamUni** - StreamUni: Achieving Streaming Speech Translation with a Unified Large Speech-Language Model. [![arXiv-2507.07803](https://img.shields.io/badge/arXiv--2507.07803-b31b1b.svg)](https://arxiv.org/abs/2507.07803) 📄
  - _Unified model for streaming speech translation across directions._
- **[2025-07]** **Seed LiveInterpret 2.0** - Seed LiveInterpret 2.0: End-to-end Simultaneous Speech-to-speech Translation with Your Voice. [![arXiv-2507.17527](https://img.shields.io/badge/arXiv--2507.17527-b31b1b.svg)](https://arxiv.org/abs/2507.17527) [![Website-Link][im-web]](https://seed.bytedance.com/en/seed_liveinterpret) [![Blog-Link][im-blog]](https://seed.bytedance.com/en/blog/seed-liveinterpret-2-0-released-an-end-to-end-simultaneous-interpretation-model-featuring-ultra-high-accuracy-close-to-human-interpreters-low-latency-of-3-seconds-and-real-time-voice-cloning) 🔒
  - _ByteDance released Chinese–English simultaneous interpretation on Volcano Engine. It continues receiving speech while voicing the translation._
- **[2025-06]** **Apple Live Translation** - Apple Intelligence Live Translation in Phone, FaceTime and Messages. [![Website-Link][im-web]](https://www.apple.com/newsroom/2025/06/apple-intelligence-gets-even-more-powerful-with-new-capabilities-across-apple-devices/) 🔒
  - _Announced June 9, 2025. On-device models speak translations aloud in Phone, show translated captions in FaceTime and translate text in Messages._
- **[2025-04]** **SimulS2S-LLM** - SimulS2S-LLM: Unlocking Simultaneous Inference of Speech LLMs for Speech-to-Speech Translation. [![arXiv-2504.15509](https://img.shields.io/badge/arXiv--2504.15509-b31b1b.svg)](https://arxiv.org/abs/2504.15509) 📄
  - _Adapts speech LLMs for simultaneous speech-to-speech inference._
- **[2025-03]** **InfiniSST** - InfiniSST: Simultaneous Translation of Unbounded Speech with Large Language Model. [![arXiv-2503.02969](https://img.shields.io/badge/arXiv--2503.02969-b31b1b.svg)](https://arxiv.org/abs/2503.02969) 📄
  - _Simultaneous translation for unbounded/long-form speech streams._
- [⭐️] **[2025-02]** **Hibiki** - High-Fidelity Simultaneous Speech-To-Speech Translation. [![arXiv-2502.03382](https://img.shields.io/badge/arXiv--2502.03382-b31b1b.svg)](https://arxiv.org/abs/2502.03382) [![Code-GitHub][im-code]](https://github.com/kyutai-labs/hibiki) [![HF-Model][im-hf]](https://huggingface.co/kyutai/hibiki-2b-pytorch-bf16) [![Blog-Link][im-blog]](https://kyutai.org/blog/2025-02-10-hibiki/) 🔓
  - _Processes French speech while generating English speech and matching text in parallel streams._
- **[2024-07]** **CLASI** - Towards Achieving Human Parity on End-to-end Simultaneous Speech Translation via LLM Agent. [![arXiv-2407.21646](https://img.shields.io/badge/arXiv--2407.21646-b31b1b.svg)](https://arxiv.org/abs/2407.21646) 📄
  - _End-to-end simultaneous speech translation aiming at human parity._
- **[2024-06] [ACL'24]** **StreamSpeech** - StreamSpeech: Simultaneous Speech-to-Speech Translation with Multi-task Learning. [![arXiv-2406.03049](https://img.shields.io/badge/arXiv--2406.03049-b31b1b.svg)](https://arxiv.org/abs/2406.03049) [![Code-GitHub][im-code]](https://github.com/ictnlp/StreamSpeech) [![HF-Model][im-hf]](https://huggingface.co/ICTNLP/StreamSpeech_Models) 🔓
  - _Combines streaming recognition with speech-to-text and speech-to-speech translation. Offline and simultaneous checkpoints cover French, German and Spanish into English._
- **[2023-12]** **SeamlessStreaming** - Seamless: Multilingual Expressive and Streaming Speech Translation. [![arXiv-2312.05187](https://img.shields.io/badge/arXiv--2312.05187-b31b1b.svg)](https://arxiv.org/abs/2312.05187) [![Code-GitHub][im-code]](https://github.com/facebookresearch/seamless_communication/tree/main/src/seamless_communication/cli/streaming) [![HF-Model][im-hf]](https://huggingface.co/facebook/seamless-streaming) [![Docs-Link][im-docs]](https://github.com/facebookresearch/seamless_communication/tree/main/docs/streaming) 🔓
  - _The public streaming checkpoints translate speech into text in 96 languages or speech in 36. The separate expressive mode requires a gated vocoder._

<a id="multiparty"></a>
### 8.5 Multi-Party Interaction

- **[2026-12]** **MOSS-Live 1.1** - MOSS-Live 1.1 with Proactive Vision and Asynchronous Tasks. [![Website-Link][im-web]](https://www.moss.cn/en/models/moss-live) [![Blog-Link][im-blog]](https://www.moss.cn/blog/moss-live-1-1-upgrade-outperforms-gpt-doubao-interaction) [![Docs-Link][im-docs]](https://platform.moss.cn/docs/models/moss-live-1.1) 🔒
  - _Dec 14 update: selects when to join a group conversation, watches for visual cues and delegates longer tasks. Video requires WebSocket; WebRTC is audio-only. The 1.0 ID now routes to 1.1._
- **[2026-12]** **Duplex-Text-2** - Streaming Text Dialogue with Inline Reasoning and Asynchronous Tools. [![HF-Model][im-hf]](https://huggingface.co/Trelis/Duplex-text-2) 🔓
  - _An 80 ms text clock interleaves speaker-tagged input, silent reasoning chunks and asynchronous tool results. Spoken deployment still requires streaming ASR and TTS._
- **[2026-11]** **EMIP** - EMIP: Embodied Multi-Party Interaction Platform. [![arXiv-2611.29333](https://img.shields.io/badge/arXiv--2611.29333-b31b1b.svg)](https://arxiv.org/abs/2611.29333) [![Code-GitHub][im-code]](https://github.com/AI-Humans-Lab/EMIP-Embodied-Multi-Party-Interaction-Platform) 🧩
  - _Shared virtual environment for humans and agents to talk and act concurrently. MCP interfaces expose observations, actions and audio I/O; this is a platform, not a robot checkpoint._
- **[2026-10]** **SmoothConv / DuplexConv** - SmoothConv and DuplexConv: Complementary Mandarin Multi-Party Conversational Speech Corpora for Speech Interaction. [![arXiv-2610.11150](https://img.shields.io/badge/arXiv--2610.11150-b31b1b.svg)](https://arxiv.org/abs/2610.11150) [![Code-GitHub][im-code]](https://github.com/qualialabsAI/SmoothConv-DuplexConv) [![HF-Dataset][im-dataset]](https://huggingface.co/datasets/qualialabsAI/DuplexConv) [![Data-Link][im-data]](https://huggingface.co/datasets/qualialabsAI/SmoothConv) 🧩
  - _Synchronized tracks for two to four Mandarin speakers. SmoothConv has 100 hours of human-verified annotations for evaluation; DuplexConv has 2,000 hours of automatically annotated speech for training._
- **[2026-10]** **Jarvis (Multi-Party)** - Jarvis: A Proactive Speech Agent for Multi-Party Conversations. [![arXiv-2610.07506](https://img.shields.io/badge/arXiv--2610.07506-b31b1b.svg)](https://arxiv.org/abs/2610.07506) 📄
  - _Document-grounded proactive multi-party speech agent that intervenes on epistemic breakdowns; distinct from the Amphion dual-system Jarvis harness._
- **[2026-09]** **MultiTalk** - MultiTalk: Scaling Full-Duplex Speech Models to Long, Multi-Party, Bilingual Conversation. [![arXiv-2609.36903](https://img.shields.io/badge/arXiv--2609.36903-b31b1b.svg)](https://arxiv.org/abs/2609.36903) 📄
  - _Scales full-duplex speech models to long multi-party conversations._
- **[2025-07]** **Triadic VAP** - Triadic Multi-party Voice Activity Projection for Turn-taking in Spoken Dialogue Systems. [![arXiv-2507.07518](https://img.shields.io/badge/arXiv--2507.07518-b31b1b.svg)](https://arxiv.org/abs/2507.07518) 📄
  - _Extends VAP to triadic/multi-party turn-taking prediction._
- **[2025-05]** **DualTalk** - DualTalk: Dual-Speaker Interaction for 3D Talking Head Conversations. [![arXiv-2505.18096](https://img.shields.io/badge/arXiv--2505.18096-b31b1b.svg)](https://arxiv.org/abs/2505.18096) 📄
  - _Dual-speaker avatar interaction modeling overlapping conversational behaviour._

<a id="low-latency"></a>
### 8.6 Low-Latency Decoding & Systems

- **[2026-12]** **Skydive-Neo** - Skydive-Neo: An Open-Source Native Full-Duplex Voice Computer-Use Agent. [![arXiv-2612.36607](https://img.shields.io/badge/arXiv--2612.36607-b31b1b.svg)](https://arxiv.org/abs/2612.36607) 📄
  - _A causal audio adapter connects speech and GUI observations to a frozen VLM for action decoding. The paper reports synthesized-voice OSWorld trials; public code and weights could not be verified._
- **[2026-11]** **Speculative Listening** - Decode Before You Hear: Speculative Listening for Chunk-Interleaved Full-Duplex Speech Language Models. [![arXiv-2611.06982](https://img.shields.io/badge/arXiv--2611.06982-b31b1b.svg)](https://arxiv.org/abs/2611.06982) 📄
  - _Drafts the next chunk under an assumed silent input during idle compute, then verifies against incoming audio. TickTock-Bench separates speech and tool-call decoding delays._
- **[2026-11]** **ReFrame** - ReFrame: Silence-Aware Compute Reclamation for Full-Duplex Speech Models. [![arXiv-2611.01835](https://img.shields.io/badge/arXiv--2611.01835-b31b1b.svg)](https://arxiv.org/abs/2611.01835) 📄
  - _Speculates across mutual silence and stable listening frames. The runtime spends recovered GPU time on resumable retrieval and language-model workers and injects timely results._
- **[2026-10]** **Heard Enough to Act** - Heard Enough to Act: Early Tool Calling in Spoken Dialogue Systems. [![arXiv-2610.34653](https://img.shields.io/badge/arXiv--2610.34653-b31b1b.svg)](https://arxiv.org/abs/2610.34653) 📄
  - _Synthetic dialogues label the earliest audio prefix that identifies a tool and all required arguments. A chunk-level policy marks readiness for a downstream call formatter._
- **[2026-10]** **Diffuplex** - Full-duplex Spoken Language Modeling with Discrete Diffusion. [![arXiv-2610.17780](https://img.shields.io/badge/arXiv--2610.17780-b31b1b.svg)](https://arxiv.org/abs/2610.17780) [![Website-Link][im-web]](https://cchen1436.github.io/diffuplex-website) 📄
  - _AR interaction policy plus parallel discrete diffusion for response content; distinct from University of Seoul DiffuPlex (rolling masked diffusion)._
- **[2026-10]** **DiffuPlex** - DiffuPlex: Accelerating Full-Duplex Spoken Dialog Models via Rolling Masked Diffusion. [![arXiv-2610.12214](https://img.shields.io/badge/arXiv--2610.12214-b31b1b.svg)](https://arxiv.org/abs/2610.12214) [![Website-Link][im-web]](https://diffuplex.github.io/) 📄
  - _Rolling masked diffusion predicts multiple future user/assistant frames per backbone wake; distinct from NVIDIA Diffuplex (discrete diffusion)._
- **[2026-06] [Interspeech'26]** **Endpoint Anticipation** - Endpoint Anticipation for Low-Latency Spoken Dialogue. [![arXiv-2606.13450](https://img.shields.io/badge/arXiv--2606.13450-b31b1b.svg)](https://arxiv.org/abs/2606.13450) [![Code-GitHub][im-code]](https://github.com/bloodraven66/EndpointAnticipation) [![HF-Model][im-hf]](https://huggingface.co/viks66/endpoint-anticipation) 🔓
  - _Predicts a likely turn end so the backend can draft early. Playback waits for a confirmed endpoint._
- **[2026-05] [ICML'26]** **ProactiveLLM** - ProactiveLLM: Learning Active Interaction for Streaming Large Language Models. [![arXiv-2606.00523](https://img.shields.io/badge/arXiv--2606.00523-b31b1b.svg)](https://arxiv.org/abs/2606.00523) [![Website-Link][im-web]](https://icml.cc/virtual/2026/poster/61196) 📄
  - _Decides whether to read more input or begin writing from a partial stream. This is a scheduling policy, not evidence of an independent reasoning stream._
- **[2025-09]** **Kyutai DSM** - Streaming Sequence-to-Sequence Learning with Delayed Streams Modeling. [![arXiv-2509.08753](https://img.shields.io/badge/arXiv--2509.08753-b31b1b.svg)](https://arxiv.org/abs/2509.08753) [![Website-Link][im-web]](https://huggingface.co/kyutai/tts-1.6b-en_fr) [![Code-GitHub][im-code]](https://github.com/kyutai-labs/delayed-streams-modeling) [![HF-Model][im-hf]](https://huggingface.co/kyutai/stt-1b-en_fr) 🔓
  - _Delays the output stream relative to the input. Kyutai releases separate streaming speech recognition and synthesis checkpoints, not a dialogue model._
- **[2025-06]** **Stream-Omni** - Stream-Omni: Simultaneous Multimodal Interactions with Large Language-Vision-Speech Model. [![arXiv-2506.13642](https://img.shields.io/badge/arXiv--2506.13642-b31b1b.svg)](https://arxiv.org/abs/2506.13642) [![Code-GitHub][im-code]](https://github.com/ictnlp/Stream-Omni) [![HF-Model][im-hf]](https://huggingface.co/ICTNLP/stream-omni-8b) 🔓
  - _Shows the input transcript and response text during speech interaction. These intermediate outputs are distinct from listening while speaking._
- **[2025-06]** **PredGen** - PredGen: Accelerated Inference of Large Language Models through Input-Time Speculation for Real-Time Speech Interaction. [![arXiv-2506.15556](https://img.shields.io/badge/arXiv--2506.15556-b31b1b.svg)](https://arxiv.org/abs/2506.15556) [![Code-GitHub][im-code]](https://github.com/jacklishufan/PredGen) 🧩
  - _Speculates during incremental input to reduce decoding latency. The study simulates streaming input rather than evaluating a complete duplex speech system._
- **[2025-05]** **VITA-Audio** - VITA-Audio: Fast Interleaved Cross-Modal Token Generation for Efficient Large Speech-Language Model. [![arXiv-2505.03739](https://img.shields.io/badge/arXiv--2505.03739-b31b1b.svg)](https://arxiv.org/abs/2505.03739) [![Code-GitHub][im-code]](https://github.com/VITA-MLLM/VITA-Audio) [![HF-Model][im-hf]](https://huggingface.co/VITA-MLLM/VITA-Audio-Boost) 🔓
  - _Interleaved cross-modal tokens for fast streaming speech responses._
- **[2025-04] [EMNLP'25]** **VocalNet** - VocalNet: Speech LLM with Multi-Token Prediction for Faster and High-Quality Generation. [![arXiv-2504.04060](https://img.shields.io/badge/arXiv--2504.04060-b31b1b.svg)](https://arxiv.org/abs/2504.04060) [![Code-GitHub][im-code]](https://github.com/SJTU-OmniAgent/VocalNet) [![HF-Model][im-hf]](https://huggingface.co/VocalNet/VocalNet-8B) 🔓
  - _The speech decoder predicts multiple speech tokens per inference step to accelerate response generation._
- **[2024-10]** **IntrinsicVoice** - IntrinsicVoice: Empowering LLMs with Intrinsic Real-time Voice Interaction Abilities. [![arXiv-2410.08035](https://img.shields.io/badge/arXiv--2410.08035-b31b1b.svg)](https://arxiv.org/abs/2410.08035) 📄
  - _GroupFormer predicts grouped speech units to reduce decoding time. Latency is measured after the user utterance ends, not during overlapping speech._

<a id="industry"></a>
## 🏢 Industry Landscape

Closed APIs, product demos, and open-weight releases by vendor (as of 2026-12-25). A deprecation notice is not a shutdown; check the exact model ID and date.

<a id="industry-openai"></a>
### OpenAI

- **[2026-12]** **Skydive** - OpenAI Skydive for Real-Time Desktop Control. [![Blog-Link][im-blog]](https://openai.com/index/meet-skydive/) [![Docs-Link][im-docs]](https://help.openai.com/en/articles/20001745-using-skydive-on-mac-and-windows) 🔒
  - _Can act before the user finishes speaking and follow corrections during execution. The documented feedback is on-screen text and annotations. This demonstrates concurrent listening and acting, not simultaneous listening and speaking._
- [⭐️] **[2026-12]** **GPT-Live-1.2** - OpenAI GPT-Live-1.2 with Live Video Input and Audio-Aware Delegation. [![Website-Link][im-web]](https://developers.openai.com/api/docs/guides/live-delegation) [![Blog-Link][im-blog]](https://developers.openai.com/api/docs/changelog) [![Docs-Link][im-docs]](https://developers.openai.com/api/docs/models/gpt-live-1.2) 🔒
  - _Adds WebRTC video and startup-only `speech_eagerness`. With `include_input_audio` enabled at session creation, Responses delegation sends the transcript plus up to the final 15 seconds of available caller audio from the latest turn. Off by default._
- [⭐️] **[2026-10]** **GPT-Live-1.1** - OpenAI GPT-Live-1.1 and GPT-Live-1.1 Quip. [![Website-Link][im-web]](https://deploymentsafety.openai.com/gpt-live-1-1) [![Blog-Link][im-blog]](https://developers.openai.com/api/docs/changelog) [![Docs-Link][im-docs]](https://developers.openai.com/api/docs/models/gpt-live-1.1) 🔒
  - _October product rollout; `gpt-live-1.1` reached the API on 2026-11-19 with improved multilingual transcription and accent consistency. WebRTC standby pauses inference until speech resumes._
- [⭐️] **[2026-07]** **gpt-realtime-2.1** - OpenAI GPT Realtime 2.1 / 2.1 mini. [![Website-Link][im-web]](https://developers.openai.com/api/docs/changelog) [![Docs-Link][im-docs]](https://developers.openai.com/api/docs/models/gpt-realtime-2.1) 🔒
  - _Released July 6 on `/v1/realtime` with configurable reasoning and tool use. This is a separate API from delegated GPT-Live sessions._
- **[2026-07]** **GPT-Live-1 mini** - OpenAI GPT-Live-1 mini for ChatGPT Voice. [![Blog-Link][im-blog]](https://openai.com/index/introducing-gpt-live/) [![Docs-Link][im-docs]](https://deploymentsafety.openai.com/gpt-live-1-1) 🔒
  - _July ChatGPT Voice model succeeded by GPT-Live-1.1 Quip. These are product names, not documented Live API model IDs._
- [⭐️] **[2026-07]** **GPT-Live-1** - GPT-Live 1: Native Full-Duplex Voice with Backend Delegation. [![Website-Link][im-web]](https://developers.openai.com/api/docs/deprecations) [![Blog-Link][im-blog]](https://developers.openai.com/api/docs/changelog) [![Docs-Link][im-docs]](https://developers.openai.com/api/docs/models/gpt-live-1) 🔒
  - _Audio/text front-end with Responses or client delegation. API GA 2026-09-10; `gpt-live-1` was deprecated on 2026-12-01 with shutdown scheduled for 2027-06-01._
- **[2026-05]** **GPT-Realtime-2** - GPT Realtime 2 series update. [![Website-Link][im-web]](https://developers.openai.com/api/docs/deprecations) [![Docs-Link][im-docs]](https://developers.openai.com/api/docs/models/gpt-realtime-2) 🔒
  - _Configurable speech-to-speech reasoning. `gpt-realtime-2` was deprecated on 2026-12-01; shutdown is scheduled for 2027-06-01, with `gpt-realtime-2.1` recommended._
- **[2026-05]** **GPT-Realtime-Translate** - OpenAI realtime speech translation SKU. [![Docs-Link][im-docs]](https://developers.openai.com/api/docs/models/gpt-realtime-translate) 🔒
  - _Realtime translation-oriented endpoint; not a general duplex chat model._
- **[2026-02]** **GPT Audio 1.5** - OpenAI GPT Audio 1.5 family. [![Docs-Link][im-docs]](https://developers.openai.com/api/docs/models/gpt-audio-1.5) 🔒
  - _Audio QA/generation via Chat Completions — not full-duplex Live/Realtime._
- **[2025-08]** **gpt-realtime** - gpt-realtime GA / model family notes. [![Website-Link][im-web]](https://developers.openai.com/api/docs/deprecations) [![Docs-Link][im-docs]](https://developers.openai.com/api/docs/models/gpt-realtime) 🔒
  - _`gpt-realtime` and `gpt-realtime-mini` were deprecated on 2026-07-20. Shutdown is scheduled for 2027-01-20; the recommended replacements are the respective 2.1 models._
- **[2024-09]** **Advanced Voice Mode** - ChatGPT Advanced Voice Mode with GPT-4o. [![Blog-Link][im-blog]](https://openai.com/index/introducing-gpt-live/) [![Docs-Link][im-docs]](https://help.openai.com/en/articles/9624314-model-release-notes) 🔒
  - _Advanced Voice used GPT-4o’s native audio in discrete turns. It differed from both the original three-model voice pipeline and the full-duplex GPT-Live introduced in 2026._

<a id="industry-google"></a>
### Google DeepMind

- [⭐️] **[2026-12]** **Gemini Live Duplex 1** - Gemini Live Duplex 1 for Full-Duplex Audio and Video. [![Website-Link][im-web]](https://ai.google.dev/gemini-api/docs/changelog) [![Blog-Link][im-blog]](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-live-duplex-1/) [![Docs-Link][im-docs]](https://ai.google.dev/gemini-api/docs/live-api/duplex) 🔒
  - _Live Interactions API only (`v1beta`). Processes 200 ms audio frames and 1 FPS video while speaking; a bundled background model reasons and calls tools. Not the turn-based `gemini-live-1`._
- **[2026-12]** **Gemini Live 1** - Gemini Live 1 for Turn-Based Realtime Audio and Video. [![Website-Link][im-web]](https://ai.google.dev/gemini-api/docs/models/gemini-live-1) [![Blog-Link][im-blog]](https://ai.google.dev/gemini-api/docs/changelog) [![Docs-Link][im-docs]](https://ai.google.dev/gemini-api/docs/live-api) 🔒
  - _GA Dec 16 on Live Interactions and BidiGenerateContent. VAD with barge-in, proactive video and background reasoning with spoken progress updates; conversation still uses discrete turns._
- **[2026-12]** **Gemini 4 Live Translate** - Gemini 4 Live Translate for Streaming Speech-to-Speech Translation. [![Website-Link][im-web]](https://ai.google.dev/gemini-api/docs/changelog) [![Docs-Link][im-docs]](https://ai.google.dev/gemini-api/docs/models/gemini-4-live-translate) 🔒
  - _Dedicated live speech translation model released Dec 2. Matches the speaker’s voice by default or uses a preset; distinct from the conversational `gemini-4-live`._
- **[2026-12]** **Gemini 4 Live** - Gemini 4 Live with Background Reasoning and Proactive Video. [![Website-Link][im-web]](https://ai.google.dev/gemini-api/docs/changelog) [![Docs-Link][im-docs]](https://ai.google.dev/gemini-api/docs/models/gemini-4-live) 🔒
  - _Dec 2 release: one endpoint for fast replies or background reasoning with asynchronous tools. Proactive Video can trigger speech on camera or screen changes._
- **[2026-09]** **Gemini 3.8 Live** - Introducing Gemini 3.8 Live and 3.8 Live Extended Thinking. [![Blog-Link][im-blog]](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-3-8-live-gemini-3-8-live-extended-thinking/) [![Docs-Link][im-docs]](https://ai.google.dev/gemini-api/docs/models/gemini-3.8-live) 🔒
  - _Two models reached general availability. Both support asynchronous tool calls; the Extended Thinking variant adds configurable reasoning levels._
- [⭐️] **[2026-09]** **Gemini 3.8 Live Extended Thinking** - Gemini 3.8 Live with Extended Thinking. [![Website-Link][im-web]](https://ai.google.dev/gemini-api/docs/changelog) [![Docs-Link][im-docs]](https://ai.google.dev/gemini-api/docs/live-api/tools) 🔒
  - _Google launched `gemini-3.8-live-extended-thinking` separately from `gemini-3.8-live` on September 15, 2026. It can speak while reasoning and supports only asynchronous function calls. March’s `gemini-3.1-flash-live-preview` supports only synchronous calls._
- **[2026-06]** **Gemini 3.5 Live Translate Preview** - Gemini Live Speech Translation Preview. [![Docs-Link][im-docs]](https://ai.google.dev/gemini-api/docs/deprecations) 🔒
  - _Google recommends `gemini-4-live-translate` for `gemini-3.5-live-translate-preview` but has not announced a shutdown date._
- **[2026-03]** **Gemini 3.1 Flash Live** - Build real-time conversational agents with Gemini 3.1 Flash Live. [![Blog-Link][im-blog]](https://blog.google/innovation-and-ai/technology/developers-tools/build-with-gemini-3-1-flash-live/) [![Docs-Link][im-docs]](https://ai.google.dev/gemini-api/docs/models/gemini-3.1-flash-live-preview) 🔒
  - _Google announced `gemini-3.1-flash-live-preview` for real-time voice and vision agents. This preview supports synchronous function calls only._
- **[2025-05]** **Gemini 2.5 Flash Native Audio** - Gemini 2.5 Flash Native Audio in the Live API. [![Website-Link][im-web]](https://ai.google.dev/gemini-api/docs/deprecations) [![Blog-Link][im-blog]](https://developers.googleblog.com/en/google-io-2025-developer-keynote-recap/) [![Docs-Link][im-docs]](https://ai.google.dev/gemini-api/docs/changelog) 🔒
  - _First native-audio preview on 2025-05-20. Google lists 2027-03-31 as the earliest shutdown for `gemini-2.5-flash-native-audio-preview-12-2025` and recommends `gemini-live-1`. This is not a confirmed shutdown day._

<a id="industry-alibaba"></a>
### Alibaba / Qwen

- [⭐️] **[2026-11]** **Qwen-Audio-3.1-Live** - Qwen-Audio-3.1-Live with Interleaved Speech States and Asynchronous Delegation. [![Website-Link][im-web]](https://help.aliyun.com/zh/model-studio/qwen-audio-live) [![Blog-Link][im-blog]](https://qwenaudio.github.io/blog/qwen-audio-3-1-live/) [![Docs-Link][im-docs]](https://www.alibabacloud.com/help/en/model-studio/qwen-audio-live-client-events) 🔒
  - _`qwen-audio-3.1-live` is the service. Its duplex front-end interleaves audio and assistant state (`session.model=qwen-audio-4.0-realtime-preview`, `turn_detection.type=duplex`). Client apps return updates by `delegation_id`; Responses mode manages delivery on the server._
- **[2026-09]** **Qwen3.8-Omni-Flash-Realtime** - Qwen3.8-Omni: Towards Native Omni-Modal Agents. [![arXiv-2609.25611](https://img.shields.io/badge/arXiv--2609.25611-b31b1b.svg)](https://arxiv.org/abs/2609.25611) [![Code-GitHub][im-code]](https://github.com/QwenLM/Qwen-Live-Harness) [![Docs-Link][im-docs]](https://www.alibabacloud.com/help/en/model-studio/qwen3-8-omni-flash-realtime) 🔒
  - _Streams audio and image frames, supports interruption and function or MCP tools, and returns audio and text. The standard `qwen3.8-omni-flash` endpoint outputs text only._
- [⭐️] **[2026-09]** **Qwen-Audio-3.1-Realtime** - Qwen-Audio-3.1-Realtime: Towards Reliable Agentic Voice Interaction. [![arXiv-2609.25176](https://img.shields.io/badge/arXiv--2609.25176-b31b1b.svg)](https://arxiv.org/abs/2609.25176) [![Website-Link][im-web]](https://qwenaudio.github.io/qwen-audio-3.1-realtime/) [![Blog-Link][im-blog]](https://qwenaudio.github.io/blog/qwen-audio-3-1-realtime/) [![Docs-Link][im-docs]](https://www.alibabacloud.com/help/en/model-studio/qwen-audio-3-1-realtime-flash) 🔒
  - _Plus and Flash (added 2026-10-27) separate turn control from reply generation. The report's persistent-task harness uses a 3.0 front-end; see 3.1 Live for integrated delegation._
- **[2026-07]** **Qwen-Audio 3.0** - Qwen-Audio 3.0 Realtime Plus / Flash. [![Docs-Link][im-docs]](https://www.alibabacloud.com/help/en/model-studio/qwen-audio-realtime-model-access) 🔒
  - _Prior realtime audio series with function calling and search._
- **[2026-03]** **Qwen3.5-Omni-Plus-Realtime** - Qwen3.5 Omni Plus Realtime API. [![Code-GitHub][im-code]](https://github.com/QwenAudio/qwen-audio-agent) [![Docs-Link][im-docs]](https://www.alibabacloud.com/help/en/model-studio/qwen3-5-omni-plus-realtime) 🔒
  - _Plus-tier realtime omni API; distinct from open-weight Omni checkpoints._
- **[2025-09]** **qwen3-livetranslate** - Qwen3 live speech translation model/API. [![Website-Link][im-web]](https://www.alibabacloud.com/en/notice/detail?id=2345) [![Docs-Link][im-docs]](https://www.alibabacloud.com/help/en/model-studio/model-depreciation) 🔒
  - _`qwen3-livetranslate-flash-realtime` retired on 2026-10-10. `qwen3-livetranslate-flash` and its `-2025-12-01` snapshot are scheduled for shutdown on 2027-03-01._
- **[2025-09]** **Qwen3-Omni-Flash / Realtime** - Qwen3-Omni-Flash and Realtime Cloud APIs. [![Website-Link][im-web]](https://www.alibabacloud.com/en/notice/detail?id=2345) [![Docs-Link][im-docs]](https://www.alibabacloud.com/help/en/model-studio/qwen-omni) 🔒
  - _Scheduled for retirement on 2027-03-01: `qwen3-omni-flash` and the `qwen3-omni-flash-realtime-2025-09-15` snapshot. The notice does not retire all Realtime versions or the public 30B-A3B checkpoint._
- [⭐️] **[2025-09]** **Qwen3-Omni** - Qwen3-Omni Technical Report. [![arXiv-2509.17765](https://img.shields.io/badge/arXiv--2509.17765-b31b1b.svg)](https://arxiv.org/abs/2509.17765) [![Code-GitHub][im-code]](https://github.com/QwenLM/Qwen3-Omni) [![HF-Model][im-hf]](https://huggingface.co/Qwen/Qwen3-Omni-30B-A3B-Instruct) [![Docs-Link][im-docs]](https://github.com/QwenLM/Qwen3-Omni/blob/main/cookbooks/audio_function_call.ipynb) 🔓
  - _The Instruct model streams text and speech. The audio function-calling example produces structured calls for an application to execute._

<a id="industry-bytedance"></a>
### ByteDance / Seed

- [⭐️] **[2026-08]** **SeedRealtime / Doubao-Seed-Realtime-1.0** - SeedRealtime: An Audio-Visual Full-Duplex LLM. [![Website-Link][im-web]](https://docs.volcengine.com/docs/doubao-voice/product-dynamics-1?lang=zh) [![Blog-Link][im-blog]](https://seed.bytedance.com/en/seedrealtime) [![Docs-Link][im-docs]](https://docs.volcengine.com/docs/doubao-voice/seedrealtime?lang=zh) 🔒
  - _Announced Aug 5; listed by Volcengine in November. `session.model=1.3.0.0` adds camera or screen frames (up to 2 FPS) to duplex speech for visual triggers and tool use._
- [⭐️] **[2026-04]** **Seeduplex** - Doubao Seeduplex: Native Full-Duplex Speech Interaction Model. [![Blog-Link][im-blog]](https://research.doubao.com/en/seeduplex) 🔒
  - _ByteDance native full-duplex speech model for continuous bidirectional talk._
- **[2025-12]** **Doubao O2.0** - Doubao O2.0 omni / voice product line. [![Website-Link][im-web]](https://docs.volcengine.com/docs/doubao-voice/end-to-endreal-time-speech-large-model-api-access-document?lang=zh) [![Docs-Link][im-docs]](https://docs.volcengine.com/docs/real-time-communication/integrate-end-to-end-real-time-speech-llm?lang=zh) 🔒
  - _The December 17, 2025 API update introduced O2.0 (`1.2.1.1`) and SC2.0 (`2.2.0.0`). The legacy RTC integration does not support visual input._
- **[2025-07]** **Seed LiveInterpret 2.0** - Seed LiveInterpret 2.0: End-to-end Simultaneous Speech-to-speech Translation with Your Voice. [![arXiv-2507.17527](https://img.shields.io/badge/arXiv--2507.17527-b31b1b.svg)](https://arxiv.org/abs/2507.17527) [![Website-Link][im-web]](https://seed.bytedance.com/en/seed_liveinterpret) [![Blog-Link][im-blog]](https://seed.bytedance.com/en/blog/seed-liveinterpret-2-0-released-an-end-to-end-simultaneous-interpretation-model-featuring-ultra-high-accuracy-close-to-human-interpreters-low-latency-of-3-seconds-and-real-time-voice-cloning) 🔒
  - _ByteDance released Chinese–English simultaneous interpretation on Volcano Engine. It continues receiving speech while voicing the translation._
- **[2025-01]** **Seed Realtime Voice 2025** - Seed realtime voice model (2025). [![Website-Link][im-web]](https://seed.bytedance.com/en/realtime_voice) 🔒
  - _2025 official realtime voice lineage before Seeduplex research post._

<a id="industry-others"></a>
### Other Vendors

- **[2026-12]** **Muse Realtime Voice** - Meta Muse Realtime Voice with Client or Server Delegation. [![Blog-Link][im-blog]](https://dev.meta.ai/resources/blog/introducing-muse-realtime-voice) [![Docs-Link][im-docs]](https://dev.meta.ai/docs/muse-realtime-voice) 🔒
  - _`muse-realtime-voice-1.0` uses discrete speech turns. Optional delegation lets the conversation continue while a client agent or server-side Muse model works in the background._
- [⭐️] **[2026-12]** **MiniCPM-o 5.5** - MiniCPM-o 5.5 Full-Duplex Omni Agent with OmniAgent-Flow. [![Website-Link][im-web]](https://github.com/OpenBMB/MiniCPM-o) [![Docs-Link][im-docs]](https://platform.modelbest.cn/console/docs/api/o5_5) 🔒
  - _OmniAgent-Flow interleaves speech, reasoning and tool calls across time slices. Set `fc_duplex: true` for tools and external events. The Dec 23 release is an API; CPM-o Desktop is a separate open runtime._
- **[2026-12]** **MOSS-Live 1.1** - MOSS-Live 1.1 with Proactive Vision and Asynchronous Tasks. [![Website-Link][im-web]](https://www.moss.cn/en/models/moss-live) [![Blog-Link][im-blog]](https://www.moss.cn/blog/moss-live-1-1-upgrade-outperforms-gpt-doubao-interaction) [![Docs-Link][im-docs]](https://platform.moss.cn/docs/models/moss-live-1.1) 🔒
  - _Dec 14 update: selects when to join a group conversation, watches for visual cues and delegates longer tasks. Video requires WebSocket; WebRTC is audio-only. The 1.0 ID now routes to 1.1._
- [⭐️] **[2026-12]** **Inkling Interaction** - Thinking Machines Lab Inkling Interaction. [![Blog-Link][im-blog]](https://thinkingmachines.ai/news/inkling-interaction/) 🔒
  - _Each 200 ms micro-turn can fork parallel decoding branches that call tools or manage multiple backend sessions. Results merge into the live stream. US playground and limited partner API preview._
- **[2026-12]** **Higgs Realtime 1.5** - Boson Higgs Realtime 1.5 with Asynchronous Tools and Visual Input. [![Blog-Link][im-blog]](https://www.boson.ai/blog/higgs-realtime-1-5) [![Docs-Link][im-docs]](https://docs.boson.ai/models/higgs-realtime/overview) 🔒
  - _Dec 3 API update: adaptive reasoning behind a spoken reply, streamed camera frames and cancellable background calls. Canceling a pending request cannot undo a completed tool action._
- **[2026-12]** **HY Realtime** - Tencent Hunyuan End-to-End Voice Interaction via TRTC. [![Website-Link][im-web]](https://cloud.tencent.com/document/product/647/142547) [![Docs-Link][im-docs]](https://cloud.tencent.com/document/product/647/140385) 🔒
  - _Dec 21 TRTC documentation: `trtc-hy` supports semantic turn detection, reply preparation during input, search and function calls. The application supplies the MCP service; no video in this S2S mode._
- **[2026-12]** **Fish Audio Realtime1-Mini** - Realtime1-Mini Audio Reasoning and Tool Calling with Streaming Turn Detection. [![Code-GitHub][im-code]](https://github.com/fishaudio/fish-realtime) [![HF-Model][im-hf]](https://huggingface.co/fishaudio/realtime1-mini-thinker) [![Blog-Link][im-blog]](https://fish.audio/blog/fish-audio-realtime1-mini/) 🔓
  - _The open Thinker reads audio directly and emits text or tool calls. Self-hosting pairs it with ATD and streaming TTS; the hosted speech system uses the separate Live 3 model._
- **[2026-11]** **Resia Fullplex-1 / 1.1** - Resia Fullplex Voice Sessions with Asynchronous Delegation. [![Blog-Link][im-blog]](https://www.resia.ai/blog/fullplex-1) [![Docs-Link][im-docs]](https://docs.resia.ai/concepts/fullplex) 🔒
  - _Fullplex-1 launched Nov 19. Both versions delegate to client code or a backend assistant. In 1.1 a separate Jev model reads recent transcripts for turn decisions, falling back to the v1 controller._
- **[2026-11]** **MAI Realtime 1** - Microsoft MAI Realtime 1 Speech-to-Speech Model. [![Website-Link][im-web]](https://microsoft.ai/models/mai-realtime-1/) [![Blog-Link][im-blog]](https://microsoft.ai/news/introducing-mai-realtime-1/) 🔒
  - _A fast dialogue system handles acknowledgments and interruptions and calls a stronger reasoning engine when needed. Announced Nov 17 for MAI Labs and a limited Foundry preview._
- **[2026-11]** **Higgs Realtime Duplex** - Higgs Realtime Duplex: Face to Face, Working in the Background. [![Website-Link][im-web]](https://www.boson.ai/higgs-realtime-duplex) [![Blog-Link][im-blog]](https://www.boson.ai/blog/higgs-realtime-duplex) 📄
  - _Technology preview, not the 1.5 API. The front-end aligns voice and visual events in 160 ms chunks, calls tools directly and selectively delegates harder requests._
- **[2026-11]** **Fish Audio Live 3** - Fish Audio Live 3 Full-Duplex Voice Interaction Layer. [![Website-Link][im-web]](https://docs.fish.audio/developer-guide/getting-started/changelog) [![Blog-Link][im-blog]](https://fish.audio/blog/introducing-live-3/) [![Docs-Link][im-docs]](https://docs.fish.audio/features/duplex-api) 🔒
  - _Introduced Nov 10; Duplex API GA Dec 7. `live-3` manages turn-taking, speech and interruption reports while the application supplies reply text, dialogue policy and tools._
- **[2026-10]** **Sesame Agents (Oct 2026)** - Sesame Agentic Voice Assistants with Updated Conversational Speech Model. [![Website-Link][im-web]](https://link.sesame.com/docs/) [![Blog-Link][im-blog]](https://www.sesame.com/journal/a-new-form-of-eyewear) [![Docs-Link][im-docs]](https://link.sesame.com/docs/changelog/) 🔒
  - _The October voice assistants gained computer and calendar tools. Sesame Link v0.1.43 (Nov 14) adds experimental voice control of Hermes and OpenCode sessions, including interruptions and approvals._
- **[2026-10]** **Rime Prism** - Rime Prism Speech-to-Speech Model with Editable Intermediate Text. [![Blog-Link][im-blog]](https://www.rime.ai/resources/prism-first-speech-to-speech-for-enterprise) [![Docs-Link][im-docs]](https://docs.rime.ai/docs/changelog) 🔒
  - _Tool calls run in parallel with speech. An intermediate text checkpoint lets the application inspect or rewrite what will be said before playback._
- **[2026-10]** **Phonic-1 / 1.1** - Phonic Speech-to-Speech Agents with Early Tool Execution. [![Website-Link][im-web]](https://phonic.ai/blog/phonic-1) [![Blog-Link][im-blog]](https://phonic.ai/blog/phonic-1-1) 🔒
  - _Phonic-1 (Oct 29) can initiate a tool call before the caller finishes. The Nov 23 update targets hesitation and competing background speech._
- **[2026-10]** **Nova 2.5 Sonic** - Amazon Nova 2.5 Sonic. [![Website-Link][im-web]](https://aws.amazon.com/about-aws/whats-new/2026/10/amazon-nova-2.5-Sonic/) [![Docs-Link][im-docs]](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-nova-2-5-sonic.html) 🔒
  - _`amazon.nova-2-5-sonic` uses Bedrock bidirectional streaming with configurable interruptions. Tool calls can run asynchronously while dialogue continues._
- **[2026-10]** **MAI-Voice-2.1** - Microsoft MAI-Voice-2.1 and MAI-Voice-2.1-Flash. [![Blog-Link][im-blog]](https://microsoft.ai/news/our-first-streaming-transcription-model/) [![Docs-Link][im-docs]](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/mai-voices) 🔒
  - _Both models support 23 languages and gated instant voice cloning. Microsoft reports 150 ms latency for 45 seconds of audio with Flash, available via Azure Speech and Voice Live._
- **[2026-10]** **MAI-Transcribe-2-Streaming** - Microsoft MAI-Transcribe-2-Streaming. [![Blog-Link][im-blog]](https://microsoft.ai/news/our-first-streaming-transcription-model/) [![Docs-Link][im-docs]](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/mai-transcribe-2-streaming) 🔒
  - _Azure public preview for streaming transcription in 60 languages. At launch on October 1, Microsoft reported first partial transcripts in just over 100 ms._
- [⭐️] **[2026-10]** **Grok Voice 3.0** - xAI Grok Voice 3.0. [![Website-Link][im-web]](https://docs.grok.com/developers/release-notes) [![Blog-Link][im-blog]](https://grok.com/news/grok-voice-3) [![Docs-Link][im-docs]](https://docs.grok.com/developers/model-capabilities/audio/speech-to-speech) 🔒
  - _Pin `grok-voice-3.0` to reproduce a test. `grok-voice-latest` currently points here; `grok-voice-2.0` is marked deprecated, not shut down._
- **[2026-10]** **Eleven Realtime v1 Mini / Max** - ElevenLabs Realtime Speech-to-Speech Models. [![Blog-Link][im-blog]](https://elevenlabs.io/blog/realtime) [![Docs-Link][im-docs]](https://elevenlabs.io/docs/changelog/2026/11/2) 🔒
  - _One model ID wraps a tuned ASR, turn-control, LLM and TTS cascade. Available to all workspaces Nov 2 via ElevenAgents or a Realtime-compatible WebSocket._
- **[2026-10]** **Deepgram Think-Live** - Deepgram Voice Agent with Parallel Conversation and Reasoning Models. [![Blog-Link][im-blog]](https://deepgram.com/blog/voice-agents-that-keep-the-thread) [![Docs-Link][im-docs]](https://developers.deepgram.com/docs/voice-agent-think-live) 🔒
  - _In the STT–LLM–TTS cascade, `think_live` handles backchannels, silence and fillers while `think` reasons and calls functions. Both run alongside each other._
- **[2026-09]** **StepAudio 3 Realtime** - StepAudio 3 Realtime Technical Report. [![arXiv-2609.14005](https://img.shields.io/badge/arXiv--2609.14005-b31b1b.svg)](https://arxiv.org/abs/2609.14005) [![Website-Link][im-web]](https://platform.stepfun.ai/docs/en/announcements/stepaudio-3-release) [![Blog-Link][im-blog]](https://static.stepfun.com/blog/stepaudio3/realtime/) [![Docs-Link][im-docs]](https://platform.stepfun.ai/docs/en/guides/models/stepaudio-3-realtime) 🔒
  - _Two audio streams, private reasoning during speech and asynchronous task execution. `stepaudio-3-realtime` went GA on 2026-12-18; the `-preview` ID is scheduled to stop on 2026-12-31 (UTC+8)._
- **[2026-09]** **NemotronLabs VoiceChat 11B** - NemotronLabs VoiceChat: An Open Full-duplex Speech-to-Speech Model with Tool Calling Capabilities. [![arXiv-2609.21967](https://img.shields.io/badge/arXiv--2609.21967-b31b1b.svg)](https://arxiv.org/abs/2609.21967) [![Code-GitHub][im-code]](https://github.com/NVIDIA-NeMo/Speech/tree/nemotron-labs-voicechat) [![HF-Model][im-hf]](https://huggingface.co/nvidia/NVIDIA-NemotronLabs-VoiceChat-11B) 🔓
  - _A streaming encoder feeds parallel assistant-text and function-call heads. An auxiliary RNN-T transcribes the user, and streaming TTS renders the reply._
- **[2026-08]** **JoyAI-Talker** - JoyAI-Talker: Full-Duplex Speech Interactive Large Model Built for Empathetic Voice Agents. [![arXiv-2608.01119](https://img.shields.io/badge/arXiv--2608.01119-b31b1b.svg)](https://arxiv.org/abs/2608.01119) [![Website-Link][im-web]](https://research.joyai.com/joyai-talker) 📄
  - _Joy-Duplex uses interaction-state tokens for turn control. The Thinker and Talker handle semantics and expressive speech; this is not the JoyAI-VL-Interaction checkpoint._
- **[2026-07]** **Grok Voice 2.0 (Think Fast)** - Grok Voice Reasoning While Speaking. [![Blog-Link][im-blog]](https://spacexsi.com/news/grok-voice-think-fast-2) [![Docs-Link][im-docs]](https://docs.grok.com/developers/release-notes) 🔒
  - _The July 29 announcement describes reasoning during speech and early tool calls, without specifying a separate background reasoner. Version 2.0 was deprecated Oct 14._
- **[2026-05]** **TML-Interaction-Small** - Interaction Models: A Scalable Approach to Human-AI Collaboration. [![Blog-Link][im-blog]](https://thinkingmachines.ai/blog/interaction-models/) 🔒
  - _The May 11 research preview describes time-aligned micro-turns and a background reasoning model. Distinct from December's Inkling Interaction._
- [⭐️] **[2026-04]** **MiniCPM-o 4.5** - MiniCPM-o 4.5: Towards Real-Time Full-Duplex Omni-Modal Interaction. [![arXiv-2604.27393](https://img.shields.io/badge/arXiv--2604.27393-b31b1b.svg)](https://arxiv.org/abs/2604.27393) [![Code-GitHub][im-code]](https://github.com/OpenBMB/MiniCPM-o) [![HF-Model][im-hf]](https://huggingface.co/openbmb/MiniCPM-o-4_5) 🔓
  - _9B omni model with time-multiplexed audio/video/output streams on device._
- **[2026-02]** **Voxtral Realtime** - Mistral Voxtral Realtime streaming speech recognition. [![HF-Model][im-hf]](https://huggingface.co/mistralai/Voxtral-Mini-4B-Realtime-2602) [![Blog-Link][im-blog]](https://mistral.ai/news/voxtral-transcribe-2) 🔓
  - _Released February 4, 2026 as a 4B streaming transcription model with configurable delay, distinct from the batch Voxtral Mini Transcribe V2._
- [⭐️] **[2026-02]** **PersonaPlex** - PersonaPlex: Voice and Role Control for Full Duplex Conversational Speech Models. [![arXiv-2602.06053](https://img.shields.io/badge/arXiv--2602.06053-b31b1b.svg)](https://arxiv.org/abs/2602.06053) [![Website-Link][im-web]](https://research.nvidia.com/labs/adlr/personaplex/) [![Code-GitHub][im-code]](https://github.com/NVIDIA/personaplex) [![HF-Model][im-hf]](https://huggingface.co/nvidia/personaplex-7b-v1) 🧩
  - _Moshi-style dual-channel dialogue with text role prompts and audio voice prompts. Code is public; Hugging Face requires sign-in and acceptance of the NVIDIA Open Model License for weights._
- **[2026-01]** **LFM2.5-Audio** - Liquid LFM2.5-Audio model. [![Code-GitHub][im-code]](https://github.com/Liquid4All/liquid-audio) [![HF-Model][im-hf]](https://huggingface.co/LiquidAI/LFM2.5-Audio-1.5B) [![Blog-Link][im-blog]](https://www.liquid.ai/blog/introducing-lfm2-5-the-next-generation-of-on-device-ai) 🔓
  - _Released January 5, 2026. LFM2.5-Audio-1.5B interleaves text and speech for conversation and uses sequential generation for ASR and TTS._
- **[2025-12]** **Nova 2 Sonic** - Amazon Nova 2 Sonic: Bidirectional Speech with Async Tools. [![Website-Link][im-web]](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-nova-2-sonic.html) [![Docs-Link][im-docs]](https://docs.aws.amazon.com/nova/latest/nova2-userguide/sonic-async-tools.html) 🔒
  - _User corrections do not automatically cancel pending tool calls. Results still reach the model, which decides whether they remain relevant. Bedrock lists this version as active._
- **[2025-12]** **Grok Voice Agent / grok-voice-latest** - Grok Voice Agent / grok-voice-latest. [![Docs-Link][im-docs]](https://docs.grok.com/developers/model-capabilities/audio/speech-to-speech) 🔒
  - _grok-voice-latest is a moving alias now routing to grok-voice-3.0; grok-voice-2.0 is deprecated. No corresponding open voice weights were found, so the past open releases of Grok text models do not apply._
- **[2025-11]** **ERNIE 5.0** - Baidu ERNIE 5.0 multimodal / voice capabilities. [![Blog-Link][im-blog]](https://ernie.baidu.com/research/posts/ernie5.0/) [![Docs-Link][im-docs]](https://cloud.baidu.com/doc/qianfan/s/Kmh4stnjp) 🔒
  - _Baidu reports audio understanding and TTS for the unified model. Qianfan listed the November 13 preview for text generation and visual understanding, not realtime speech chat._
- **[2025-07]** **Hume EVI 3 / 4 mini** - Hume Empathic Voice Interface 3 and 4 mini APIs. [![Blog-Link][im-blog]](https://www.hume.ai/blog/announcing-evi-3-api) [![Docs-Link][im-docs]](https://dev.hume.ai/home/support/retired-voice-apis) 🔒
  - _Retired: access to the hosted EVI 3, EVI 4 mini and Octave TTS APIs ended for new and existing integrations on 2026-11-13._
- **[2025-06]** **TalkingMachines** - TalkingMachines: Real-Time Audio-Driven FaceTime-Style Video via Autoregressive Diffusion Models. [![arXiv-2506.03099](https://img.shields.io/badge/arXiv--2506.03099-b31b1b.svg)](https://arxiv.org/abs/2506.03099) [![Blog-Link][im-blog]](https://blog.character.ai/character-ais-real-time-video-breakthrough/) 📄
  - _Research demo of streaming avatar video driven by speech from a separate audio LLM. Character.AI explicitly described it as research, not a product launch._
- **[2025-06]** **Cartesia Line** - Cartesia Line Voice Agent SDK. [![Code-GitHub][im-code]](https://github.com/cartesia-ai/line) [![Docs-Link][im-docs]](https://docs.cartesia.ai/line/sdk/overview) 🧩
  - _SDK where background tools survive interruptions during speech._
- **[2025-06]** **Apple Live Translation** - Apple Intelligence Live Translation in Phone, FaceTime and Messages. [![Website-Link][im-web]](https://www.apple.com/newsroom/2025/06/apple-intelligence-gets-even-more-powerful-with-new-capabilities-across-apple-devices/) 🔒
  - _Announced June 9, 2025. On-device models speak translations aloud in Phone, show translated captions in FaceTime and translate text in Messages._
- **[2025-05]** **Unmute** - Kyutai Unmute: Low-Latency Modular Speech Interaction Stack. [![Website-Link][im-web]](https://kyutai.org/unmute/) [![Code-GitHub][im-code]](https://github.com/kyutai-labs/unmute) [![Blog-Link][im-blog]](https://kyutai.org/blog/2025-07-03-tts-unmute-open-source/) 🧩
  - _Streaming ASR detects when the user yields the turn. TTS starts before the text LLM finishes. Announced May 22, 2025; code released July 3._
- **[2025-05]** **Claude Voice Mode** - Anthropic Claude voice mode. [![Docs-Link][im-docs]](https://support.claude.com/en/articles/11101966-using-voice-mode-on-claude-mobile-apps) 🔒
  - _Claude app voice mode; cascade vs native duplex not fully public._
- **[2025-04]** **Nova Sonic** - Introducing Amazon Nova Sonic: Human-like voice conversations for generative AI applications. [![Website-Link][im-web]](https://docs.aws.amazon.com/bedrock/latest/userguide/model-lifecycle-legacy.html) [![Blog-Link][im-blog]](https://aws.amazon.com/blogs/aws/introducing-amazon-nova-sonic-human-like-voice-conversations-for-generative-ai-applications/) 🔒
  - _The original `amazon.nova-sonic-v1:0` reached end of life on 2026-09-14. This date does not apply to Nova 2 or 2.5 Sonic._
- **[2025-03]** **Baidu Speech LLM** - Baidu Qianfan / speech LLM realtime offerings. [![Website-Link][im-web]](https://ai.baidu.com/tech/speech/chatbot) [![Docs-Link][im-docs]](https://ai.baidu.com/ai-doc/SPEECH/nmcytnwei) 🔒
  - _Baidu cloud speech LLM / realtime voice products._
- **[2025-02]** **Sesame Maya / Miles** - Sesame conversational voice personas Maya and Miles. [![Website-Link][im-web]](https://www.sesame.com/faq) [![Blog-Link][im-blog]](https://www.sesame.com/journal/crossing-the-uncanny-valley-of-voice) 🔒
  - _Product personas demoing Sesame conversational speech tech._
- [⭐️] **[2025-02]** **Hibiki** - High-Fidelity Simultaneous Speech-To-Speech Translation. [![arXiv-2502.03382](https://img.shields.io/badge/arXiv--2502.03382-b31b1b.svg)](https://arxiv.org/abs/2502.03382) [![Code-GitHub][im-code]](https://github.com/kyutai-labs/hibiki) [![HF-Model][im-hf]](https://huggingface.co/kyutai/hibiki-2b-pytorch-bf16) [![Blog-Link][im-blog]](https://kyutai.org/blog/2025-02-10-hibiki/) 🔓
  - _Processes French speech while generating English speech and matching text in parallel streams._
- **[2025-02]** **Baichuan-Audio** - Baichuan-Audio: A Unified Framework for End-to-End Speech Interaction. [![arXiv-2502.17239](https://img.shields.io/badge/arXiv--2502.17239-b31b1b.svg)](https://arxiv.org/abs/2502.17239) [![Code-GitHub][im-code]](https://github.com/baichuan-inc/Baichuan-Audio) [![HF-Model][im-hf]](https://huggingface.co/baichuan-inc/Baichuan-Audio-Instruct) 🔓
  - _Interleaves aligned text and audio tokens, with a separate audio prediction head and a flow-matching decoder._
- **[2025-01]** **GLM-Realtime** - Zhipu GLM-Realtime audiovisual API. [![Docs-Link][im-docs]](https://docs.bigmodel.cn/cn/guide/models/sound-and-video/glm-realtime) 🔒
  - _The WebSocket API accepts audio and video frames, supports function calls and offers server or client VAD. Barge-in support alone does not establish native speech duplex._
- **[2024-11]** **ElevenAgents** - ElevenLabs conversational / agent platform. [![Docs-Link][im-docs]](https://elevenlabs.io/docs/eleven-agents/overview) 🔒
  - _ElevenLabs agents for conversational voice apps._
- **[2024-10]** **GLM-4-Voice** - GLM-4-Voice: Towards Intelligent and Human-Like End-to-End Spoken Chatbot. [![arXiv-2412.02612](https://img.shields.io/badge/arXiv--2412.02612-b31b1b.svg)](https://arxiv.org/abs/2412.02612) [![Code-GitHub][im-code]](https://github.com/zai-org/GLM-4-Voice) [![HF-Model][im-hf]](https://huggingface.co/zai-org/glm-4-voice-9b) 🔓
  - _The 9B chat model interleaves text and speech tokens in its reply. A separate streaming decoder turns the speech tokens into audio._
- [⭐️] **[2024-09] [ICLR'25]** **Moshi** - Moshi: a speech-text foundation model for real-time dialogue. [![arXiv-2410.00037](https://img.shields.io/badge/arXiv--2410.00037-b31b1b.svg)](https://arxiv.org/abs/2410.00037) [![Website-Link][im-web]](https://moshi-chat.kyutai.org/) [![Code-GitHub][im-code]](https://github.com/kyutai-labs/moshi) [![HF-Model][im-hf]](https://huggingface.co/kyutai/moshiko-pytorch-bf16) [![Blog-Link][im-blog]](https://kyutai.org/blog/2024-09-18-moshi-release/) 🔓
  - _Hierarchical RQ-Transformer with parallel user/system audio streams for native duplex; released as Moshiko (male) and Moshika (female) voice checkpoints._
- **[2024-09]** **Meta AI Voice** - Meta AI voice / conversational speech features. [![Website-Link][im-web]](https://about.fb.com/news/2024/09/metas-ai-product-news-connect/) [![Blog-Link][im-blog]](https://about.fb.com/news/2024/09/ray-ban-meta-glasses-new-ai-features-and-partner-integrations/) 🔒
  - _Meta AI assistant voice experiences across apps/devices._
- **[2024-09]** **Deepgram Voice Agent** - Deepgram Voice Agent API. [![Website-Link][im-web]](https://deepgram.com/blog/voice-agent-api-generally-available) [![Blog-Link][im-blog]](https://deepgram.com/blog/introducing-ai-voice-agent-api) [![Docs-Link][im-docs]](https://developers.deepgram.com/docs/voice-agent-llm-models) 🔒
  - _Early access began September 19, 2024; GA followed June 16, 2025. The STT–LLM–TTS pipeline supports managed LLMs or a custom reasoning endpoint._
- **[2024-08]** **iFlytek SparkOS** - iFlytek SparkOS voice agent OS / runtime. [![Website-Link][im-web]](https://www.xfyun.cn/solutions/sparkos_interactive) [![Docs-Link][im-docs]](https://www.xfyun.cn/doc/spark/sparkos_interactive.html) 🔒
  - _iFlytek Spark-oriented voice OS / agent runtime._
- **[2024-07]** **SenseNova 5o / V6 Omni** - SenseTime SenseNova omni realtime models. [![Website-Link][im-web]](https://www.sensetime.com/cn/news/51169319) 🔒
  - _SenseNova omni/realtime product line (5o / V6 naming)._
- **[2024-06]** **Ultravox** - Ultravox speech-aware LLM (understanding). [![Code-GitHub][im-code]](https://github.com/fixie-ai/ultravox) [![HF-Model][im-hf]](https://huggingface.co/fixie-ai/ultravox-v0_2) 🔓
  - _Speech→text LLM often paired with external TTS._

<a id="benchmarks"></a>
## 📊 Benchmarks & Evaluation

Benchmarks organized by interaction layer. Always check whether evaluation uses real human audio, TTS, half-duplex S2T, or true full-duplex streaming.

<a id="bench-timing"></a>
### Timing & Floor Management

- **[2026-12]** **AV-DuplexBench** - AV-DuplexBench: Benchmarking Interaction Dynamics in Full-Duplex Audio-Visual Dialogue. [![arXiv-2612.11004](https://img.shields.io/badge/arXiv--2612.11004-b31b1b.svg)](https://arxiv.org/abs/2612.11004) [![Website-Link][im-web]](https://seerray-lab.github.io/AV-DuplexBench/) [![Code-GitHub][im-code]](https://github.com/SeerRay-Lab/AV-DuplexBench) [![Data-Link][im-data]](https://huggingface.co/datasets/SeerRay-Lab/AV_DuplexBench) 🧩
  - _Replays 845 clips with synthesized user speech. Nine tasks pair cues that should change behaviour with cues that should not, both during speech and during silence._
- **[2026-10]** **People Conversation Bench** - People Making Conversation: Evaluating How Naturally Speech Models Converse. [![arXiv-2610.12802](https://img.shields.io/badge/arXiv--2610.12802-b31b1b.svg)](https://arxiv.org/abs/2610.12802) [![Code-GitHub][im-code]](https://github.com/People-Make-Things/people-conversation-bench) 🧩
  - _Compares real-time systems with human behavior at 427 pauses and 482 turn ends in 176 Seamless Interaction conversations. Labels, evaluation code and outputs are released._
- **[2026-10]** **DyaFDB** - Conversation Is a Two-Body Problem: Dyadic Evaluation of Full-Duplex Dialogue Models. [![arXiv-2610.08125](https://img.shields.io/badge/arXiv--2610.08125-b31b1b.svg)](https://arxiv.org/abs/2610.08125) [![Website-Link][im-web]](https://dyafdb.github.io/) [![Code-GitHub][im-code]](https://github.com/sungnyun/dyafdb) 🧩
  - _Two full-duplex models converse under assigned roles and both are scored. The main study recorded 7,560 conversations across 140 scenarios._
- **[2026-10]** **DuplexAct** - DuplexAct: How Interactive Are Frontier Full-Duplex Spoken Language Models? [![arXiv-2610.17738](https://img.shields.io/badge/arXiv--2610.17738-b31b1b.svg)](https://arxiv.org/abs/2610.17738) [![Data-Link][im-data]](https://huggingface.co/datasets/LincolnD/DuplexAct) 🧩
  - _Eight interaction actions across 4,691 cases. The gated release includes 3,456 audio examples and a recipe to rebuild 1,235 more from separately licensed CANDOR. Distinct from DuplexAct-Bench._
- **[2026-09]** **TACT** - Neither Silence nor Overlap Is Failure: Intent-Conditioned Evaluation of Turn-Taking in Full-Duplex Spoken Dialogue Models. [![arXiv-2609.27372](https://img.shields.io/badge/arXiv--2609.27372-b31b1b.svg)](https://arxiv.org/abs/2609.27372) 📄
  - _Scores response timing against speaker intent across 9,728 episodes, allowing for appropriate silence or anticipatory overlap._
- **[2026-09]** **DuplexAct-Bench** - DuplexAct-Bench: Broadening Full-Duplex Speech Evaluation toward Proactive Interaction across Diverse Behavioral Requirements. [![arXiv-2609.39446](https://img.shields.io/badge/arXiv--2609.39446-b31b1b.svg)](https://arxiv.org/abs/2609.39446) [![Code-GitHub][im-code]](https://github.com/Alita-xky/DuplexAct-Bench) [![Data-Link][im-data]](https://huggingface.co/datasets/KeyueXing/DuplexAct-Bench) 🧩
  - _Bilingual streaming tests of proactive behaviour. The December release contains 1,240 of 1,290 trials, excluding 50 Chinese backchannel trials. Distinct from DuplexAct._
- **[2026-09]** **DSB-IFEval** - DuplexSpeechBench-IFEval: Evaluating Implicit Instruction Following in Full-Duplex Voice Agents. [![arXiv-2609.03423](https://img.shields.io/badge/arXiv--2609.03423-b31b1b.svg)](https://arxiv.org/abs/2609.03423) [![Data-Link][im-data]](https://huggingface.co/datasets/puneetUMD/DSB-IFEval) 🧩
  - _1,038 cases based on 240 spoken interactions test whether a voice agent infers the turn-taking behavior implied by its assigned role._
- **[2026-08]** **TurnBench** - TurnBench: A Multi-Domain Benchmark for Turn-Taking Dynamics in Spoken Dialogue. [![arXiv-2608.25218](https://img.shields.io/badge/arXiv--2608.25218-b31b1b.svg)](https://arxiv.org/abs/2608.25218) [![Website-Link][im-web]](https://turnbench.sesame.com/#scoring-notice) [![Code-GitHub][im-code]](https://github.com/SesameAILabs/turnbench) [![HF-Dataset][im-dataset]](https://huggingface.co/datasets/mundo-ai/turn-benchmark-test) [![Blog-Link][im-blog]](https://www.sesame.com/journal/turnbench) [![Data-Link][im-data]](https://huggingface.co/datasets/mundo-ai/turn-benchmark-dev) 🧩
  - _About 30 hours of gated two-channel studio dialogue. December's v2 ranks by AUC at hidden decision points 200 ms after a speaker stops or a listener starts. Do not compare with v1 event recall._
- **[2026-04]** **HumDial-FDBench** - Full-Duplex Interaction in Spoken Dialogue Systems: A Comprehensive Study from the ICASSP 2026 HumDial Challenge. [![arXiv-2604.21406](https://img.shields.io/badge/arXiv--2604.21406-b31b1b.svg)](https://arxiv.org/abs/2604.21406) [![Data-Link][im-data]](https://huggingface.co/datasets/ASLP-lab/HumDial-FDBench) 🧩
  - _ICASSP 2026 HumDial's full-duplex track uses two-channel human recordings to test interruption and rejection across eight scenarios._
- **[2025-11] [Findings of ACL 2026]** **MTR-DuplexBench** - MTR-DuplexBench: Towards a Comprehensive Evaluation of Multi-Round Conversations for Full-Duplex Speech Language Models. [![arXiv-2511.10262](https://img.shields.io/badge/arXiv--2511.10262-b31b1b.svg)](https://arxiv.org/abs/2511.10262) [![HF-Dataset][im-dataset]](https://huggingface.co/datasets/betterup/candor-mtr-duplexbench) [![Data-Link][im-data]](https://huggingface.co/datasets/Jeff0918/MTR-DuplexBench) 🧩
  - _Tests conversational behavior, instruction following, safety and dialogue quality over multiple turns. The CANDOR audio for dialogue quality requires separate approval._
- **[2025-10]** **Full-Duplex-Bench v2** - Full-Duplex-Bench-v2: A Multi-Turn Evaluation Framework for Duplex Dialogue Systems with an Automated Examiner. [![arXiv-2510.07838](https://img.shields.io/badge/arXiv--2510.07838-b31b1b.svg)](https://arxiv.org/abs/2510.07838) [![Code-GitHub][im-code]](https://github.com/DanielLin94144/Full-Duplex-Bench) 🧩
  - _Realtime WebRTC/WebSocket orchestrator with AI examiner vs examinee._
- **[2025-09]** **Game-Time** - Game-Time: Evaluating Temporal Dynamics in Spoken Language Models. [![arXiv-2509.26388](https://img.shields.io/badge/arXiv--2509.26388-b31b1b.svg)](https://arxiv.org/abs/2509.26388) [![Data-Link][im-data]](https://huggingface.co/datasets/gametime-benchmark/gametime) 🧩
  - _Compares basic spoken instruction following with tasks that require keeping tempo or synchronizing speech._
- **[2025-09]** **FLEXI** - FLEXI: Benchmarking Full-duplex Human-LLM Speech Interaction. [![arXiv-2509.22243](https://img.shields.io/badge/arXiv--2509.22243-b31b1b.svg)](https://arxiv.org/abs/2509.22243) [![Code-GitHub][im-code]](https://github.com/ChristineCHEN274/FLEXI) [![Data-Link][im-data]](https://huggingface.co/datasets/qibai/FLEXI) 🧩
  - _Six simulated speech scenarios test latency and response quality, including whether the model interrupts in emergencies._
- **[2025-09]** **Easy Turn Testset** - Easy Turn: Integrating Acoustic and Linguistic Modalities for Robust Turn-Taking in Full-Duplex Spoken Dialogue Systems. [![arXiv-2509.23938](https://img.shields.io/badge/arXiv--2509.23938-b31b1b.svg)](https://arxiv.org/abs/2509.23938) [![Code-GitHub][im-code]](https://github.com/ASLP-lab/Easy-Turn) [![Data-Link][im-data]](https://huggingface.co/datasets/ASLP-lab/Easy-Turn-Testset) 🧩
  - _800 manually labeled examples, half recorded and half synthesized, covering complete, incomplete, backchannel and wait states._
- **[2025-07]** **Full-Duplex-Bench v1.5** - Full-Duplex-Bench v1.5: Evaluating Overlap Handling for Full-Duplex Speech Models. [![arXiv-2507.23159](https://img.shields.io/badge/arXiv--2507.23159-b31b1b.svg)](https://arxiv.org/abs/2507.23159) [![Code-GitHub][im-code]](https://github.com/DanielLin94144/Full-Duplex-Bench) 🧩
  - _Adds overlap-handling metrics (stop/response latency, RESPOND/RESUME)._
- **[2025-07]** **FD-Bench** - FD-Bench: A Full-Duplex Benchmarking Pipeline Designed for Full Duplex Spoken Dialogue Systems. [![arXiv-2507.19040](https://img.shields.io/badge/arXiv--2507.19040-b31b1b.svg)](https://arxiv.org/abs/2507.19040) [![Code-GitHub][im-code]](https://github.com/pengyizhou/FD-Bench) [![HF-Dataset][im-dataset]](https://huggingface.co/datasets/pengyizhou/FD-Bench-Audio-Output) [![Data-Link][im-data]](https://huggingface.co/datasets/pengyizhou/FD-Bench-Audio-Input) 🧩
  - _Uses 293 simulated conversations with 1,200 interruptions to measure interruption handling, delay and robustness to noise._
- **[2025-03]** **Talking Turns** - Talking Turns: Benchmarking Audio Foundation Models on Turn-Taking Dynamics. [![arXiv-2503.01174](https://img.shields.io/badge/arXiv--2503.01174-b31b1b.svg)](https://arxiv.org/abs/2503.01174) 📄
  - _Uses Switchboard examples and a judge trained on human conversations to assess how models understand, predict and perform turn-taking._
- [⭐️] **[2025-03]** **Full-Duplex-Bench v1** - Full-Duplex-Bench: A Benchmark to Evaluate Full-duplex Spoken Dialogue Models on Turn-taking Capabilities. [![arXiv-2503.04721](https://img.shields.io/badge/arXiv--2503.04721-b31b1b.svg)](https://arxiv.org/abs/2503.04721) [![Code-GitHub][im-code]](https://github.com/DanielLin94144/Full-Duplex-Bench) [![Data-Link][im-data]](https://huggingface.co/datasets/betterup/candor-full-duplex-bench) 🧩
  - _Tests pauses, backchannels, turn-taking and interruptions offline. The linked CANDOR subsets require accepting the license._

<a id="bench-state"></a>
### State Update & Recovery

- **[2026-12]** **SHINE / Talk2Switch** - Speak, Plan, Switch: A Benchmark and Interactive Agent Harness for Acting on Evolving User Intent. [![arXiv-2612.37610](https://img.shields.io/badge/arXiv--2612.37610-b31b1b.svg)](https://arxiv.org/abs/2612.37610) [![Website-Link][im-web]](https://geyi-fan.github.io/Talk2Switch/) 📄
  - _A versioned task manager rejects stale plans after spoken revisions. Talk2Switch tests whether a robot can switch goals from the physical state left by earlier actions, without resetting._
- **[2026-12]** **DuplexCUA-Bench** - DuplexCUA-Bench: Benchmarking Full-Duplex Voice Agents for Computer Use. [![arXiv-2612.32416](https://img.shields.io/badge/arXiv--2612.32416-b31b1b.svg)](https://arxiv.org/abs/2612.32416) [![Website-Link][im-web]](https://lab.cybopal.com/full-duplex-cua-bench) [![Code-GitHub][im-code]](https://github.com/cybopal/full-duplex-cua-bench) [![Data-Link][im-data]](https://huggingface.co/datasets/cybopal/full-duplex-cua-bench) 🧩
  - _Aligns recorded and synthesized speech with GUI actions across 15 web and 14 macOS apps. Checks actual app state after a goal change, side talk or stop request. Data access is gated._
- **[2026-12]** **Cekura Bench** - Cekura Bench: Benchmarking Realtime Voice Agents Under Cue-Anchored Perturbations. [![arXiv-2612.12131](https://img.shields.io/badge/arXiv--2612.12131-b31b1b.svg)](https://arxiv.org/abs/2612.12131) [![Code-GitHub][im-code]](https://github.com/cekura-ai/cekura-bench) [![Data-Link][im-data]](https://huggingface.co/datasets/cekura/s2s-agent-bench) 🧩
  - _In 82 live-call scenarios a synthetic caller introduces pauses, noise and interruptions at dialogue cues rather than fixed timestamps. Mock tools allow exact argument checks._
- **[2026-12]** **AsyncVoiceBench** - Streaming Speech Evaluation for Concurrent Dialogue and Background Tasks. [![Website-Link][im-web]](https://hengtaowu.github.io/xlive/) [![Code-GitHub][im-code]](https://github.com/HengtaoWu/xlive) [![Data-Link][im-data]](https://huggingface.co/datasets/HengtaoWu/AsyncVoiceBench) 🧩
  - _X-Live's 100 English episodes use 456 recorded utterances. Tasks finish out of order or mid-speech; the agent must handle follow-ups, selective cancellation and delayed delivery._
- **[2026-11]** **Joi-Bench-Task** - Joi-Bench-Task: Benchmarking Task Coordination in Full-duplex Voice Agents through Interactive Simulation. [![arXiv-2611.12118](https://img.shields.io/badge/arXiv--2611.12118-b31b1b.svg)](https://arxiv.org/abs/2611.12118) 📄
  - _140 cases across 60 scenarios test whether agents preserve pending tasks after request changes and resume unfinished reports after interruptions._
- **[2026-10]** **DuplexLedger** - DuplexLedger: Benchmarking Transactional Memory in Full-Duplex Speech Agents. [![arXiv-2610.27581](https://img.shields.io/badge/arXiv--2610.27581-b31b1b.svg)](https://arxiv.org/abs/2610.27581) [![Code-GitHub][im-code]](https://github.com/lyx-researcher/DuplexLedger) [![Data-Link][im-data]](https://huggingface.co/datasets/dontdef/DuplexLedger) 🧩
  - _In 1,094 synthetic English and Chinese sessions, checks which facts should be written, updated, ignored or retained through interruptions, backchannels and side talk._
- **[2026-06]** **IHBench** - IHBench: Evaluating Post-Interruption Recovery in Voice Agents with Structured Workflows. [![arXiv-2606.19595](https://img.shields.io/badge/arXiv--2606.19595-b31b1b.svg)](https://arxiv.org/abs/2606.19595) [![Data-Link][im-data]](https://huggingface.co/datasets/bosonai/IHBench) 🧩
  - _Checks whether an agent answers an interruption and resumes at the right workflow step without repeating information already heard._
- **[2026-04]** **FDB-v3** - Full-Duplex-Bench-v3: Benchmarking Tool Use for Full-Duplex Voice Agents Under Real-World Disfluency. [![arXiv-2604.04847](https://img.shields.io/badge/arXiv--2604.04847-b31b1b.svg)](https://arxiv.org/abs/2604.04847) [![Website-Link][im-web]](https://daniellin94144.github.io/FDB-v3-demo/) [![Code-GitHub][im-code]](https://github.com/DanielLin94144/Full-Duplex-Bench) 🧩
  - _Tests tool use under disfluencies in 100 human-recorded scenarios. In 21 scenarios a mid-utterance correction requires the agent to revise tool arguments._
- **[2026-04]** **EchoChain** - EchoChain: A Full-Duplex Benchmark for State-Update Reasoning Under Interruptions. [![arXiv-2604.16456](https://img.shields.io/badge/arXiv--2604.16456-b31b1b.svg)](https://arxiv.org/abs/2604.16456) [![Website-Link][im-web]](https://labelbox.com/leaderboards/echochain/) 📄
  - _Interrupts at a fixed offset from the start of the assistant's reply to test whether it updates the task without losing the original goal._
- **[2025-12]** **Audio MultiChallenge** - Audio MultiChallenge: A Multi-Turn Evaluation of Spoken Dialogue Systems on Natural Human Interaction. [![arXiv-2512.14865](https://img.shields.io/badge/arXiv--2512.14865-b31b1b.svg)](https://arxiv.org/abs/2512.14865) [![Data-Link][im-data]](https://huggingface.co/datasets/ScaleAI/audiomc) 🧩
  - _Scores the final response in 452 multi-turn conversations against 1,712 criteria for memory, instruction retention, consistency and spoken corrections._

<a id="bench-multiparty"></a>
### Multi-Party

- **[2026-12] [NeurIPS 2026]** **SitCom** - SitCom: Scaling Egocentric Multi-Party Spoken Dialogue for Situated Communication Assistance. [![arXiv-2612.11378](https://img.shields.io/badge/arXiv--2612.11378-b31b1b.svg)](https://arxiv.org/abs/2612.11378) [![Website-Link][im-web]](https://hs-yn.github.io/SitCom/) [![Code-GitHub][im-code]](https://github.com/HS-YN/SitCom) [![Data-Link][im-data]](https://huggingface.co/datasets/yhytoto12/SitCom-Bench) 🧩
  - _Pairs 15,816 hours of spatially rendered dialogue with 144 hours of real recordings. SitCom-Bench has 4,173 human-validated questions, including queries based only on the conversation so far._
- **[2026-11]** **μ-Bench** - μ-Bench: Benchmarking Multi-User Task Completion in Shared Interaction Voice Agents. [![arXiv-2611.34920](https://img.shields.io/badge/arXiv--2611.34920-b31b1b.svg)](https://arxiv.org/abs/2611.34920) [![Code-GitHub][im-code]](https://github.com/lqh1106/mu-bench) [![Data-Link][im-data]](https://huggingface.co/datasets/linqihao/mu-bench) 🧩
  - _Multiple simulated callers react in one full-duplex session. Eight variants of 100 scenarios yield 800 baseline cases testing joint task completion, per-user authority and privacy, with and without tools._
- **[2026-10]** **SmoothConv / DuplexConv** - SmoothConv and DuplexConv: Complementary Mandarin Multi-Party Conversational Speech Corpora for Speech Interaction. [![arXiv-2610.11150](https://img.shields.io/badge/arXiv--2610.11150-b31b1b.svg)](https://arxiv.org/abs/2610.11150) [![Code-GitHub][im-code]](https://github.com/qualialabsAI/SmoothConv-DuplexConv) [![HF-Dataset][im-dataset]](https://huggingface.co/datasets/qualialabsAI/DuplexConv) [![Data-Link][im-data]](https://huggingface.co/datasets/qualialabsAI/SmoothConv) 🧩
  - _Synchronized tracks for two to four Mandarin speakers. SmoothConv has 100 hours of human-verified annotations for evaluation; DuplexConv has 2,000 hours of automatically annotated speech for training._
- **[2026-10]** **MultiPartyTurnBench** - MultiPartyTurnBench: Benchmarking Floor Control in Multi-Party Spoken Dialogue. [![arXiv-2610.20172](https://img.shields.io/badge/arXiv--2610.20172-b31b1b.svg)](https://arxiv.org/abs/2610.20172) [![Data-Link][im-data]](https://huggingface.co/datasets/puneetUMD/MultiPartyTurnBench) 🧩
  - _240 synthetic conversations with separate channels for 2–5 speakers test whether a pause ends a turn and whether an interruption takes the floor. Dataset access is gated._
- **[2026-09]** **MP-Bench** - MP-Bench: Evaluating Voice Agents as a Multiparty Conversation Participant. [![arXiv-2609.13076](https://img.shields.io/badge/arXiv--2609.13076-b31b1b.svg)](https://arxiv.org/abs/2609.13076) [![Code-GitHub][im-code]](https://github.com/atosystem/MP-Bench) 🧩
  - _927 evaluation-only tasks test who said what, when to take a turn and whether the reply fits a group discussion or turn-based game._
- **[2026-09]** **Duplex-MPE** - Duplex-MPE: Benchmarking Multi-Party Interaction in Full-Duplex Dialogue. [![arXiv-2609.31948](https://img.shields.io/badge/arXiv--2609.31948-b31b1b.svg)](https://arxiv.org/abs/2609.31948) [![Data-Link][im-data]](https://huggingface.co/datasets/ChengqianMa/Duplex-MPE) 🧩
  - _Tests when a full-duplex assistant should answer, remain silent or stop speaking in conversations with three or four human speakers._

<a id="bench-content"></a>
### Spoken Content Quality

- **[2026-10]** **People Conversation Bench** - People Making Conversation: Evaluating How Naturally Speech Models Converse. [![arXiv-2610.12802](https://img.shields.io/badge/arXiv--2610.12802-b31b1b.svg)](https://arxiv.org/abs/2610.12802) [![Code-GitHub][im-code]](https://github.com/People-Make-Things/people-conversation-bench) 🧩
  - _Compares real-time systems with human behavior at 427 pauses and 482 turn ends in 176 Seamless Interaction conversations. Labels, evaluation code and outputs are released._
- **[2026-03]** **TiCo / TiCo-Bench** - TiCo: Time-Controllable Spoken Dialogue Model. [![arXiv-2603.22267](https://img.shields.io/badge/arXiv--2603.22267-b31b1b.svg)](https://arxiv.org/abs/2603.22267) [![HF-Model][im-hf]](https://huggingface.co/TiCo-sdm/TiCo-Qwen3-Omni-30B) [![Data-Link][im-data]](https://huggingface.co/datasets/WeiChihChen/TiCo-Bench) 🔓
  - _Unspoken time markers help match a requested reply duration. TiCo-Bench tests duration control, not turn-taking. The linked adapter targets Qwen3-Omni-30B; the original study used Qwen2.5-Omni-7B._
- **[2025-12]** **Audio MultiChallenge** - Audio MultiChallenge: A Multi-Turn Evaluation of Spoken Dialogue Systems on Natural Human Interaction. [![arXiv-2512.14865](https://img.shields.io/badge/arXiv--2512.14865-b31b1b.svg)](https://arxiv.org/abs/2512.14865) [![Data-Link][im-data]](https://huggingface.co/datasets/ScaleAI/audiomc) 🧩
  - _Scores the final response in 452 multi-turn conversations against 1,712 criteria for memory, instruction retention, consistency and spoken corrections._
- **[2025-08]** **MTalk-Bench** - MTalk-Bench: Evaluating Speech-to-Speech Models in Multi-Turn Dialogues via Arena-style and Rubrics Protocols. [![arXiv-2508.18240](https://img.shields.io/badge/arXiv--2508.18240-b31b1b.svg)](https://arxiv.org/abs/2508.18240) [![Data-Link][im-data]](https://huggingface.co/datasets/FreedomIntelligence/MTalk-Bench) 🧩
  - _Multi-turn speech-to-speech tests use pairwise comparisons and rubrics for meaning, paralinguistic cues and ambient sound._
- **[2025-07] [EMNLP 2025]** **C3** - C3: A Bilingual Benchmark for Spoken Dialogue Models Exploring Challenges in Complex Conversations. [![arXiv-2507.22968](https://img.shields.io/badge/arXiv--2507.22968-b31b1b.svg)](https://arxiv.org/abs/2507.22968) [![Data-Link][im-data]](https://huggingface.co/datasets/ChengqianMa/C3) 🧩
  - _English and Chinese dialogue tests cover ambiguity, omission, pauses, lexical tones, stress and intonation._
- **[2025-06]** **WildSpeech-Bench** - WildSpeech-Bench: Benchmarking End-to-End SpeechLLMs in the Wild. [![arXiv-2506.21875](https://img.shields.io/badge/arXiv--2506.21875-b31b1b.svg)](https://arxiv.org/abs/2506.21875) [![Data-Link][im-data]](https://huggingface.co/datasets/tencent/WildSpeech-Bench) 🧩
  - _Stresses noisy, accented, and realistic speech conditions._
- **[2025-06] [ICLR 2026]** **MMSU** - MMSU: A Massive Multi-task Spoken Language Understanding and Reasoning Benchmark. [![arXiv-2506.04779](https://img.shields.io/badge/arXiv--2506.04779-b31b1b.svg)](https://arxiv.org/abs/2506.04779) [![Data-Link][im-data]](https://huggingface.co/datasets/ddwang2000/MMSU) 🧩
  - _47 subtasks test spoken language understanding and reasoning, including phonetics, prosody and rhetoric._
- **[2025-05]** **VocalBench** - VocalBench: Benchmarking the Vocal Conversational Abilities for Speech Interaction Models. [![arXiv-2505.15727](https://img.shields.io/badge/arXiv--2505.15727-b31b1b.svg)](https://arxiv.org/abs/2505.15727) [![Data-Link][im-data]](https://huggingface.co/datasets/VocalNet/VocalBench) 🧩
  - _Broad vocal interaction capability evaluation._
- **[2025-05]** **Spoken-MQA** - Towards Spoken Mathematical Reasoning: Benchmarking Speech-based Models over Multi-faceted Math Problems. [![arXiv-2505.15000](https://img.shields.io/badge/arXiv--2505.15000-b31b1b.svg)](https://arxiv.org/abs/2505.15000) [![Data-Link][im-data]](https://huggingface.co/datasets/amao0o0/spoken-mqa) 🧩
  - _Spoken Math Question Answering tests arithmetic, single- and multi-step word problems and mathematical knowledge from spoken input._
- **[2025-05]** **Speech-IFEval** - Speech-IFEval: Evaluating Instruction-Following and Quantifying Catastrophic Forgetting in Speech-Aware Language Models. [![arXiv-2505.19037](https://img.shields.io/badge/arXiv--2505.19037-b31b1b.svg)](https://arxiv.org/abs/2505.19037) [![Data-Link][im-data]](https://huggingface.co/datasets/kehanlu/Speech-IFEval) 🧩
  - _Separates speech perception from instruction following to measure how speech training affects text capabilities._
- **[2025-02]** **URO-Bench** - URO-Bench: Towards Comprehensive Evaluation for End-to-End Spoken Dialogue Models. [![arXiv-2502.17810](https://img.shields.io/badge/arXiv--2502.17810-b31b1b.svg)](https://arxiv.org/abs/2502.17810) [![Data-Link][im-data]](https://huggingface.co/datasets/Honggao/URO-Bench) 🧩
  - _Speech-to-speech evaluation of Understanding, Reasoning and Oral conversation. The Basic and Pro tracks each have 20 test sets, covering multilingual, multi-turn and paralinguistic tasks._
- **[2025-02]** **Talk Arena** - Mind the Gap! Static and Interactive Evaluations of Large Audio Models. [![arXiv-2502.15919](https://img.shields.io/badge/arXiv--2502.15919-b31b1b.svg)](https://arxiv.org/abs/2502.15919) [![Code-GitHub][im-code]](https://github.com/SALT-NLP/talk-arena) [![Blog-Link][im-blog]](https://huggingface.co/blog/WillHeld/talk-arena) 🧩
  - _People submit speech and compare anonymous text replies. The paper compares 7,500 pairwise votes against static benchmark rankings._
- **[2025-01]** **VoxEval** - VoxEval: Benchmarking the Knowledge Understanding Capabilities of End-to-End Spoken Language Models. [![arXiv-2501.04962](https://img.shields.io/badge/arXiv--2501.04962-b31b1b.svg)](https://arxiv.org/abs/2501.04962) [![Data-Link][im-data]](https://huggingface.co/datasets/qqjz/VoxEval) 🧩
  - _Evaluates knowledge understanding through spoken questions and spoken answers._
- **[2024-12]** **Big Bench Audio** - Audio extension of BIG-bench style tasks. [![Data-Link][im-data]](https://huggingface.co/datasets/ArtificialAnalysis/big_bench_audio) 🧩
  - _1,000 spoken reasoning questions across formal fallacies, navigation, object counting and tracking lies._
- **[2024-12]** **ADU-Bench** - Benchmarking Open-ended Audio Dialogue Understanding for Large Audio-Language Models. [![arXiv-2412.05167](https://img.shields.io/badge/arXiv--2412.05167-b31b1b.svg)](https://arxiv.org/abs/2412.05167) [![Data-Link][im-data]](https://huggingface.co/datasets/KuofengGao/ADU-Bench) 🧩
  - _Audio dialogue understanding across diverse skills._
- **[2024-10] [ICLR 2025]** **VoxDialogue** - Can spoken dialogue systems understand information beyond words? [![Website-Link][im-web]](https://voxdialogue.github.io/) [![Code-GitHub][im-code]](https://github.com/Exgc/VoxDialogue) [![Data-Link][im-data]](https://huggingface.co/datasets/Exgc/VoxDialogue) 🧩
  - _Tests 12 acoustic attributes beyond words in multi-turn speech. Dataset access is gated._
- [⭐️] **[2024-10]** **VoiceBench** - VoiceBench: Benchmarking LLM-Based Voice Assistants. [![arXiv-2410.17196](https://img.shields.io/badge/arXiv--2410.17196-b31b1b.svg)](https://arxiv.org/abs/2410.17196) [![Code-GitHub][im-code]](https://github.com/MatthewCYM/VoiceBench) [![Data-Link][im-data]](https://huggingface.co/datasets/hlt-lab/voicebench) 🧩
  - _Landmark spoken-assistant content bench across skills and voice conditions._
- **[2024-06]** **SD-Eval** - SD-Eval: A Benchmark Dataset for Spoken Dialogue Understanding Beyond Words. [![arXiv-2406.13340](https://img.shields.io/badge/arXiv--2406.13340-b31b1b.svg)](https://arxiv.org/abs/2406.13340) [![Data-Link][im-data]](https://huggingface.co/datasets/Amphion/SD-Eval) 🧩
  - _Tests whether spoken dialogue systems account for emotion, accent, age and background sounds across 7,303 utterances._

<a id="bench-paraling"></a>
### Paralinguistics, Empathy & Role-Play

- **[2026-10]** **τ-i18n** - τ-i18n: Evaluation across languages and beyond task completion. [![Website-Link][im-web]](https://taubench.com/) [![Code-GitHub][im-code]](https://github.com/sierra-research/tau2-bench) [![Blog-Link][im-blog]](https://sierra.ai/blog/tau-i18n) 🧩
  - _Extends τ-Voice to six languages including Mandarin with matched tasks, tools and policies. Scores completion, interaction and spoken generation quality separately._
- **[2026-10] [ACM MM 2026]** **EMODE** - EMODE: Dynamic Para-Semantic Experts for Emotion-Aware Speech Language Modeling. [![arXiv-2610.06956](https://img.shields.io/badge/arXiv--2610.06956-b31b1b.svg)](https://arxiv.org/abs/2610.06956) 📄
  - _Dynamic Para-Semantic Experts decompose semantic and paralinguistic pathways; introduces bilingual MEPA benchmark._
- **[2025-11] [ICLR 2026]** **ParaS2SBench** - ParaS2S: Benchmarking and Aligning Spoken Language Models for Paralinguistic-aware Speech-to-Speech Interaction. [![arXiv-2511.08723](https://img.shields.io/badge/arXiv--2511.08723-b31b1b.svg)](https://arxiv.org/abs/2511.08723) [![Website-Link][im-web]](https://paras2sbench.github.io/) 📄
  - _Evaluates whether both reply content and speaking style fit cues such as emotion or sarcasm. The project page provides audio examples._
- **[2025-10]** **EchoMind** - EchoMind: An Interrelated Multi-level Benchmark for Evaluating Empathetic Speech Language Models. [![arXiv-2510.22758](https://img.shields.io/badge/arXiv--2510.22758-b31b1b.svg)](https://arxiv.org/abs/2510.22758) [![Data-Link][im-data]](https://huggingface.co/datasets/hlt-cuhksz/EchoMind) 🧩
  - _Tests emotional understanding and empathetic responses in speech._
- **[2025-09]** **VoxRole** - VoxRole: A Comprehensive Benchmark for Evaluating Speech-Based Role-Playing Agents. [![arXiv-2509.03940](https://img.shields.io/badge/arXiv--2509.03940-b31b1b.svg)](https://arxiv.org/abs/2509.03940) 📄
  - _Uses 13,335 multi-turn dialogues from 261 movies to test whether spoken role-playing agents maintain a consistent persona._
- **[2025-09]** **VStyle** - VStyle: A Benchmark for Voice Style Adaptation with Spoken Instructions. [![arXiv-2509.09716](https://img.shields.io/badge/arXiv--2509.09716-b31b1b.svg)](https://arxiv.org/abs/2509.09716) [![Data-Link][im-data]](https://huggingface.co/datasets/zhanjun/VStyle) 🧩
  - _Tests how Chinese and English spoken instructions change acoustic attributes, role-playing style and implicit empathy._
- **[2025-08]** **SpeechRole** - SpeechRole: A Large-Scale Dataset and Benchmark for Evaluating Speech Role-Playing Agents. [![arXiv-2508.02013](https://img.shields.io/badge/arXiv--2508.02013-b31b1b.svg)](https://arxiv.org/abs/2508.02013) [![Data-Link][im-data]](https://huggingface.co/datasets/yuhui1038/SpeechRole-Eval) 🧩
  - _SpeechRole-Eval scores interaction, speech expressiveness and fidelity to a role directly from generated speech._
- **[2025-08] [ASRU 2025]** **EMO-Reasoning** - EMO-Reasoning: Benchmarking Emotional Reasoning Capabilities in Spoken Dialogue Systems. [![arXiv-2508.17623](https://img.shields.io/badge/arXiv--2508.17623-b31b1b.svg)](https://arxiv.org/abs/2508.17623) [![Website-Link][im-web]](https://berkeley-speech-group.github.io/emo-reasoning/) 📄
  - _Combines categorical emotion labels with continuous valence, arousal and dominance to assess emotional coherence over turns._
- **[2025-08]** **EChat-eval** - OSUM-EChat: Enhancing End-to-End Empathetic Spoken Chatbot via Understanding-Driven Spoken Dialogue. [![arXiv-2508.09600](https://img.shields.io/badge/arXiv--2508.09600-b31b1b.svg)](https://arxiv.org/abs/2508.09600) 📄
  - _Tests how spoken replies respond to paralinguistic cues. The authors describe 280 examples per task but the dataset card provides no evaluation files._
- **[2025-07]** **StepEval-Audio-Paralinguistic** - StepFun audio paralinguistic evaluation track. [![Data-Link][im-data]](https://huggingface.co/datasets/stepfun-ai/StepEval-Audio-Paralinguistic) 🧩
  - _550 single-turn speech-to-speech questions test 11 dimensions including pitch, timbre, rhythm and emotion._
- **[2025-03] [ACL 2026]** **S2S-Arena** - S2S-Arena: Evaluating Paralinguistic Instruction Following in Speech-to-Speech Models. [![arXiv-2503.05085](https://img.shields.io/badge/arXiv--2503.05085-b31b1b.svg)](https://arxiv.org/abs/2503.05085) [![Data-Link][im-data]](https://huggingface.co/datasets/FreedomIntelligence/S2S-Arena) 🧩
  - _Compares spoken responses directly to test paralinguistic instruction following, including prosody, emotion and speaker traits, alongside semantic accuracy._
- **[2025-02]** **URO-Bench** - URO-Bench: Towards Comprehensive Evaluation for End-to-End Spoken Dialogue Models. [![arXiv-2502.17810](https://img.shields.io/badge/arXiv--2502.17810-b31b1b.svg)](https://arxiv.org/abs/2502.17810) [![Data-Link][im-data]](https://huggingface.co/datasets/Honggao/URO-Bench) 🧩
  - _Speech-to-speech evaluation of Understanding, Reasoning and Oral conversation. The Basic and Pro tracks each have 20 test sets, covering multilingual, multi-turn and paralinguistic tasks._
- **[2024-10] [ICLR 2025]** **VoxDialogue** - Can spoken dialogue systems understand information beyond words? [![Website-Link][im-web]](https://voxdialogue.github.io/) [![Code-GitHub][im-code]](https://github.com/Exgc/VoxDialogue) [![Data-Link][im-data]](https://huggingface.co/datasets/Exgc/VoxDialogue) 🧩
  - _Tests 12 acoustic attributes beyond words in multi-turn speech. Dataset access is gated._
- **[2024-06]** **SD-Eval** - SD-Eval: A Benchmark Dataset for Spoken Dialogue Understanding Beyond Words. [![arXiv-2406.13340](https://img.shields.io/badge/arXiv--2406.13340-b31b1b.svg)](https://arxiv.org/abs/2406.13340) [![Data-Link][im-data]](https://huggingface.co/datasets/Amphion/SD-Eval) 🧩
  - _Tests whether spoken dialogue systems account for emotion, accent, age and background sounds across 7,303 utterances._

<a id="bench-agent"></a>
### Voice Agents & Tool Use

- **[2026-12]** **DuplexWorld-Omni** - DuplexWorld-Omni: Live benchmarking of full-duplex audio-visual agents on everyday tasks. [![arXiv-2612.14354](https://img.shields.io/badge/arXiv--2612.14354-b31b1b.svg)](https://arxiv.org/abs/2612.14354) [![Website-Link][im-web]](https://duplexworld.github.io/omni/) [![Code-GitHub][im-code]](https://github.com/duplexworld/duplexworld-benchmark/tree/main/omni) [![Data-Link][im-data]](https://huggingface.co/datasets/CentificResearchLab/duplex-world-omni) 🧩
  - _A simulated caller and five responsive audiovisual worlds support 360 three-stage tasks. The agent's actions change what it will see and hear next, unlike fixed video replay._
- **[2026-12]** **DuplexCUA-Bench** - DuplexCUA-Bench: Benchmarking Full-Duplex Voice Agents for Computer Use. [![arXiv-2612.32416](https://img.shields.io/badge/arXiv--2612.32416-b31b1b.svg)](https://arxiv.org/abs/2612.32416) [![Website-Link][im-web]](https://lab.cybopal.com/full-duplex-cua-bench) [![Code-GitHub][im-code]](https://github.com/cybopal/full-duplex-cua-bench) [![Data-Link][im-data]](https://huggingface.co/datasets/cybopal/full-duplex-cua-bench) 🧩
  - _Aligns recorded and synthesized speech with GUI actions across 15 web and 14 macOS apps. Checks actual app state after a goal change, side talk or stop request. Data access is gated._
- **[2026-12]** **Cekura Bench** - Cekura Bench: Benchmarking Realtime Voice Agents Under Cue-Anchored Perturbations. [![arXiv-2612.12131](https://img.shields.io/badge/arXiv--2612.12131-b31b1b.svg)](https://arxiv.org/abs/2612.12131) [![Code-GitHub][im-code]](https://github.com/cekura-ai/cekura-bench) [![Data-Link][im-data]](https://huggingface.co/datasets/cekura/s2s-agent-bench) 🧩
  - _In 82 live-call scenarios a synthetic caller introduces pauses, noise and interruptions at dialogue cues rather than fixed timestamps. Mock tools allow exact argument checks._
- **[2026-12]** **AsyncVoiceBench** - Streaming Speech Evaluation for Concurrent Dialogue and Background Tasks. [![Website-Link][im-web]](https://hengtaowu.github.io/xlive/) [![Code-GitHub][im-code]](https://github.com/HengtaoWu/xlive) [![Data-Link][im-data]](https://huggingface.co/datasets/HengtaoWu/AsyncVoiceBench) 🧩
  - _X-Live's 100 English episodes use 456 recorded utterances. Tasks finish out of order or mid-speech; the agent must handle follow-ups, selective cancellation and delayed delivery._
- **[2026-11]** **μ-Bench** - μ-Bench: Benchmarking Multi-User Task Completion in Shared Interaction Voice Agents. [![arXiv-2611.34920](https://img.shields.io/badge/arXiv--2611.34920-b31b1b.svg)](https://arxiv.org/abs/2611.34920) [![Code-GitHub][im-code]](https://github.com/lqh1106/mu-bench) [![Data-Link][im-data]](https://huggingface.co/datasets/linqihao/mu-bench) 🧩
  - _Multiple simulated callers react in one full-duplex session. Eight variants of 100 scenarios yield 800 baseline cases testing joint task completion, per-user authority and privacy, with and without tools._
- **[2026-11]** **Joi-Bench-Task** - Joi-Bench-Task: Benchmarking Task Coordination in Full-duplex Voice Agents through Interactive Simulation. [![arXiv-2611.12118](https://img.shields.io/badge/arXiv--2611.12118-b31b1b.svg)](https://arxiv.org/abs/2611.12118) 📄
  - _140 cases across 60 scenarios test whether agents preserve pending tasks after request changes and resume unfinished reports after interruptions._
- **[2026-10]** **τ-i18n** - τ-i18n: Evaluation across languages and beyond task completion. [![Website-Link][im-web]](https://taubench.com/) [![Code-GitHub][im-code]](https://github.com/sierra-research/tau2-bench) [![Blog-Link][im-blog]](https://sierra.ai/blog/tau-i18n) 🧩
  - _Extends τ-Voice to six languages including Mandarin with matched tasks, tools and policies. Scores completion, interaction and spoken generation quality separately._
- **[2026-09]** **τ-Entity (τ-Elicitation)** - τ-Elicitation: Benchmarking multi-turn entity extraction in voice agents. [![arXiv-2609.13602](https://img.shields.io/badge/arXiv--2609.13602-b31b1b.svg)](https://arxiv.org/abs/2609.13602) [![Code-GitHub][im-code]](https://github.com/sierra-research/tau2-bench) [![Blog-Link][im-blog]](https://sierra.ai/blog/tau-entity-can-voice-agents-get-the-details-right) [![Docs-Link][im-docs]](https://github.com/sierra-research/tau2-bench/blob/main/docs/elicitation.md) 🧩
  - _Released as τ-Entity. In 200 tasks across ten entity types, callers provide a missing value that agents must capture, verify and record exactly._
- **[2026-08] [ACM MM 2026]** **SFC-Bench** - Spoken Function Calling: A New Perspective on Spoken Language Understanding for Large Audio Language Models. [![arXiv-2608.05126](https://img.shields.io/badge/arXiv--2608.05126-b31b1b.svg)](https://arxiv.org/abs/2608.05126) [![Code-GitHub][im-code]](https://github.com/QwenAudio/FunResearch/tree/main/SpokenFC) [![Blog-Link][im-blog]](https://qwenaudio.github.io/en/blog/spokenfc/) 🧩
  - _7,078 examples cover 300 tools, with single- and multi-intent requests across one or more spoken turns. Tests include 68 tools held out from training._
- **[2026-07]** **VAmoS Bench** - VAmoS Bench: Voice Agent Simulation Bench. [![arXiv-2607.27453](https://img.shields.io/badge/arXiv--2607.27453-b31b1b.svg)](https://arxiv.org/abs/2607.27453) [![Website-Link][im-web]](https://veris.ai/leaderboard/vamos) [![Code-GitHub][im-code]](https://github.com/veris-ai/riley-agent) 🧩
  - _Veris grades tool calls and database changes in 100 simulated credit-card support scenarios. The released code implements the reference agent, Riley._
- **[2026-05] [TMLR]** **ToolVoice** - From Text to Voice: A Reproducible and Verifiable Framework for Evaluating Tool Calling LLM Agents. [![arXiv-2605.15104](https://img.shields.io/badge/arXiv--2605.15104-b31b1b.svg)](https://arxiv.org/abs/2605.15104) [![Code-GitHub][im-code]](https://github.com/talkiq/dialpad-ai-research/tree/main/toolvoice) 🧩
  - _Converts Confetti and When2Call to synthesized speech while preserving tool schemas and reference labels for paired text–audio comparisons._
- **[2026-05]** **EVA-Bench** - EVA-Bench: A New End-to-end Framework for Evaluating Voice Agents. [![arXiv-2605.13841](https://img.shields.io/badge/arXiv--2605.13841-b31b1b.svg)](https://arxiv.org/abs/2605.13841) [![Data-Link][im-data]](https://huggingface.co/datasets/ServiceNow-AI/eva-bench) 🧩
  - _Simulates spoken conversations between two agents to score both task accuracy and the quality of the interaction._
- **[2026-04]** **FDB-v3** - Full-Duplex-Bench-v3: Benchmarking Tool Use for Full-Duplex Voice Agents Under Real-World Disfluency. [![arXiv-2604.04847](https://img.shields.io/badge/arXiv--2604.04847-b31b1b.svg)](https://arxiv.org/abs/2604.04847) [![Website-Link][im-web]](https://daniellin94144.github.io/FDB-v3-demo/) [![Code-GitHub][im-code]](https://github.com/DanielLin94144/Full-Duplex-Bench) 🧩
  - _Tests tool use under disfluencies in 100 human-recorded scenarios. In 21 scenarios a mid-utterance correction requires the agent to revise tool arguments._
- **[2026-04]** **Audio2Tool** - Audio2Tool: Speak, Call, Act -- A Dataset for Benchmarking Speech Tool Use. [![arXiv-2604.22821](https://img.shields.io/badge/arXiv--2604.22821-b31b1b.svg)](https://arxiv.org/abs/2604.22821) [![Website-Link][im-web]](https://audio2tool.github.io/) [![Data-Link][im-data]](https://huggingface.co/datasets/RVtech/Audio2Tool) 🧩
  - _Tests spoken tool calls for cars, smart homes and wearables, varying noise, the number of intents and the complexity of requests._
- [⭐️] **[2026-03]** **τ-Voice** - τ-Voice: Benchmarking Full-Duplex Voice Agents on Real-World Domains. [![arXiv-2603.13686](https://img.shields.io/badge/arXiv--2603.13686-b31b1b.svg)](https://arxiv.org/abs/2603.13686) [![Code-GitHub][im-code]](https://github.com/sierra-research/tau2-bench) [![Blog-Link][im-blog]](https://sierra.ai/blog/tau-voice-benchmarking-real-time-voice-agents-on-real-world-tasks) 🧩
  - _A reactive TTS caller and agent exchange audio in 200 ms ticks with optional noise and telephony effects. Success is graded against database state on 278 service tasks._
- **[2025-10]** **VoiceAgentBench** - VoiceAgentBench: Are Voice Assistants ready for agentic tasks? [![arXiv-2510.07978](https://img.shields.io/badge/arXiv--2510.07978-b31b1b.svg)](https://arxiv.org/abs/2510.07978) [![Code-GitHub][im-code]](https://github.com/ola-krutrim/VoiceAgentBench) [![Data-Link][im-data]](https://huggingface.co/datasets/krutrim-ai-labs/VoiceAgentBench) 🧩
  - _Evaluates whether voice agents can reason over spoken requests and invoke the right tools._
- **[2025-10]** **AudioCRAG** - Stream RAG: Instant and Accurate Spoken Dialogue Systems with Streaming Tool Usage. [![arXiv-2510.02044](https://img.shields.io/badge/arXiv--2510.02044-b31b1b.svg)](https://arxiv.org/abs/2510.02044) 📄
  - _Stream RAG evaluates spoken retrieval with 1,862 synthesized queries and 618 human-recorded queries derived from CRAG._
- **[2025-08] [ICML 2026]** **BFCL Audio** - BFCL Audio: An Audio Function Calling Evaluation for Large Language Models. [![Website-Link][im-web]](https://icml.cc/virtual/2026/poster/61489) [![Code-GitHub][im-code]](https://github.com/ShishirPatil/gorilla) [![Blog-Link][im-blog]](https://www.salesforce.com/blog/bfcl-audio-benchmark/) 🧩
  - _The ICML benchmark evaluates function names and arguments on about 6,200 tasks using ASR transcripts or direct audio input._
- **[2025-07]** **StepEval-Audio-Toolcall** - StepFun audio tool-calling evaluation. [![Data-Link][im-data]](https://huggingface.co/datasets/stepfun-ai/StepEval-Audio-Toolcall) 🧩
  - _Positive and negative Chinese multi-turn dialogues test whether to call a tool, which of four tools to select and what arguments to pass._

<a id="bench-proactive"></a>
### Proactivity

- **[2026-11]** **Omni-Life** - Omni-Life: Benchmarking Omnimodal Real-Time AI Assistants in People's Daily Lives. [![arXiv-2611.02835](https://img.shields.io/badge/arXiv--2611.02835-b31b1b.svg)](https://arxiv.org/abs/2611.02835) [![Code-GitHub][im-code]](https://github.com/todayai-labs/omni-life) [![Data-Link][im-data]](https://huggingface.co/datasets/mengze-hong/omni-life) 🧩
  - _Among 400 real and synthetic videos, 103 require complete silence. Streaming intervention timing is scored separately from bilingual turn-based QA._
- **[2026-10]** **P3IBench** - From Perception to Prediction and Intervention: Benchmarking Proactive Video Assistants in Real-Life Scenarios. [![arXiv-2610.21568](https://img.shields.io/badge/arXiv--2610.21568-b31b1b.svg)](https://arxiv.org/abs/2610.21568) [![Data-Link][im-data]](https://huggingface.co/datasets/AstroCuibing/P3IBench) 🧩
  - _Tests perception, risk prediction and intervention timing in streaming video. The authors trained P3I-Assistant-4B on separate data._
- **[2026-10]** **Jarvis (Multi-Party)** - Jarvis: A Proactive Speech Agent for Multi-Party Conversations. [![arXiv-2610.07506](https://img.shields.io/badge/arXiv--2610.07506-b31b1b.svg)](https://arxiv.org/abs/2610.07506) 📄
  - _Document-grounded proactive multi-party speech agent that intervenes on epistemic breakdowns; distinct from the Amphion dual-system Jarvis harness._
- **[2026-10]** **InteractionBench** - InteractionBench: A Real-Time Interaction Benchmark for Streaming Video Systems. [![arXiv-2610.05775](https://img.shields.io/badge/arXiv--2610.05775-b31b1b.svg)](https://arxiv.org/abs/2610.05775) [![Website-Link][im-web]](https://www.enxinsong.com/projects/interactionbench/) [![Code-GitHub][im-code]](https://github.com/Espere-1119-Song/InteractionBench) [![Data-Link][im-data]](https://huggingface.co/datasets/InteractionBench/InteractionBench) 🧩
  - _1,060 items across 812 videos test response content, timing and silence. In 69 items the assistant must remain silent throughout._
- **[2026-09]** **LiveProBench** - LiveProBench: Can Streaming Video Models Really Interact Like Humans? [![arXiv-2609.12658](https://img.shields.io/badge/arXiv--2609.12658-b31b1b.svg)](https://arxiv.org/abs/2609.12658) [![Data-Link][im-data]](https://huggingface.co/datasets/v0yager33/LiveProBench) 🧩
  - _Six streaming-video subtasks test when to respond to a standing request and when to stay silent. The release contains 911 test examples._
- **[2026-09]** **DuplexAct-Bench** - DuplexAct-Bench: Broadening Full-Duplex Speech Evaluation toward Proactive Interaction across Diverse Behavioral Requirements. [![arXiv-2609.39446](https://img.shields.io/badge/arXiv--2609.39446-b31b1b.svg)](https://arxiv.org/abs/2609.39446) [![Code-GitHub][im-code]](https://github.com/Alita-xky/DuplexAct-Bench) [![Data-Link][im-data]](https://huggingface.co/datasets/KeyueXing/DuplexAct-Bench) 🧩
  - _Bilingual streaming tests of proactive behaviour. The December release contains 1,240 of 1,290 trials, excluding 50 Chinese backchannel trials. Distinct from DuplexAct._
- **[2026-05]** **OmniPro** - OmniPro: A Comprehensive Benchmark for Omni-Proactive Streaming Video Understanding. [![arXiv-2605.18577](https://img.shields.io/badge/arXiv--2605.18577-b31b1b.svg)](https://arxiv.org/abs/2605.18577) [![Data-Link][im-data]](https://huggingface.co/datasets/RuixiangZhao/OmniPro) 🧩
  - _Tests whether models monitor a video stream and respond when a specified condition is met._
- **[2026-04]** **ProVoice-Bench** - From Reactive to Proactive: Assessing the Proactivity of Voice Agents via ProVoice-Bench. [![arXiv-2604.15037](https://img.shields.io/badge/arXiv--2604.15037-b31b1b.svg)](https://arxiv.org/abs/2604.15037) [![Data-Link][im-data]](https://huggingface.co/datasets/overji/ProVoice-Bench) 🧩
  - _Combines audio and digital context in 1,182 cases testing implicit tool-use intent, topic triggers, fact-checking against records and environmental sound cues._
- **[2025-07]** **ProactiveVideoQA** - ProactiveVideoQA: A Comprehensive Benchmark Evaluating Proactive Interactions in Video Large Language Models. [![arXiv-2507.09313](https://img.shields.io/badge/arXiv--2507.09313-b31b1b.svg)](https://arxiv.org/abs/2507.09313) [![Data-Link][im-data]](https://huggingface.co/datasets/wangyueqian/ProactiveVideoQA) 🧩
  - _Video QA requiring timely proactive responses._

<a id="bench-omni"></a>
### Omni & Streaming Video

- **[2026-12]** **DuplexWorld-Omni** - DuplexWorld-Omni: Live benchmarking of full-duplex audio-visual agents on everyday tasks. [![arXiv-2612.14354](https://img.shields.io/badge/arXiv--2612.14354-b31b1b.svg)](https://arxiv.org/abs/2612.14354) [![Website-Link][im-web]](https://duplexworld.github.io/omni/) [![Code-GitHub][im-code]](https://github.com/duplexworld/duplexworld-benchmark/tree/main/omni) [![Data-Link][im-data]](https://huggingface.co/datasets/CentificResearchLab/duplex-world-omni) 🧩
  - _A simulated caller and five responsive audiovisual worlds support 360 three-stage tasks. The agent's actions change what it will see and hear next, unlike fixed video replay._
- **[2026-12]** **AV-DuplexBench** - AV-DuplexBench: Benchmarking Interaction Dynamics in Full-Duplex Audio-Visual Dialogue. [![arXiv-2612.11004](https://img.shields.io/badge/arXiv--2612.11004-b31b1b.svg)](https://arxiv.org/abs/2612.11004) [![Website-Link][im-web]](https://seerray-lab.github.io/AV-DuplexBench/) [![Code-GitHub][im-code]](https://github.com/SeerRay-Lab/AV-DuplexBench) [![Data-Link][im-data]](https://huggingface.co/datasets/SeerRay-Lab/AV_DuplexBench) 🧩
  - _Replays 845 clips with synthesized user speech. Nine tasks pair cues that should change behaviour with cues that should not, both during speech and during silence._
- **[2026-11]** **Omni-Life** - Omni-Life: Benchmarking Omnimodal Real-Time AI Assistants in People's Daily Lives. [![arXiv-2611.02835](https://img.shields.io/badge/arXiv--2611.02835-b31b1b.svg)](https://arxiv.org/abs/2611.02835) [![Code-GitHub][im-code]](https://github.com/todayai-labs/omni-life) [![Data-Link][im-data]](https://huggingface.co/datasets/mengze-hong/omni-life) 🧩
  - _Among 400 real and synthetic videos, 103 require complete silence. Streaming intervention timing is scored separately from bilingual turn-based QA._
- **[2026-10]** **P3IBench** - From Perception to Prediction and Intervention: Benchmarking Proactive Video Assistants in Real-Life Scenarios. [![arXiv-2610.21568](https://img.shields.io/badge/arXiv--2610.21568-b31b1b.svg)](https://arxiv.org/abs/2610.21568) [![Data-Link][im-data]](https://huggingface.co/datasets/AstroCuibing/P3IBench) 🧩
  - _Tests perception, risk prediction and intervention timing in streaming video. The authors trained P3I-Assistant-4B on separate data._
- **[2026-10]** **InteractionBench** - InteractionBench: A Real-Time Interaction Benchmark for Streaming Video Systems. [![arXiv-2610.05775](https://img.shields.io/badge/arXiv--2610.05775-b31b1b.svg)](https://arxiv.org/abs/2610.05775) [![Website-Link][im-web]](https://www.enxinsong.com/projects/interactionbench/) [![Code-GitHub][im-code]](https://github.com/Espere-1119-Song/InteractionBench) [![Data-Link][im-data]](https://huggingface.co/datasets/InteractionBench/InteractionBench) 🧩
  - _1,060 items across 812 videos test response content, timing and silence. In 69 items the assistant must remain silent throughout._
- **[2026-09]** **LiveProBench** - LiveProBench: Can Streaming Video Models Really Interact Like Humans? [![arXiv-2609.12658](https://img.shields.io/badge/arXiv--2609.12658-b31b1b.svg)](https://arxiv.org/abs/2609.12658) [![Data-Link][im-data]](https://huggingface.co/datasets/v0yager33/LiveProBench) 🧩
  - _Six streaming-video subtasks test when to respond to a standing request and when to stay silent. The release contains 911 test examples._
- **[2026-05]** **VideoFDB** - VideoFDB: Evaluating Full-Duplex Vision-Speech Capabilities in Conversational Agents. [![arXiv-2605.30256](https://img.shields.io/badge/arXiv--2605.30256-b31b1b.svg)](https://arxiv.org/abs/2605.30256) [![Data-Link][im-data]](https://huggingface.co/datasets/nvidia/video-full-duplex-benchmark) 🧩
  - _180 distinct video-call clips cover 11 verbal, nonverbal and mixed interaction patterns. NVIDIA reviews access requests for noncommercial evaluation only._
- **[2026-05]** **OmniPro** - OmniPro: A Comprehensive Benchmark for Omni-Proactive Streaming Video Understanding. [![arXiv-2605.18577](https://img.shields.io/badge/arXiv--2605.18577-b31b1b.svg)](https://arxiv.org/abs/2605.18577) [![Data-Link][im-data]](https://huggingface.co/datasets/RuixiangZhao/OmniPro) 🧩
  - _Tests whether models monitor a video stream and respond when a specified condition is met._
- **[2026-05]** **OmniInteract** - OmniInteract: Benchmarking Real-World Streaming Interaction for Real-Time Omnimodal Assistants. [![arXiv-2605.26485](https://img.shields.io/badge/arXiv--2605.26485-b31b1b.svg)](https://arxiv.org/abs/2605.26485) [![Data-Link][im-data]](https://huggingface.co/datasets/lucky-lance/OmniInteract) 🧩
  - _Agents must decide whether, when and how to respond to spoken queries and events in a continuous audio-visual stream without lookahead._
- **[2025-10]** **OmniVideoBench** - OmniVideoBench: Towards Audio-Visual Understanding Evaluation for Omni MLLMs. [![arXiv-2510.10689](https://img.shields.io/badge/arXiv--2510.10689-b31b1b.svg)](https://arxiv.org/abs/2510.10689) [![Data-Link][im-data]](https://huggingface.co/datasets/NJU-LINK/OmniVideoBench) 🧩
  - _Evaluates joint audio-visual reasoning in video. Dataset access is gated._
- **[2025-07]** **ProactiveVideoQA** - ProactiveVideoQA: A Comprehensive Benchmark Evaluating Proactive Interactions in Video Large Language Models. [![arXiv-2507.09313](https://img.shields.io/badge/arXiv--2507.09313-b31b1b.svg)](https://arxiv.org/abs/2507.09313) [![Data-Link][im-data]](https://huggingface.co/datasets/wangyueqian/ProactiveVideoQA) 🧩
  - _Video QA requiring timely proactive responses._
- **[2025-05]** **RTV-Bench** - RTV-Bench: Benchmarking MLLM Continuous Perception, Understanding and Reasoning through Real-Time Video. [![arXiv-2505.02064](https://img.shields.io/badge/arXiv--2505.02064-b31b1b.svg)](https://arxiv.org/abs/2505.02064) [![Data-Link][im-data]](https://huggingface.co/datasets/RTVBench/RTV-Bench) 🧩
  - _Realtime video assistant timing and content eval._
- **[2025-05]** **Daily-Omni** - Daily-Omni: Towards Audio-Visual Reasoning with Temporal Alignment across Modalities. [![arXiv-2505.17862](https://img.shields.io/badge/arXiv--2505.17862-b31b1b.svg)](https://arxiv.org/abs/2505.17862) [![Data-Link][im-data]](https://huggingface.co/datasets/liarliar/Daily-Omni) 🧩
  - _Everyday omni scenarios for AV assistants._
- **[2025-03] [CVPR 2025]** **OmniMMI** - OmniMMI: A Comprehensive Multi-modal Interaction Benchmark in Streaming Video Contexts. [![arXiv-2503.22952](https://img.shields.io/badge/arXiv--2503.22952-b31b1b.svg)](https://arxiv.org/abs/2503.22952) [![Website-Link][im-web]](https://omnimmi.github.io/) [![Data-Link][im-data]](https://huggingface.co/datasets/bigai-nlco/OmniMMI) 🧩
  - _CVPR 2025: state grounding, planning, alerting, turn-taking._
- **[2025-02]** **WorldSense** - WorldSense: Evaluating Real-world Omnimodal Understanding for Multimodal LLMs. [![arXiv-2502.04326](https://img.shields.io/badge/arXiv--2502.04326-b31b1b.svg)](https://arxiv.org/abs/2502.04326) [![Data-Link][im-data]](https://huggingface.co/datasets/honglyhly/WorldSense) 🧩
  - _Tests whether models integrate visual and audio evidence in real-world videos._
- **[2025-02] [ICLR 2025]** **SVBench** - SVBench: A Benchmark with Temporal Multi-Turn Dialogues for Streaming Video Understanding. [![arXiv-2502.10810](https://img.shields.io/badge/arXiv--2502.10810-b31b1b.svg)](https://arxiv.org/abs/2502.10810) [![Data-Link][im-data]](https://huggingface.co/datasets/yzy666/SVBench) 🧩
  - _Links questions across time to test long-context understanding in streaming video._
- **[2025-01] [CVPR 2025]** **OVO-Bench** - OVO-Bench: How Far is Your Video-LLMs from Real-World Online Video Understanding? [![arXiv-2501.05510](https://img.shields.io/badge/arXiv--2501.05510-b31b1b.svg)](https://arxiv.org/abs/2501.05510) [![Data-Link][im-data]](https://huggingface.co/datasets/JoeLeelyf/OVO-Bench) 🧩
  - _Online video understanding with temporal constraints._
- **[2024-12]** **AV-Odyssey** - AV-Odyssey Bench: Can Your Multimodal LLMs Really Understand Audio-Visual Information? [![arXiv-2412.02611](https://img.shields.io/badge/arXiv--2412.02611-b31b1b.svg)](https://arxiv.org/abs/2412.02611) [![Data-Link][im-data]](https://huggingface.co/datasets/AV-Odyssey/AV_Odyssey_Bench) 🧩
  - _Challenging audio-visual reasoning suite._
- **[2024-11]** **StreamingBench** - StreamingBench: Assessing the Gap for MLLMs to Achieve Streaming Video Understanding. [![arXiv-2411.03628](https://img.shields.io/badge/arXiv--2411.03628-b31b1b.svg)](https://arxiv.org/abs/2411.03628) [![Data-Link][im-data]](https://huggingface.co/datasets/mjuicem/StreamingBench) 🧩
  - _Causal streaming video understanding benchmark._
- **[2024-09]** **OmniBench** - OmniBench: Towards The Future of Universal Omni-Language Models. [![arXiv-2409.15272](https://img.shields.io/badge/arXiv--2409.15272-b31b1b.svg)](https://arxiv.org/abs/2409.15272) [![Data-Link][im-data]](https://huggingface.co/datasets/m-a-p/OmniBench) 🧩
  - _Tests joint reasoning across visual, acoustic and textual inputs._

<a id="bench-leaderboards"></a>
### Arenas & Leaderboards

- **[2026-08]** **TurnBench** - TurnBench: A Multi-Domain Benchmark for Turn-Taking Dynamics in Spoken Dialogue. [![arXiv-2608.25218](https://img.shields.io/badge/arXiv--2608.25218-b31b1b.svg)](https://arxiv.org/abs/2608.25218) [![Website-Link][im-web]](https://turnbench.sesame.com/#scoring-notice) [![Code-GitHub][im-code]](https://github.com/SesameAILabs/turnbench) [![HF-Dataset][im-dataset]](https://huggingface.co/datasets/mundo-ai/turn-benchmark-test) [![Blog-Link][im-blog]](https://www.sesame.com/journal/turnbench) [![Data-Link][im-data]](https://huggingface.co/datasets/mundo-ai/turn-benchmark-dev) 🧩
  - _About 30 hours of gated two-channel studio dialogue. December's v2 ranks by AUC at hidden decision points 200 ms after a speaker stops or a listener starts. Do not compare with v1 event recall._
- **[2026-08]** **AA Speech Agent Arena** - Artificial Analysis Speech Agent Arena. [![Website-Link][im-web]](https://artificialanalysis.ai/speech-to-speech/arena) [![Blog-Link][im-blog]](https://artificialanalysis.ai/articles/announcing-the-speech-agent-arena) 🔒
  - _Blind comparisons of live voice conversations yield preference Elo scores. Tool-use scenarios also report task success separately._
- **[2026-06]** **AA S2S Index** - Artificial Analysis Speech to Speech Index. [![Website-Link][im-web]](https://artificialanalysis.ai/speech-to-speech) [![Blog-Link][im-blog]](https://artificialanalysis.ai/articles/announcing-the-artificial-analysis-speech-to-speech-index) [![Docs-Link][im-docs]](https://artificialanalysis.ai/methodology/speech-to-speech-benchmarking) 🔒
  - _The December methodology gives equal weight to speech reasoning, agentic performance, arena preference and task success._
- **[2026-01] [ICASSP 2026]** **HumDial** - The ICASSP 2026 HumDial Challenge: Benchmarking Human-like Spoken Dialogue Systems in the LLM Era. [![arXiv-2601.05564](https://img.shields.io/badge/arXiv--2601.05564-b31b1b.svg)](https://arxiv.org/abs/2601.05564) [![Website-Link][im-web]](https://aslp-lab.github.io/HumDial-Challenge/) [![Code-GitHub][im-code]](https://github.com/ASLP-lab/Hum-Dial) 🧩
  - _Reports the tasks, data and results for the Emotional Intelligence and Full-Duplex Interaction tracks._
- **[2025-12]** **Scale AudioMC** - Scale AI Audio MultiChallenge leaderboard. [![Website-Link][im-web]](https://labs.scale.com/leaderboard/audiomc) 🔒
  - _Hosted leaderboard related to Audio MultiChallenge._
- **[2025-03] [ACL 2026]** **S2S-Arena** - S2S-Arena: Evaluating Paralinguistic Instruction Following in Speech-to-Speech Models. [![arXiv-2503.05085](https://img.shields.io/badge/arXiv--2503.05085-b31b1b.svg)](https://arxiv.org/abs/2503.05085) [![Data-Link][im-data]](https://huggingface.co/datasets/FreedomIntelligence/S2S-Arena) 🧩
  - _Compares spoken responses directly to test paralinguistic instruction following, including prosody, emotion and speaker traits, alongside semantic accuracy._
- **[2025-02]** **Talk Arena** - Mind the Gap! Static and Interactive Evaluations of Large Audio Models. [![arXiv-2502.15919](https://img.shields.io/badge/arXiv--2502.15919-b31b1b.svg)](https://arxiv.org/abs/2502.15919) [![Code-GitHub][im-code]](https://github.com/SALT-NLP/talk-arena) [![Blog-Link][im-blog]](https://huggingface.co/blog/WillHeld/talk-arena) 🧩
  - _People submit speech and compare anonymous text replies. The paper compares 7,500 pairwise votes against static benchmark rankings._
- **[2024-06] [NAACL 2025]** **AudioBench Leaderboard** - AudioBench: A Universal Benchmark for Audio Large Language Models. [![arXiv-2406.16020](https://img.shields.io/badge/arXiv--2406.16020-b31b1b.svg)](https://arxiv.org/abs/2406.16020) [![Website-Link][im-web]](https://huggingface.co/spaces/MERaLiON/AudioBench-Leaderboard) [![Code-GitHub][im-code]](https://github.com/AudioLLMs/AudioBench) 🧩
  - _Compares models on speech, acoustic scene and paralinguistic understanding. The original benchmark covers eight tasks across 26 datasets._

<a id="bench-method"></a>
### Evaluation Methodology

- **[2026-12]** **TurnBench Scoring Study** - TurnBench (v1) Can Be Solved Without Predicting Turn-Taking: Lessons for Turn-Taking Benchmarks. [![arXiv-2612.05869](https://img.shields.io/badge/arXiv--2612.05869-b31b1b.svg)](https://arxiv.org/abs/2612.05869) [![Website-Link][im-web]](https://turnbench.sesame.com/#scoring-notice) [![Code-GitHub][im-code]](https://github.com/gabriel-skantze/turnbench-shortcuts) 🧩
  - _A long scoring window can reward detecting a floor change after it happened. Fixed decision points with matching filters for positive and negative examples separate prediction from reaction._
- **[2026-10]** **Two-Resolution Context** - Diagnosing and Mitigating Long-Session Degradation in Full-Duplex Speech Models. [![arXiv-2610.34991](https://img.shields.io/badge/arXiv--2610.34991-b31b1b.svg)](https://arxiv.org/abs/2610.34991) [![Website-Link][im-web]](https://kimjunho333.github.io/dmlsd-fdsm/) [![Code-GitHub][im-code]](https://github.com/KIMJUNHO333/dmlsd-fdsm-code) 🧩
  - _Retains recent speech in full and compresses older context. A closed-loop simulator tracks responsiveness, spoken content and voice consistency across long sessions._
- **[2026-10]** **SteerablePlex** - SteerablePlex: Can We Steer Full-Duplex Models? [![arXiv-2610.12201](https://img.shields.io/badge/arXiv--2610.12201-b31b1b.svg)](https://arxiv.org/abs/2610.12201) 📄
  - _Actor-director harness with online instruction injection and GDPO; introduces SimIF-Bench for simulator instruction following._
- **[2026-10]** **DyaFDB** - Conversation Is a Two-Body Problem: Dyadic Evaluation of Full-Duplex Dialogue Models. [![arXiv-2610.08125](https://img.shields.io/badge/arXiv--2610.08125-b31b1b.svg)](https://arxiv.org/abs/2610.08125) [![Website-Link][im-web]](https://dyafdb.github.io/) [![Code-GitHub][im-code]](https://github.com/sungnyun/dyafdb) 🧩
  - _Two full-duplex models converse under assigned roles and both are scored. The main study recorded 7,560 conversations across 140 scenarios._
- **[2026-09]** **RTVA-Eval** - Evaluating Real-Time Voice Agents: A Survey from Component Quality to Grounded Outcomes. [![arXiv-2609.30798](https://img.shields.io/badge/arXiv--2609.30798-b31b1b.svg)](https://arxiv.org/abs/2609.30798) [![Code-GitHub][im-code]](https://github.com/shivamnegi92/voice-agent-eval-corpus) [![Data-Link][im-data]](https://github.com/shivamnegi92/voice-agent-eval-corpus/releases/tag/v1.2.0) 🧩
  - _Covers timing, recovery, multi-party conduct and grounded task outcomes. The November v1.2.0 release includes the annotated literature corpus, reporting template and validator._

<a id="datasets"></a>
## 💾 Datasets

Training and evaluation corpora for interactive speech: real dual-channel dialogue, synthetic duplex data, S2S instruction sets, and preprocessing pipelines.

<a id="data-real"></a>
### Recorded Speech & Dialogue Corpora

- **[2026-12] [NeurIPS 2026]** **SitCom** - SitCom: Scaling Egocentric Multi-Party Spoken Dialogue for Situated Communication Assistance. [![arXiv-2612.11378](https://img.shields.io/badge/arXiv--2612.11378-b31b1b.svg)](https://arxiv.org/abs/2612.11378) [![Website-Link][im-web]](https://hs-yn.github.io/SitCom/) [![Code-GitHub][im-code]](https://github.com/HS-YN/SitCom) [![Data-Link][im-data]](https://huggingface.co/datasets/yhytoto12/SitCom-Bench) 🧩
  - _Pairs 15,816 hours of spatially rendered dialogue with 144 hours of real recordings. SitCom-Bench has 4,173 human-validated questions, including queries based only on the conversation so far._
- **[2026-12]** **Manushya-7B / SAIL** - Manushya-7B: Full-Duplex Spoken Dialogue in Hindi. [![arXiv-2612.40799](https://img.shields.io/badge/arXiv--2612.40799-b31b1b.svg)](https://arxiv.org/abs/2612.40799) [![HF-Model][im-hf]](https://huggingface.co/LingoIITGN/Manushya-7B) [![Data-Link][im-data]](https://huggingface.co/datasets/LingoIITGN/SAIL) 🔓
  - _Moshi-style Hindi speech model. SAIL releases 1,000 of the 16,503 training hours, with speaker tracks separated from web conversations rather than recorded on separate microphones._
- **[2026-10]** **SmoothConv / DuplexConv** - SmoothConv and DuplexConv: Complementary Mandarin Multi-Party Conversational Speech Corpora for Speech Interaction. [![arXiv-2610.11150](https://img.shields.io/badge/arXiv--2610.11150-b31b1b.svg)](https://arxiv.org/abs/2610.11150) [![Code-GitHub][im-code]](https://github.com/qualialabsAI/SmoothConv-DuplexConv) [![HF-Dataset][im-dataset]](https://huggingface.co/datasets/qualialabsAI/DuplexConv) [![Data-Link][im-data]](https://huggingface.co/datasets/qualialabsAI/SmoothConv) 🧩
  - _Synchronized tracks for two to four Mandarin speakers. SmoothConv has 100 hours of human-verified annotations for evaluation; DuplexConv has 2,000 hours of automatically annotated speech for training._
- **[2026-08] [ACM MM 2026]** **WildTurn** - Enabling Proactive Spoken Turns via a Generalized Style-Aware Full-Duplex Framework. [![arXiv-2608.28630](https://img.shields.io/badge/arXiv--2608.28630-b31b1b.svg)](https://arxiv.org/abs/2608.28630) [![Blog-Link][im-blog]](https://qwenaudio.github.io/en/blog/turn-taking/) 📄
  - _About 2,981 hours of English speech labeled for turn-taking and backchannel styles, mostly face-to-face and phone recordings with a small synthetic component._
- **[2025-12]** **otoSpeech 280h** - otoSpeech-full-duplex-280h: Full-Duplex Conversational Speech Dataset. [![Data-Link][im-data]](https://huggingface.co/datasets/otoearth/otoSpeech-full-duplex-280h) 🧩
  - _280 hours of two-speaker English conversations recorded on separate tracks. The CC BY 4.0 download requires an access request._
- **[2025-11] [Findings of EMNLP 2025]** **InteractSpeech** - InteractSpeech: A Speech Dialogue Interaction Corpus for Spoken Dialogue Model. [![Website-Link][im-web]](https://aclanthology.org/2025.findings-emnlp.424/) [![Docs-Link][im-docs]](https://interactspeech.github.io/) [![Data-Link][im-data]](https://huggingface.co/datasets/1f/interactspeech) 🧩
  - _The corpus combines about 112 hours of synthesized English dialogue with 38 hours of real speech. The public dataset contains text, timing and interaction labels, not audio._
- **[2025-09]** **MagicHub Dual-Track Conversations** - Open-Source Full-Duplex Conversational Datasets for Natural and Interactive Speech Synthesis. [![arXiv-2509.04093](https://img.shields.io/badge/arXiv--2509.04093-b31b1b.svg)](https://arxiv.org/abs/2509.04093) [![Website-Link][im-web]](https://magichub.com/datasets/multi-stream-spontaneous-conversation-training-datasets_chinese/) [![Data-Link][im-data]](https://magichub.com/datasets/multi-stream-spontaneous-conversation-training-datasets_english/) 🧩
  - _Two corpora with 15 hours of spontaneous Chinese and English conversation in total. Each speaker was recorded on a separate track._
- **[2025-09]** **Easy Turn Trainset** - Easy Turn: Integrating Acoustic and Linguistic Modalities for Robust Turn-Taking in Full-Duplex Spoken Dialogue Systems. [![arXiv-2509.23938](https://img.shields.io/badge/arXiv--2509.23938-b31b1b.svg)](https://arxiv.org/abs/2509.23938) [![Code-GitHub][im-code]](https://github.com/ASLP-lab/Easy-Turn) [![Data-Link][im-data]](https://huggingface.co/datasets/ASLP-lab/Easy-Turn-Trainset) 🧩
  - _About 1,145 hours of recorded and synthesized speech with transcripts and four turn-state labels (complete, incomplete, backchannel, wait)._
- **[2025-08]** **EChat-200K** - OSUM-EChat: Enhancing End-to-End Empathetic Spoken Chatbot via Understanding-Driven Spoken Dialogue. [![arXiv-2508.09600](https://img.shields.io/badge/arXiv--2508.09600-b31b1b.svg)](https://arxiv.org/abs/2508.09600) 📄
  - _OSUM-EChat uses about 200,000 empathetic dialogues with synthesized and some recorded input speech. The dataset card provides no training files._
- **[2025-06]** **Seamless Interaction** - Seamless Interaction: Dyadic Audiovisual Motion Modeling and Large-Scale Dataset. [![arXiv-2506.22554](https://img.shields.io/badge/arXiv--2506.22554-b31b1b.svg)](https://arxiv.org/abs/2506.22554) [![Data-Link][im-data]](https://huggingface.co/datasets/facebook/seamless-interaction) 🧩
  - _Over 4,000 hours of face-to-face interactions capture both speech and nonverbal behavior._
- **[2024-07] [LREC 2026]** **J-CHAT** - J-CHAT: Japanese Large-scale Spoken Dialogue Corpus for Spoken Dialogue Language Modeling. [![arXiv-2407.15828](https://img.shields.io/badge/arXiv--2407.15828-b31b1b.svg)](https://arxiv.org/abs/2407.15828) [![Website-Link][im-web]](https://aclanthology.org/2026.lrec-1.444/) [![Data-Link][im-data]](https://huggingface.co/datasets/sarulab-speech/J-CHAT) 🧩
  - _76,000 hours of Japanese dialogue from YouTube and podcasts. Access requires agreement to noncommercial use under Article 30-4 of Japan's Copyright Act._
- **[2024-07] [SLT 2024]** **Emilia** - Emilia: An Extensive, Multilingual, and Diverse Speech Dataset for Large-Scale Speech Generation. [![arXiv-2407.05361](https://img.shields.io/badge/arXiv--2407.05361-b31b1b.svg)](https://arxiv.org/abs/2407.05361) [![Code-GitHub][im-code]](https://github.com/open-mmlab/Amphion) [![Data-Link][im-data]](https://huggingface.co/datasets/Amphion/Emilia-Dataset) 🧩
  - _The original Emilia corpus contains over 101,000 hours of in-the-wild recordings in six languages, filtered by Emilia-Pipe. Download requires accepting the access terms._
- **[2023-08]** **Expresso** - EXPRESSO: A Benchmark and Analysis of Discrete Expressive Speech Resynthesis. [![arXiv-2308.05725](https://img.shields.io/badge/arXiv--2308.05725-b31b1b.svg)](https://arxiv.org/abs/2308.05725) [![Data-Link][im-data]](https://speechbot.github.io/expresso/) 🧩
  - _Four actors recorded expressive read speech and improvised stereo dialogues in 26 styles. The dataset is licensed CC BY-NC 4.0._
- **[2023-03] [Science Advances]** **CANDOR** - The CANDOR corpus: Insights from a large multimodal dataset of naturalistic conversation. [![HF-Dataset][im-dataset]](https://huggingface.co/datasets/betterup/candor-tabular) [![Data-Link][im-data]](https://huggingface.co/datasets/betterup/candor-raw) 🧩
  - _Unscripted video calls between pairs of strangers. BetterUp requires approval for the recordings and tabular data._
- **[2022-07]** **DailyTalk** - DailyTalk: Spoken Dialogue Dataset for Conversational Text-to-Speech. [![arXiv-2207.01063](https://img.shields.io/badge/arXiv--2207.01063-b31b1b.svg)](https://arxiv.org/abs/2207.01063) [![Code-GitHub][im-code]](https://github.com/keonlee9420/DailyTalk) 🧩
  - _Two actors recorded 2,541 dialogues adapted from DailyDialog, retaining emotion, dialogue act and topic labels._
- **[2022-03]** **MagicData-RAMC** - Open Source MagicData-RAMC: A Rich Annotated Mandarin Conversational(RAMC) Speech Dataset. [![arXiv-2203.16844](https://img.shields.io/badge/arXiv--2203.16844-b31b1b.svg)](https://arxiv.org/abs/2203.16844) [![Data-Link][im-data]](https://www.openslr.org/123/) 🧩
  - _180 hours of manually transcribed spontaneous Mandarin conversation from 663 speakers, licensed CC BY-NC-ND 4.0._
- **[2005-01]** **AMI** - AMI Meeting Corpus. [![Website-Link][im-web]](https://groups.inf.ed.ac.uk/ami/corpus/) [![Data-Link][im-data]](https://groups.inf.ed.ac.uk/ami/download/) 🧩
  - _Multi-party meeting audio/video with annotations._
- **[2004-12]** **Fisher** - Fisher English Training Speech. [![Website-Link][im-web]](https://catalog.ldc.upenn.edu/LDC2005S13) [![Data-Link][im-data]](https://catalog.ldc.upenn.edu/LDC2004S13) 🧩
  - _Parts 1 and 2 contain 11,699 two-channel English telephone conversations in total. An LDC license is required._
- **[1997-08]** **Switchboard** - Switchboard-1 Release 2. [![Data-Link][im-data]](https://catalog.ldc.upenn.edu/LDC97S62) 🧩
  - _About 2,400 English telephone conversations with each speaker recorded on a separate channel. An LDC license is required._

<a id="data-synthetic"></a>
### Synthetic Duplex & S2S Data

- **[2026-12] [NeurIPS 2026]** **SitCom** - SitCom: Scaling Egocentric Multi-Party Spoken Dialogue for Situated Communication Assistance. [![arXiv-2612.11378](https://img.shields.io/badge/arXiv--2612.11378-b31b1b.svg)](https://arxiv.org/abs/2612.11378) [![Website-Link][im-web]](https://hs-yn.github.io/SitCom/) [![Code-GitHub][im-code]](https://github.com/HS-YN/SitCom) [![Data-Link][im-data]](https://huggingface.co/datasets/yhytoto12/SitCom-Bench) 🧩
  - _Pairs 15,816 hours of spatially rendered dialogue with 144 hours of real recordings. SitCom-Bench has 4,173 human-validated questions, including queries based only on the conversation so far._
- **[2026-12]** **EmiliaDuplex** - Multilingual Two-Channel Speech and Asynchronous Delegation Data for AmphionLive. [![Website-Link][im-web]](https://emiliaduplex.github.io/) [![HF-Dataset][im-dataset]](https://huggingface.co/datasets/AmphionLive/EmiliaDuplex-Compact) [![Data-Link][im-data]](https://huggingface.co/datasets/AmphionLive/EmiliaDuplex) 🧩
  - _About 55,800 hours generated and 46,500 kept for training. Ten-language delegation sessions align two speech tracks with pasted text, tool calls and progress reports. Compact retains only user audio._
- **[2026-08] [ACM MM 2026]** **WildTurn** - Enabling Proactive Spoken Turns via a Generalized Style-Aware Full-Duplex Framework. [![arXiv-2608.28630](https://img.shields.io/badge/arXiv--2608.28630-b31b1b.svg)](https://arxiv.org/abs/2608.28630) [![Blog-Link][im-blog]](https://qwenaudio.github.io/en/blog/turn-taking/) 📄
  - _About 2,981 hours of English speech labeled for turn-taking and backchannel styles, mostly face-to-face and phone recordings with a small synthetic component._
- **[2025-11] [Findings of EMNLP 2025]** **InteractSpeech** - InteractSpeech: A Speech Dialogue Interaction Corpus for Spoken Dialogue Model. [![Website-Link][im-web]](https://aclanthology.org/2025.findings-emnlp.424/) [![Docs-Link][im-docs]](https://interactspeech.github.io/) [![Data-Link][im-data]](https://huggingface.co/datasets/1f/interactspeech) 🧩
  - _The corpus combines about 112 hours of synthesized English dialogue with 38 hours of real speech. The public dataset contains text, timing and interaction labels, not audio._
- **[2025-10]** **UltraVoice** - UltraVoice: Scaling Fine-Grained Style-Controlled Speech Conversations for Spoken Dialogue Models. [![arXiv-2510.22588](https://img.shields.io/badge/arXiv--2510.22588-b31b1b.svg)](https://arxiv.org/abs/2510.22588) [![Data-Link][im-data]](https://huggingface.co/datasets/tutu0604/UltraVoice) 🧩
  - _Over 830 hours of synthetic speech with instructions for emotion, speed, volume, accent, language and combinations of styles._
- **[2025-09]** **Easy Turn Trainset** - Easy Turn: Integrating Acoustic and Linguistic Modalities for Robust Turn-Taking in Full-Duplex Spoken Dialogue Systems. [![arXiv-2509.23938](https://img.shields.io/badge/arXiv--2509.23938-b31b1b.svg)](https://arxiv.org/abs/2509.23938) [![Code-GitHub][im-code]](https://github.com/ASLP-lab/Easy-Turn) [![Data-Link][im-data]](https://huggingface.co/datasets/ASLP-lab/Easy-Turn-Trainset) 🧩
  - _About 1,145 hours of recorded and synthesized speech with transcripts and four turn-state labels (complete, incomplete, backchannel, wait)._
- **[2025-08]** **EChat-200K** - OSUM-EChat: Enhancing End-to-End Empathetic Spoken Chatbot via Understanding-Driven Spoken Dialogue. [![arXiv-2508.09600](https://img.shields.io/badge/arXiv--2508.09600-b31b1b.svg)](https://arxiv.org/abs/2508.09600) 📄
  - _OSUM-EChat uses about 200,000 empathetic dialogues with synthesized and some recorded input speech. The dataset card provides no training files._
- **[2025-04] [NAACL 2025]** **Behavior-SD** - Behavior-SD: Behaviorally Aware Spoken Dialogue Generation with Large Language Models. [![Website-Link][im-web]](https://aclanthology.org/2025.naacl-long.484/) [![Data-Link][im-data]](https://huggingface.co/datasets/yhytoto12/behavior-sd) 🧩
  - _2,164 hours of synthetic dialogue annotated for turn-taking, interruptions, fillers and backchannels._
- **[2024-09]** **VoiceAssistant-400K** - VoiceAssistant-400K speech question-answering dataset. [![Data-Link][im-data]](https://huggingface.co/datasets/gpt-omni/VoiceAssistant-400K) 🧩
  - _The released training split has 470,054 rows pairing question audio with text and SNAC-encoded answers._
- **[2024-09]** **InstructS2S-200K** - LLaMA-Omni: Seamless Speech Interaction with Large Language Models. [![arXiv-2409.06666](https://img.shields.io/badge/arXiv--2409.06666-b31b1b.svg)](https://arxiv.org/abs/2409.06666) [![Data-Link][im-data]](https://huggingface.co/datasets/ICTNLP/InstructS2S-200K) 🧩
  - _LLaMA-Omni used 200,000 synthesized examples based on Alpaca and UltraChat. The public release for LLaMA-Omni and LLaMA-Omni 2 also contains multi-turn dialogues._

<a id="data-pipelines"></a>
### Data Pipelines

- **[2026-03]** **Sommelier** - Sommelier: Scalable Open Multi-turn Audio Pre-processing for Full-duplex Speech Language Models. [![arXiv-2603.25750](https://img.shields.io/badge/arXiv--2603.25750-b31b1b.svg)](https://arxiv.org/abs/2603.25750) [![Code-GitHub][im-code]](https://github.com/naver-ai/sommelier) 🧩
  - _Uses speaker diarization, overlap handling and an ASR ensemble to curate multi-turn speech for duplex training._
- **[2024-04] [NeurIPS 2024]** **CoVoMix** - CoVoMix: Advancing Zero-Shot Speech Generation for Human-like Multi-talker Conversations. [![arXiv-2404.06690](https://img.shields.io/badge/arXiv--2404.06690-b31b1b.svg)](https://arxiv.org/abs/2404.06690) [![Code-GitHub][im-code]](https://github.com/vivian556123/NeurIPS2024-CoVoMix) 🧩
  - _Synthesizes overlapping dialogue from text via per-speaker semantic tokens and a flow-matching acoustic model. Code is available without trained weights._

<a id="building-blocks"></a>
## 🧱 Building Blocks (Boundary)

Components that interactive systems are built from—not full interaction models themselves. Included for navigation; not exhaustively surveyed.

<a id="bb-codec"></a>
### Speech Tokenizers & Codecs

- **[2026-01]** **Qwen3-TTS-Tokenizer** - Qwen3 TTS speech tokenizer. [![Code-GitHub][im-code]](https://github.com/QwenLM/Qwen3-TTS) [![HF-Model][im-hf]](https://huggingface.co/Qwen/Qwen3-TTS-Tokenizer-12Hz) 🔓
  - _The `Qwen3-TTS-Tokenizer-12Hz` checkpoint encodes speech at 12.5 frames per second using 16 codebooks._
- **[2025-03]** **BiCodec** - BiCodec single-stream speech codec for Spark-TTS. [![Code-GitHub][im-code]](https://github.com/SparkAudio/Spark-TTS) [![HF-Model][im-hf]](https://huggingface.co/SparkAudio/Spark-TTS-0.5B/tree/main/BiCodec) 🔓
  - _Spark-TTS uses a single stream with two token types: semantic tokens for content and fixed-length global tokens for speaker attributes._
- **[2025-02]** **X-Codec2** - X-Codec2 speech codec. [![HF-Model][im-hf]](https://huggingface.co/HKUSTAudio/xcodec2) 🔓
  - _Improved X-Codec family tokenizer for SLMs._
- **[2024-10]** **GLM-4-Voice tokenizer** - Tokenizer stack from GLM-4-Voice. [![Code-GitHub][im-code]](https://github.com/THUDM/GLM-4-Voice) [![HF-Model][im-hf]](https://huggingface.co/zai-org/glm-4-voice-tokenizer) 🔓
  - _Speech tokenizer released with GLM-4-Voice._
- [⭐️] **[2024-09]** **Mimi** - Moshi: a speech-text foundation model for real-time dialogue. [![arXiv-2410.00037](https://img.shields.io/badge/arXiv--2410.00037-b31b1b.svg)](https://arxiv.org/abs/2410.00037) [![Code-GitHub][im-code]](https://github.com/kyutai-labs/moshi) [![HF-Model][im-hf]](https://huggingface.co/kyutai/mimi) 🔓
  - _The cited Moshi report introduces Mimi, its causal streaming audio codec operating at 12.5 frames per second._
- **[2024-08]** **WavTokenizer** - Acoustic codec / tokenizer for speech LMs. [![Code-GitHub][im-code]](https://github.com/jishengpeng/WavTokenizer) [![HF-Model][im-hf]](https://huggingface.co/novateur/WavTokenizer) 🔓
  - _Compact wav tokenizer for generative speech models._
- **[2024-07]** **CosyVoice S3** - CosyVoice S3 speech tokenizer / codec. [![Code-GitHub][im-code]](https://github.com/FunAudioLLM/CosyVoice) [![HF-Model][im-hf]](https://huggingface.co/FunAudioLLM/CosyVoice-300M) 🔓
  - _Tokenizer component in the CosyVoice TTS lineage._
- **[2024-06]** **DASB** - DASB - Discrete Audio and Speech Benchmark. [![arXiv-2406.14294](https://img.shields.io/badge/arXiv--2406.14294-b31b1b.svg)](https://arxiv.org/abs/2406.14294) [![Website-Link][im-web]](https://poonehmousavi.github.io/DASB-website/) [![Code-GitHub][im-code]](https://github.com/speechbrain/benchmarks) 🧩
  - _SpeechBrain evaluation code and leaderboards for discrete tokens across speech, music and general audio tasks._
- **[2024-02]** **SNAC** - Multi-scale neural audio codec. [![Code-GitHub][im-code]](https://github.com/hubertsiuzdak/snac) [![HF-Model][im-hf]](https://huggingface.co/hubertsiuzdak/snac_24khz) 🔓
  - _Multi-resolution codec popular in open TTS/SLM stacks._
- **[2024-02]** **Codec-SUPERB** - Codec-SUPERB: An In-Depth Analysis of Sound Codec Models. [![arXiv-2402.13071](https://img.shields.io/badge/arXiv--2402.13071-b31b1b.svg)](https://arxiv.org/abs/2402.13071) [![Code-GitHub][im-code]](https://github.com/voidful/Codec-SUPERB) 🧩
  - _Benchmark suite for comparing speech codecs/tokenizers._
- **[2023-08]** **SpeechTokenizer** - SpeechTokenizer: Unified Speech Tokenizer for Speech Large Language Models. [![arXiv-2308.16692](https://img.shields.io/badge/arXiv--2308.16692-b31b1b.svg)](https://arxiv.org/abs/2308.16692) [![Code-GitHub][im-code]](https://github.com/ZhangXInFD/SpeechTokenizer) [![HF-Model][im-hf]](https://huggingface.co/OpenMOSS-Team/SpeechTokenizer) 🔓
  - _Supervised semantic + acoustic residual tokenization._
- **[2023-06]** **DAC** - Descript Audio Codec. [![Code-GitHub][im-code]](https://github.com/descriptinc/descript-audio-codec) [![HF-Model][im-hf]](https://huggingface.co/descript/dac_24khz) 🔓
  - _High-quality neural audio codec (Descript)._
- **[2022-10]** **EnCodec** - High Fidelity Neural Audio Compression. [![arXiv-2210.13438](https://img.shields.io/badge/arXiv--2210.13438-b31b1b.svg)](https://arxiv.org/abs/2210.13438) [![Code-GitHub][im-code]](https://github.com/facebookresearch/encodec) [![HF-Model][im-hf]](https://huggingface.co/facebook/encodec_24khz) 🔓
  - _Widely used RVQ audio codec baseline._

<a id="bb-tts"></a>
### Streaming TTS

- **[2026-10]** **MAI-Voice-2.1** - Microsoft MAI-Voice-2.1 and MAI-Voice-2.1-Flash. [![Blog-Link][im-blog]](https://microsoft.ai/news/our-first-streaming-transcription-model/) [![Docs-Link][im-docs]](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/mai-voices) 🔒
  - _Both models support 23 languages and gated instant voice cloning. Microsoft reports 150 ms latency for 45 seconds of audio with Flash, available via Azure Speech and Voice Live._
- **[2026-03]** **Voxtral TTS** - Voxtral TTS. [![arXiv-2603.25551](https://img.shields.io/badge/arXiv--2603.25551-b31b1b.svg)](https://arxiv.org/abs/2603.25551) [![HF-Model][im-hf]](https://huggingface.co/mistralai/Voxtral-4B-TTS-2603) [![Docs-Link][im-docs]](https://docs.mistral.ai/studio/audio/overview) 🔓
  - _Text-to-speech component, distinct from Voxtral Realtime transcription. The checkpoint is available for non-commercial use._
- **[2026-01]** **Qwen3-TTS** - Qwen3 text-to-speech models. [![Code-GitHub][im-code]](https://github.com/QwenLM/Qwen3-TTS) [![HF-Model][im-hf]](https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base) [![Blog-Link][im-blog]](https://qwen.ai/blog?id=qwen3tts-0115) 🔓
  - _The January 2026 release includes 0.6B and 1.7B streaming checkpoints. The 1.7B CustomVoice and VoiceDesign variants support instruction-based voice control._
- **[2025-12]** **VibeVoice-Realtime** - VibeVoice realtime TTS. [![Code-GitHub][im-code]](https://github.com/microsoft/VibeVoice) [![HF-Model][im-hf]](https://huggingface.co/microsoft/VibeVoice-Realtime-0.5B) 🔓
  - _VibeVoice-Realtime-0.5B accepts streaming text and synthesizes a single speaker, unlike the long-form multi-speaker variants._
- **[2025-09]** **FireRedTTS-2** - FireRedTeam TTS 2. [![Code-GitHub][im-code]](https://github.com/FireRedTeam/FireRedTTS2) [![HF-Model][im-hf]](https://huggingface.co/FireRedTeam/FireRedTTS2) 🔓
  - _TTS component in FireRedChat full-duplex stacks._
- **[2025-07]** **Kyutai TTS** - Kyutai streaming TTS models. [![Website-Link][im-web]](https://kyutai.org/next/tts) [![Code-GitHub][im-code]](https://github.com/kyutai-labs/delayed-streams-modeling) [![HF-Model][im-hf]](https://huggingface.co/kyutai/tts-1.6b-en_fr) 🔓
  - _The English/French model delays the audio stream relative to the text so it can start speaking before the entire text arrives._
- **[2025-05]** **EAR-TTS** - EAR TTS Streaming Synthesis for Duplex Pipelines. [![Code-GitHub][im-code]](https://github.com/NVIDIA/NeMo) [![Docs-Link][im-docs]](https://docs.nvidia.com/nemo/speech/nightly/speechlm2/models.html) 🧩
  - _Streaming TTS component used inside NeMo duplex speech pipelines._
- **[2025-03]** **Spark-TTS** - Spark-TTS: An Efficient LLM-Based Text-to-Speech Model with Single-Stream Decoupled Speech Tokens. [![arXiv-2503.01710](https://img.shields.io/badge/arXiv--2503.01710-b31b1b.svg)](https://arxiv.org/abs/2503.01710) [![Code-GitHub][im-code]](https://github.com/SparkAudio/Spark-TTS) [![HF-Model][im-hf]](https://huggingface.co/SparkAudio/Spark-TTS-0.5B) 🔓
  - _Spark-TTS combines BiCodec with Qwen2.5. Its public weights are licensed for noncommercial use only._
- **[2025-03]** **Sesame CSM** - Sesame Conversational Speech Model. [![Code-GitHub][im-code]](https://github.com/SesameAILabs/csm) [![HF-Model][im-hf]](https://huggingface.co/sesame/csm-1b) [![Blog-Link][im-blog]](https://www.sesame.com/journal/crossing-the-uncanny-valley-of-voice) 🧩
  - _CSM-1B was released March 13, 2025. Code is public; Hugging Face automatically grants access to the gated weights after sign-in and consent to share account information._
- **[2025-03]** **Orpheus** - Orpheus TTS / speech LM. [![Code-GitHub][im-code]](https://github.com/canopyai/Orpheus-TTS) [![HF-Model][im-hf]](https://huggingface.co/canopylabs/orpheus-3b-0.1-ft) 🧩
  - _Inference code is public. Hugging Face access to both pretrained and fine-tuned Orpheus 3B weights is gated, with automatic approval._
- **[2024-12]** **CosyVoice 2/3** - FunAudioLLM CosyVoice 2 and 3 streaming TTS. [![Code-GitHub][im-code]](https://github.com/FunAudioLLM/CosyVoice) [![HF-Model][im-hf]](https://huggingface.co/FunAudioLLM/CosyVoice2-0.5B) 🔓
  - _Strong open streaming/zero-shot TTS lineage._
- **[2024-10]** **F5-TTS** - F5-TTS flow-matching TTS. [![Code-GitHub][im-code]](https://github.com/SWivid/F5-TTS) [![HF-Model][im-hf]](https://huggingface.co/SWivid/F5-TTS) 🔓
  - _Popular open non-autoregressive TTS baseline._

<a id="bb-asr"></a>
### Streaming ASR

- **[2026-10]** **MAI-Transcribe-2-Streaming** - Microsoft MAI-Transcribe-2-Streaming. [![Blog-Link][im-blog]](https://microsoft.ai/news/our-first-streaming-transcription-model/) [![Docs-Link][im-docs]](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/mai-transcribe-2-streaming) 🔒
  - _Azure public preview for streaming transcription in 60 languages. At launch on October 1, Microsoft reported first partial transcripts in just over 100 ms._
- **[2026-02]** **Voxtral Realtime** - Mistral Voxtral Realtime streaming speech recognition. [![HF-Model][im-hf]](https://huggingface.co/mistralai/Voxtral-Mini-4B-Realtime-2602) [![Blog-Link][im-blog]](https://mistral.ai/news/voxtral-transcribe-2) 🔓
  - _Released February 4, 2026 as a 4B streaming transcription model with configurable delay, distinct from the batch Voxtral Mini Transcribe V2._
- **[2026-02]** **Moonshine v2** - Useful Sensors Moonshine v2 efficient ASR. [![Code-GitHub][im-code]](https://github.com/usefulsensors/moonshine) [![HF-Model][im-hf]](https://huggingface.co/moonshine-ai/moonshine-streaming-small) 🔓
  - _Edge-friendly open ASR models._
- **[2026-01]** **Qwen3-ASR** - Qwen3 automatic speech recognition. [![Code-GitHub][im-code]](https://github.com/QwenLM/Qwen3-ASR) [![HF-Model][im-hf]](https://huggingface.co/Qwen/Qwen3-ASR-1.7B) [![Blog-Link][im-blog]](https://qwen.ai/blog?id=qwen3asr) 🔓
  - _Both 0.6B and 1.7B checkpoints support streaming and offline speech recognition across 30 languages and 22 Chinese dialects._
- **[2026-01]** **Nemotron Speech Streaming** - NVIDIA Nemotron streaming speech recognition. [![Code-GitHub][im-code]](https://github.com/NVIDIA-NeMo/Speech) [![HF-Model][im-hf]](https://huggingface.co/nvidia/nemotron-speech-streaming-en-0.6b) 🔓
  - _NVIDIA streaming ASR / speech models for agents._
- **[2025-10]** **Deepgram Flux** - Deepgram Flux STT with integrated turn detection. [![Blog-Link][im-blog]](https://deepgram.com/blog/introducing-flux-conversational-speech-recognition) [![Docs-Link][im-docs]](https://developers.deepgram.com/docs/flux/feature-overview) 🔒
  - _Launched October 1, 2025. The same streaming model transcribes speech and detects turn endings from acoustic and semantic context._
- **[2025-06]** **Kyutai STT** - Kyutai streaming speech-to-text. [![Website-Link][im-web]](https://kyutai.org/next/stt) [![Code-GitHub][im-code]](https://github.com/kyutai-labs/delayed-streams-modeling) [![HF-Model][im-hf]](https://huggingface.co/kyutai/stt-1b-en_fr) 🔓
  - _The 1B English/French model includes semantic voice activity detection. The 2.6B streaming model is English-only._
- **[2025-01]** **FireRedASR** - FireRedTeam ASR models. [![Code-GitHub][im-code]](https://github.com/FireRedTeam/FireRedASR) [![HF-Model][im-hf]](https://huggingface.co/FireRedTeam/FireRedASR-AED-L) 🔓
  - _FireRedASR-AED-L weights were released January 24, 2025, followed by FireRedASR-LLM-L on February 17, before FireRedChat._
- **[2024-07]** **SenseVoice** - FunAudioLLM SenseVoice ASR. [![Code-GitHub][im-code]](https://github.com/FunAudioLLM/SenseVoice) [![HF-Model][im-hf]](https://huggingface.co/FunAudioLLM/SenseVoiceSmall) 🔓
  - _Multilingual ASR with emotion/event tags._
- **[2022-09]** **Whisper** - Robust Speech Recognition via Large-Scale Weak Supervision. [![arXiv-2212.04356](https://img.shields.io/badge/arXiv--2212.04356-b31b1b.svg)](https://arxiv.org/abs/2212.04356) [![Code-GitHub][im-code]](https://github.com/openai/whisper) [![HF-Model][im-hf]](https://huggingface.co/openai/whisper-large) 🔓
  - _Ubiquitous open ASR; streaming needs chunked/VAD wrappers._
- **[2022-06]** **Paraformer** - Paraformer: Fast and Accurate Parallel Transformer for Non-autoregressive End-to-End Speech Recognition. [![arXiv-2206.08317](https://img.shields.io/badge/arXiv--2206.08317-b31b1b.svg)](https://arxiv.org/abs/2206.08317) [![Code-GitHub][im-code]](https://github.com/modelscope/FunASR) [![HF-Model][im-hf]](https://huggingface.co/funasr/paraformer-zh) 🔓
  - _The June 2022 paper introduced non-autoregressive ASR with parallel decoding. FunASR provides the Chinese checkpoint._

<a id="bb-vad"></a>
### VAD & Turn Detection

- **[2026-12]** **Qwen-Audio-3.1-Jev-Tiny** - Qwen-Audio-Jev: A Unified Interface for Audio Decisions. [![arXiv-2610.21614](https://img.shields.io/badge/arXiv--2610.21614-b31b1b.svg)](https://arxiv.org/abs/2610.21614) [![Code-GitHub][im-code]](https://github.com/QwenAudio/Qwen-Audio-Jev) [![HF-Model][im-hf]](https://huggingface.co/FunAudioLLM/Qwen-Audio-3.1-Jev-Tiny) [![Blog-Link][im-blog]](https://qwenaudio.github.io/blog/qwen-audio-jev/) 🔓
  - _October report, Dec 3 weight announcement. Tiny supports streaming voice activity detection and rolling signal-to-noise estimates; it does not generate dialogue or speech._
- **[2026-12]** **Fish Audio ATD** - Fish Audio Automatic Turn Detection Technical Report. [![arXiv-2612.21921](https://img.shields.io/badge/arXiv--2612.21921-b31b1b.svg)](https://arxiv.org/abs/2612.21921) [![Code-GitHub][im-code]](https://github.com/fishaudio/fish-realtime) [![HF-Model][im-hf]](https://huggingface.co/fishaudio/realtime1-mini-atd) 🔓
  - _Reads 320 ms of caller audio plus a playback flag. An early endpoint can trigger a draft that is discarded if the caller resumes; backchannels are distinct from interruptions._
- **[2026-11]** **SAVA** - Semantic Acoustic Voice Activity: Streaming Speech and End-of-Turn Detection. [![Code-GitHub][im-code]](https://github.com/inworld-ai/sava) [![HF-Model][im-hf]](https://huggingface.co/inworld/sava) [![Blog-Link][im-blog]](https://inworld.ai/blog/introducing-sava) 🔓
  - _One streaming network estimates two separate probabilities, speech activity and turn completion, so a pause need not trigger a reply._
- **[2026-10]** **XTurnix** - XTurnix: Large-Scale Self-Supervised Turn Control through Two-State Binary Decisions. [![arXiv-2610.04400](https://img.shields.io/badge/arXiv--2610.04400-b31b1b.svg)](https://arxiv.org/abs/2610.04400) [![Code-GitHub][im-code]](https://github.com/xcc-zach/xturnix) [![HF-Model][im-hf]](https://huggingface.co/xcczach/xturnix-pt) 🔓
  - _Compact text turn controller with state-conditioned keep/start/stop actions, pretrained on 5.5M self-supervised examples._
- **[2026-10]** **VoxTurn** - VoxTurn: Answering Several Turn-Taking Questions in One Pass with One Model. [![arXiv-2610.21150](https://img.shields.io/badge/arXiv--2610.21150-b31b1b.svg)](https://arxiv.org/abs/2610.21150) [![Website-Link][im-web]](https://swagshaw.github.io/voxturn/) [![HF-Model][im-hf]](https://huggingface.co/AustinXiao/voxturn) [![Docs-Link][im-docs]](https://huggingface.co/AustinXiao/voxturn/blob/main/voxturn.py) 🧩
  - _Scores turn completion and interruption intent in one pass. The release includes inference code, LoRA weights, a projector and a scoring head; it downloads the open Qwen3-ASR backbone separately._
- **[2026-10]** **Tyger** - Tyger: Open-Weight Streaming ASR with Full-Duplex Turn Control. [![Website-Link][im-web]](https://www.nineninesix.ai/) [![Code-GitHub][im-code]](https://github.com/nineninesix-ai/tyger-s2s) [![HF-Model][im-hf]](https://huggingface.co/nineninesix/tyger) 🔓
  - _Nemotron streaming ASR plus a 14M causal GRU that classifies endpoint, barge-in, and backchannel every 80 ms; tyger-s2s is the accompanying local voice-agent stack._
- **[2026-08]** **X2-Turn** - X2-Turn: Frame-Synchronous Dual-Head Modeling for Joint Streaming ASR and Turn State Prediction. [![arXiv-2608.10878](https://img.shields.io/badge/arXiv--2608.10878-b31b1b.svg)](https://arxiv.org/abs/2608.10878) [![Code-GitHub][im-code]](https://github.com/X-Square-Robot/X2-Turn) [![HF-Model][im-hf]](https://huggingface.co/x-square-robot/X2-Turn-4B-0812) 🔓
  - _Streams Chinese and English transcripts and predicts silence, ongoing speech, turn completion or a backchannel every 80 ms._
- **[2026-04]** **TurnSense** - TurnSense and TurnSense 1.1: Three-Class Semantic Turn Detection for Chinese and English Speech Interaction. [![Code-GitHub][im-code]](https://github.com/Bairong-Xdynamics/TurnSense) [![HF-Model][im-hf]](https://huggingface.co/brgroup/TurnSense) 🔓
  - _Classifies input as complete, incomplete or invalid. Version 1.1 improves English turn detection; the host application decides whether to interrupt._
- **[2026-03]** **SoulX-Duplug** - SoulX-Duplug: Plug-and-Play Streaming State Prediction Module for Realtime Full-Duplex Speech Conversation. [![arXiv-2603.14877](https://img.shields.io/badge/arXiv--2603.14877-b31b1b.svg)](https://arxiv.org/abs/2603.14877) [![Code-GitHub][im-code]](https://github.com/Soul-AILab/SoulX-Duplug) [![HF-Model][im-hf]](https://huggingface.co/Soul-AILab/SoulX-Duplug-0.6B) 🔓
  - _Transcribes incoming speech chunks and signals when the system can take the turn. The plugin does not generate the spoken reply._
- **[2025-11]** **Parakeet-Realtime-EOU** - NVIDIA Parakeet realtime end-of-utterance. [![Code-GitHub][im-code]](https://github.com/NVIDIA-NeMo/Speech) [![HF-Model][im-hf]](https://huggingface.co/nvidia/parakeet_realtime_eou_120m-v1) 🔓
  - _Realtime EOU models in the NeMo / Parakeet line._
- **[2025-10]** **Deepgram Flux** - Deepgram Flux STT with integrated turn detection. [![Blog-Link][im-blog]](https://deepgram.com/blog/introducing-flux-conversational-speech-recognition) [![Docs-Link][im-docs]](https://developers.deepgram.com/docs/flux/feature-overview) 🔒
  - _Launched October 1, 2025. The same streaming model transcribes speech and detects turn endings from acoustic and semantic context._
- **[2025-09]** **Smart Turn v3** - Pipecat Smart Turn v3: Semantic End-of-Turn Detection. [![Code-GitHub][im-code]](https://github.com/pipecat-ai/smart-turn) [![HF-Model][im-hf]](https://huggingface.co/pipecat-ai/smart-turn-v3) [![Blog-Link][im-blog]](https://www.daily.co/blog/announcing-smart-turn-v3-with-cpu-inference-in-just-12ms/) 🔓
  - _A Whisper Tiny encoder estimates turn completion from up to eight seconds of audio. A separate VAD detects pauses._
- **[2025-09]** **EasyTurn** - Easy Turn: Integrating Acoustic and Linguistic Modalities for Robust Turn-Taking in Full-Duplex Spoken Dialogue Systems. [![arXiv-2509.23938](https://img.shields.io/badge/arXiv--2509.23938-b31b1b.svg)](https://arxiv.org/abs/2509.23938) [![Code-GitHub][im-code]](https://github.com/ASLP-lab/Easy-Turn) [![HF-Model][im-hf]](https://huggingface.co/ASLP-lab/Easy-Turn) 🔓
  - _Combines acoustic and linguistic cues to distinguish complete and incomplete turns, backchannels and requests to wait._
- **[2025-06]** **NAC Endpointer** - Streaming Endpointer for Spoken Dialogue using Neural Audio Codecs and Label-Delayed Training. [![arXiv-2506.07081](https://img.shields.io/badge/arXiv--2506.07081-b31b1b.svg)](https://arxiv.org/abs/2506.07081) 📄
  - _A streaming endpointer trained with delayed labels on neural audio codec features._
- **[2025-05]** **TEN VAD** - TEN Framework voice activity detection. [![Code-GitHub][im-code]](https://github.com/TEN-framework/ten-vad) [![HF-Model][im-hf]](https://huggingface.co/TEN-framework/ten-vad) 🔓
  - _VAD module in the TEN conversational framework._
- **[2025-03]** **SpeculativeETD** - Speculative End-Turn Detector for Efficient Speech Chatbot Assistant. [![arXiv-2503.23439](https://img.shields.io/badge/arXiv--2503.23439-b31b1b.svg)](https://arxiv.org/abs/2503.23439) 📄
  - _Collaborative on-device/server end-turn detection for duplex pipelines._
- **[2024-12]** **LiveKit Turn Detector** - LiveKit Turn Detector: Semantic Turn-Taking Model. [![Code-GitHub][im-code]](https://github.com/livekit/agents/tree/main/livekit-plugins/livekit-plugins-turn-detector) [![HF-Model][im-hf]](https://huggingface.co/livekit/turn-detector) [![Blog-Link][im-blog]](https://livekit.com/blog/using-a-transformer-to-improve-end-of-turn-detection) [![Docs-Link][im-docs]](https://docs.livekit.io/agents/logic/turns/turn-detector/) 🔓
  - _The open checkpoint predicts turn completion from transcripts. LiveKit deprecated this plugin in favor of a separate audio-based detector._
- [⭐️] **[2022-05]** **VAP** - Voice Activity Projection: Self-supervised Learning of Turn-taking Events. [![arXiv-2205.09812](https://img.shields.io/badge/arXiv--2205.09812-b31b1b.svg)](https://arxiv.org/abs/2205.09812) [![Website-Link][im-web]](https://github.com/ErikEkstedt/VAP/tree/main/example/checkpoints) [![Code-GitHub][im-code]](https://github.com/ErikEkstedt/VAP) 🔓
  - _Predicts future voice activity for turn-taking. The authors’ stereo implementation includes trained weights and takes one audio channel per speaker._
- **[2021-01]** **Silero VAD** - Silero Voice Activity Detection. [![Website-Link][im-web]](https://github.com/snakers4/silero-vad/tree/master/src/silero_vad/data) [![Code-GitHub][im-code]](https://github.com/snakers4/silero-vad) 🔓
  - _Default lightweight VAD in many voice-agent pipelines._

<a id="bb-aec"></a>
### AEC & Speaker Separation

- **[2025-09]** **FireRedChat pVAD** - FireRedChat personalized / duplex VAD. [![Code-GitHub][im-code]](https://github.com/FireRedTeam/FireRedChat) [![HF-Model][im-hf]](https://huggingface.co/FireRedTeam/FireRedChat-pvad) 🔓
  - _pVAD component for full-duplex self-hosted voice stacks._
- **[2025-07]** **Streaming Sortformer** - Streaming Sortformer: Speaker Cache-Based Online Speaker Diarization with Arrival-Time Ordering. [![arXiv-2507.18446](https://img.shields.io/badge/arXiv--2507.18446-b31b1b.svg)](https://arxiv.org/abs/2507.18446) [![Code-GitHub][im-code]](https://github.com/NVIDIA-NeMo/Speech) [![HF-Model][im-hf]](https://huggingface.co/nvidia/diar_streaming_sortformer_4spk-v2) 🔓
  - _Labels who spoke when in a stream, returning speaker IDs and time intervals rather than separate audio tracks._
- **[2024-09] [Interspeech'24]** **WeSep** - WeSep: A Scalable and Flexible Toolkit Towards Generalizable Target Speaker Extraction. [![arXiv-2409.15799](https://img.shields.io/badge/arXiv--2409.15799-b31b1b.svg)](https://arxiv.org/abs/2409.15799) [![Website-Link][im-web]](https://www.modelscope.cn/datasets/wenet/wesep_pretrained_models) [![Code-GitHub][im-code]](https://github.com/wenet-e2e/wesep) 🔓
  - _Target speaker extraction from overlapping speech. The linked BSRNN weights are for the 2024 audio-only recipe, not every model in the toolkit._
- **[2011-05]** **WebRTC APM** - WebRTC Audio Processing Module (AEC/NS/AGC). [![Website-Link][im-web]](https://lists.w3.org/Archives/Public/public-webrtc/2011May/0022.html) [![Code-Link][im-source]](https://webrtc.googlesource.com/src/+/refs/heads/main/modules/audio_processing/) [![Docs-Link][im-docs]](https://webrtc.googlesource.com/src/+/refs/heads/main/modules/audio_processing/g3doc/audio_processing_module.md) 🧩
  - _The date marks the WebRTC source release. APM provides echo cancellation, noise suppression and automatic gain control, also usable outside WebRTC._

<a id="bb-serving"></a>
### Serving & Transport

- **[2026-06]** **SGLang-Omni** - SGLang serving for omni / speech models. [![Website-Link][im-web]](https://pypi.org/project/sglang-omni/) [![Code-GitHub][im-code]](https://github.com/sgl-project/sglang-omni) [![Blog-Link][im-blog]](https://www.sglang.io/blog/omni-interactive-runtime) 🧩
  - _SGLang runtime used for fast omni/speech serving._
- **[2025-11]** **vLLM-Omni** - vLLM-Omni Technical Report: A Unified Serving Runtime for Omni-Modality Generation. [![arXiv-2610.09307](https://img.shields.io/badge/arXiv--2610.09307-b31b1b.svg)](https://arxiv.org/abs/2610.09307) [![Code-GitHub][im-code]](https://github.com/vllm-project/vllm-omni) [![Blog-Link][im-blog]](https://vllm.ai/blog/2025-11-30-vllm-omni) 🧩
  - _The team released the multimodal serving runtime on November 30, 2025 and published the technical report on October 7, 2026._
- **[2025-09]** **NeMo Voice Agent** - NVIDIA NeMo voice agent recipes / runtime. [![Code-GitHub][im-code]](https://github.com/NVIDIA-NeMo/labs-Voice-Agent) [![Docs-Link][im-docs]](https://docs.nvidia.com/nemo/labs-voice-agent/about/release-notes) 🧩
  - _A Pipecat-based runtime for streaming ASR, diarization, LLM inference and TTS. First released in September 2025, it moved to a standalone repository in August 2026._
- **[2025-05]** **NeMo SpeechLM2 Duplex** - NeMo SpeechLM2: SALM, DuplexS2S, DuplexSTT and EAR TTS Recipes. [![Code-GitHub][im-code]](https://github.com/NVIDIA/NeMo) [![Docs-Link][im-docs]](https://docs.nvidia.com/nemo/speech/nightly/speechlm2/models.html) 🧩
  - _NeMo recipes for duplex S2S/STT pipelines and speech-language agents._
- **[2025-02]** **FastRTC** - FastRTC: Interactive Audio/Video Transport for Agents. [![Code-GitHub][im-code]](https://github.com/gradio-app/fastrtc) 🧩
  - _Interactive audio/video transport and callback layer for voice agents._
- **[2024-09]** **moshi-server** - Kyutai Moshi realtime server. [![Code-GitHub][im-code]](https://github.com/kyutai-labs/moshi) 🧩
  - _Official Moshi server for full-duplex sessions._
- **[2024-08]** **TEN** - TEN Framework / TEN Agent: Realtime Multimodal Agents. [![Code-GitHub][im-code]](https://github.com/TEN-framework/ten-framework) 🧩
  - _Composable realtime multimodal agent framework and reference agents._
- **[2024-05]** **Pipecat** - Pipecat: Composable Realtime Voice & Multimodal Agent Framework. [![Code-GitHub][im-code]](https://github.com/pipecat-ai/pipecat) [![Docs-Link][im-docs]](https://docs.pipecat.ai/overview/introduction) 🧩
  - _Composable pipeline framework for realtime voice and multimodal agents._
- **[2021-07]** **LiveKit** - LiveKit WebRTC Server and Realtime Transport. [![Code-GitHub][im-code]](https://github.com/livekit/livekit) [![Docs-Link][im-docs]](https://docs.livekit.io/transport/) 🧩
  - _Carries audio, video and data between participants. The separate Agents SDK orchestrates voice pipelines._

<a id="bb-audio-understanding"></a>
### Audio Understanding (Speech→Text)

- **[2026-10]** **Apriel Voice 27B Preview** - Apriel Voice 27B Preview: An Open Model for Speech, Reasoning, and Tool Use. [![arXiv-2610.40738](https://img.shields.io/badge/arXiv--2610.40738-b31b1b.svg)](https://arxiv.org/abs/2610.40738) [![HF-Model][im-hf]](https://huggingface.co/ServiceNow-AI/Apriel-Voice-27B-preview) 🔓
  - _Maps speech into a Gemma 4 backbone and generates text or structured tool calls. Turn control and speech synthesis remain application responsibilities._
- **[2026-06]** **Audio-Interaction** - Audio Interaction Model. [![arXiv-2606.05121](https://img.shields.io/badge/arXiv--2606.05121-b31b1b.svg)](https://arxiv.org/abs/2606.05121) [![Website-Link][im-web]](https://xzf-thu.github.io/Audio-Interaction/) [![Code-GitHub][im-code]](https://github.com/xzf-thu/Audio-Interaction) [![HF-Model][im-hf]](https://huggingface.co/zhifeixie/AudioInteraction) [![Data-Link][im-data]](https://huggingface.co/datasets/zhifeixie/StreamAudio-2M) 🔓
  - _The streaming backbone used in EIP chooses silence or a text response from successive audio chunks. Standalone output is text, not synthesized speech._
- **[2025-11]** **Step-Audio-R1** - Step-Audio-R1 Technical Report. [![arXiv-2511.15848](https://img.shields.io/badge/arXiv--2511.15848-b31b1b.svg)](https://arxiv.org/abs/2511.15848) [![Code-GitHub][im-code]](https://github.com/stepfun-ai/Step-Audio-R1) [![HF-Model][im-hf]](https://huggingface.co/stepfun-ai/Step-Audio-R1) 🧩
  - _The original R1 returns text from speech or text input and requires accepting access conditions. The later R1.1 checkpoint is linked under Mind-Paced Speaking._
- **[2025-10]** **Mind-Paced Speaking / Step-Audio R1.1** - Mind-Paced Speaking: A Dual-Brain Approach to Real-Time Reasoning in Spoken Language Models. [![arXiv-2510.09592](https://img.shields.io/badge/arXiv--2510.09592-b31b1b.svg)](https://arxiv.org/abs/2510.09592) [![Code-GitHub][im-code]](https://github.com/stepfun-ai/Step-Audio-R1) [![HF-Model][im-hf]](https://huggingface.co/stepfun-ai/Step-Audio-R1.1) 🔓
  - _Formulation and articulation share LLM weights. The Step-Audio R1.1 checkpoint released in January 2026 takes audio or text and outputs text; speech playback needs separate TTS._
- **[2025-07]** **Audio Flamingo 3** - NVIDIA Audio Flamingo 3. [![Code-GitHub][im-code]](https://github.com/NVIDIA/audio-flamingo) [![HF-Model][im-hf]](https://huggingface.co/nvidia/audio-flamingo-3) 🔓
  - _Audio understanding LALM from NVIDIA._
- **[2025-02]** **Phi-4 Multimodal** - Microsoft Phi-4 Multimodal. [![HF-Model][im-hf]](https://huggingface.co/microsoft/Phi-4-multimodal-instruct) 🔓
  - _Small multimodal model with audio understanding._
- **[2025-02]** **Ola** - Ola omni / audio understanding model. [![Code-GitHub][im-code]](https://github.com/Ola-Omni/Ola) [![HF-Model][im-hf]](https://huggingface.co/THUdyh/Ola-7b) 🔓
  - _Open omni-style understanding model used in AV stacks._
- **[2024-12]** **Megrez-3B-Omni** - Megrez Omni audio-visual understanding. [![Code-GitHub][im-code]](https://github.com/infinigence/Infini-Megrez-Omni) [![HF-Model][im-hf]](https://huggingface.co/Infinigence/Megrez-3B-Omni) 🔓
  - _Omni understanding model from Megrez line._
- **[2024-10]** **Ichigo** - Ichigo. [![Code-GitHub][im-code]](https://github.com/homebrewltd/ichigo) [![HF-Model][im-hf]](https://huggingface.co/Menlo/Ichigo-llama3.1-s-instruct-v0.4) 🔓
  - _Outputs text; needs a separate TTS to close the speech loop._
- **[2024-07]** **Qwen2-Audio** - Qwen2-Audio Technical Report. [![arXiv-2407.10759](https://img.shields.io/badge/arXiv--2407.10759-b31b1b.svg)](https://arxiv.org/abs/2407.10759) [![Code-GitHub][im-code]](https://github.com/QwenLM/Qwen2-Audio) [![HF-Model][im-hf]](https://huggingface.co/Qwen/Qwen2-Audio-7B) 🔓
  - _Strong open audio→text LALM baseline._
- **[2024-06]** **Ultravox** - Ultravox speech-aware LLM (understanding). [![Code-GitHub][im-code]](https://github.com/fixie-ai/ultravox) [![HF-Model][im-hf]](https://huggingface.co/fixie-ai/ultravox-v0_2) 🔓
  - _Speech→text LLM often paired with external TTS._
- **[2023-10]** **SLAM-LLM** - SLAM-LLM / SLAM-Omni research framework. [![Code-GitHub][im-code]](https://github.com/X-LANCE/SLAM-LLM) 🧩
  - _A collection of recipes; it cannot be labeled as a single finished full-duplex checkpoint._
- **[2023-10]** **SALMONN** - SALMONN: Towards Generic Hearing Abilities for Large Language Models. [![arXiv-2310.13289](https://img.shields.io/badge/arXiv--2310.13289-b31b1b.svg)](https://arxiv.org/abs/2310.13289) [![Code-GitHub][im-code]](https://github.com/bytedance/SALMONN) [![HF-Model][im-hf]](https://huggingface.co/tsinghua-ee/SALMONN-7B) 🔓
  - _Early influential open audio LLM (ByteDance)._

<a id="bb-platforms"></a>
### Hosted Voice Agent Platforms

- **[2025-06]** **Cartesia Line** - Cartesia Line Voice Agent SDK. [![Code-GitHub][im-code]](https://github.com/cartesia-ai/line) [![Docs-Link][im-docs]](https://docs.cartesia.ai/line/sdk/overview) 🧩
  - _SDK where background tools survive interruptions during speech._
- **[2025-05]** **Azure Voice Live** - Microsoft Azure Voice Live API. [![Blog-Link][im-blog]](https://devblogs.microsoft.com/foundry/whats-new-in-microsoft-foundry-ignite-2026/) [![Docs-Link][im-docs]](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/voice-live-how-to) 🔒
  - _Foundry voice agents reached GA in November. The separate `microsoft-realtime-flash-1` preview accepts speech and text and renders output via Azure TTS; it is not MAI Realtime 1._
- **[2025-03]** **Agora Conversational AI** - Agora conversational AI / RTC agent toolkit. [![Docs-Link][im-docs]](https://docs.agora.io/en/ai) 🔒
  - _RTC-native conversational AI building blocks._
- **[2024-11]** **Twilio ConversationRelay** - Twilio ConversationRelay voice AI connector. [![Docs-Link][im-docs]](https://www.twilio.com/docs/voice/conversationrelay) 🔒
  - _Twilio telephony relay into LLM/voice pipelines._
- **[2024-11]** **ElevenAgents** - ElevenLabs conversational / agent platform. [![Docs-Link][im-docs]](https://elevenlabs.io/docs/eleven-agents/overview) 🔒
  - _ElevenLabs agents for conversational voice apps._
- **[2024-09]** **Deepgram Voice Agent** - Deepgram Voice Agent API. [![Website-Link][im-web]](https://deepgram.com/blog/voice-agent-api-generally-available) [![Blog-Link][im-blog]](https://deepgram.com/blog/introducing-ai-voice-agent-api) [![Docs-Link][im-docs]](https://developers.deepgram.com/docs/voice-agent-llm-models) 🔒
  - _Early access began September 19, 2024; GA followed June 16, 2025. The STT–LLM–TTS pipeline supports managed LLMs or a custom reasoning endpoint._
- **[2024-08]** **Volcano RTC AI** - ByteDance Volcano Engine RTC AI. [![Docs-Link][im-docs]](https://docs.volcengine.com/docs/real-time-communication/integrate-end-to-end-real-time-speech-llm?lang=zh) 🔒
  - _Volcano RTC AI for realtime conversational experiences._
- **[2024-05]** **Tencent TRTC AI** - Tencent TRTC conversational AI. [![Docs-Link][im-docs]](https://trtc.io/document/conversational-ai-overview?product=conversationalai) 🔒
  - _Tencent real-time communication AI agent features._
- **[2024-02]** **Retell** - Retell AI phone voice agents. [![Docs-Link][im-docs]](https://docs.retellai.com/get-started/quick-start) 🔒
  - _Phone-centric voice agent platform with tool calling._
- **[2023-11]** **Vapi** - Vapi hosted voice agent platform. [![Docs-Link][im-docs]](https://docs.vapi.ai/quickstart/introduction) 🔒
  - _Orchestrates STT/LLM/TTS or realtime providers for phone/web._


---

## ✍️ Citation

If you find this list useful, please cite:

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

## 🤝 Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). PRs welcome—especially new dual-system / harness / benchmark entries with verified links and openness status.

Rebuild READMEs after editing YAML:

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
Made with ❤️ for the interactive speech & omni community · <a href="README_zh.md">中文版</a>
</p>
