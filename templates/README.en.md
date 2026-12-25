# Awesome Interactive Model

<p align="center">
  <img src="assets/banner.png" alt="Awesome Interactive Model" width="100%"/>
</p>

<div align="center">

[![Awesome](https://awesome.re/badge.svg)](https://awesome.re)
[![PRs welcome](https://img.shields.io/badge/PRs-welcome-1B7DB2.svg)](CONTRIBUTING.md)
[![License: CC0-1.0](https://img.shields.io/badge/License-CC0_1.0-49566B.svg)](LICENSE)

How do **voice and Omni models** take turns, coordinate thinking and speaking, and act on requests?<br>
**{{AUTO_ENTRY_COUNT}} curated entries** · Sources last reviewed {{AUTO_AS_OF}}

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

{{AUTO_TOC}}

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
4. An **Industry Landscape** with dates and verified deprecations (as of {{AUTO_AS_OF}}).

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

{{AUTO_STATS}}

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

{{AUTO_SECTIONS}}

---

## ✍️ Citation

If you find this list useful, please cite:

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
