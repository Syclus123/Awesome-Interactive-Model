# Interactive Models for Voice and Omni Agents: A Concise Report

**As of:** 2026-12-25<br>
**Companion list:** [Awesome Interactive Model](../README.md) · [中文版](survey_zh.md)

This note accompanies the curated list. It is a concise report: opinionated about taxonomy, deliberately short on exhaustive paper reviews, and aligned with the position that **categories are compositional roles, not an evolution ladder**.

---

## 1. What counts as an Interactive Model?

We treat **interaction** as the joint control of three quantities:

1. **Content** — what to say or act.
2. **Timing** — when to speak, listen, backchannel, barge in, or stay silent.
3. **Task state** — how an underlying task progresses (tools, memory, physical action).

A system that only streams TTS after a complete user utterance is *streaming*, not necessarily *interactive* in this sense. Conversely, a cascade with a strong turn detector can be highly interactive without being end-to-end.

**Omni** here means audio–vision (and usually text) sharing one interaction timeline. Speech-only systems are included when they innovate on timing or task control.

---

## 2. Timeline of paradigms (compressed)

| Period | What changed | Representative signals |
|--------|--------------|------------------------|
| ≤2023 | Spoken generation and two-speaker dialogue modeling | SpeechGPT, AudioPaLM, dGSLM |
| 2024 | Different ways to handle concurrent input | Moshi models both audio streams; MiniCPM-Duplex multiplexes text. GPT-4o Advanced Voice uses native audio but discrete turns. |
| 2025 | Omni generation, reasoning during speech and tool use | Qwen2.5-Omni, STITCH, SHANKS, Step-Audio 2, KAME |
| 2026 H1 | Duplex front-ends integrate retrieval and delegation | MoshiRAG, TML-Interaction-Small, DuplexOmni |
| 2026 Q3 | Voice front-ends delegate longer tasks | GPT-Live-1 API GA, Realtime-Venus, Gander, Qwen-Audio-Agent |
| 2026 Q4 | Agents revise work in flight, decide when to report results and act on screens | Jarvis, AmphionLive, X-Live, Inkling Interaction, MiniSkydive |

These approaches coexist. For example, [Eleven Realtime](https://elevenlabs.io/blog/realtime) presents one speech-to-speech model ID for a cascade, while [Deepgram Think-Live](https://developers.deepgram.com/docs/voice-agent-think-live) runs a conversation model alongside a reasoning LLM inside a cascade. Neither the number of endpoints nor the number of models tells us who controls the floor.

---

## 3. Design axes

### 3.1 Who controls timing?

- **Engineered:** VAD, end-of-turn classifiers, FSMs, barge-in policies outside the LM.
- **Learned:** multi-stream codecs, time-division / chunk interleaving, state tokens (`speak` / `listen` / `wait`).

An engineered system can use a learned controller. [Fish Audio ATD](https://arxiv.org/abs/2612.21921), for instance, can trigger a draft and discard it if the caller resumes. The distinction is whether that controller sits outside the response model. If an API documents simultaneous listening and speaking but not how the streams synchronize, we record [the behaviour only](../README.md#duplex-documented).

### 3.2 How are thinking and speaking scheduled?

| Pattern | Sketch | Typical home |
|---------|--------|--------------|
| Think-then-speak | Finish user turn → reason → reply | Turn-based SLMs / Omni |
| Think-while-listen/speak | Use listen/speak time for causal compute in one timeline | STITCH, SHANKS, CT-SDLM, Mini-Omni-Reasoner |
| Async dual-system | Fast front-end + slow back-end with injection | Brain–cerebellum products & open stacks |

### 3.3 What can the model affect?

Speech-only → tools / RAG / UI actions (**harness**) → physical actuators (**embodied**). Agentic capability is orthogonal to duplex: a half-duplex model can be deeply agentic; a duplex model can refuse tools.

### 3.4 Modality

Streaming vision can support [question answering](../README.md#streaming-video-qa) without autonomous intervention. [ReKV](https://arxiv.org/abs/2503.00540) retrieves relevant video history when asked. A proactive system also needs to decide whether and when to speak without a new prompt.

---

## 4. Paradigm comparison (not a ranking)

### 4.1 Turn-based speech & Omni LLMs

Native audio describes the input and output path, not the turn policy. [OpenAI's comparison](https://openai.com/index/introducing-gpt-live/) describes Advanced Voice as a single audio model that still operated in discrete turns. [DrVoice](https://arxiv.org/html/2506.09349) generates **text and speech** in parallel, not **user and assistant** streams. Likewise, [Llama-Mimi](https://arxiv.org/abs/2509.14882) flattens codec levels for speech continuation; multiple codebooks are not multiple speakers.

### 4.2 Full-duplex (engineered vs learned)

We use the [FD-SLM survey](https://arxiv.org/abs/2509.14515) distinction between engineered and learned synchronization, and describe the control mechanism separately from the model topology, as motivated by [DuplexSurvey](https://arxiv.org/abs/2606.19453):

- **Engineered sync** — controller or cascade (Neural-FSM, FlexDuo, FireRedChat, Unmute…).
- **Learned multi-stream** — Moshi, dGSLM, PersonaPlex and [LSLM](https://arxiv.org/abs/2408.02622). LSLM fuses listening and speaking channels simultaneously; its interruption token ends speech, not a time slice.
- **Learned time-division, chunks or state tokens** — MiniCPM-Duplex, MiniCPM-o 4.5, OmniFlatten, SALMONN-omni and BayLing-Duplex.

**What did the authors release?** [Haru-4B](https://huggingface.co/higurashi-ai/Haru-4B) predicts continuous speech latents. [Duplex-Qwen3-4B](https://arxiv.org/abs/2612.28729) reads and writes *text* on a speech-rate clock; a recognizer and synthesizer are separate. [LiveAct](https://huggingface.co/ICTNLP/LiveAct) releases a LoRA and audio projector for MiniCPM-o 4.5. All three expose weights, but they do not provide the same input/output interface.

### 4.3 Brain–cerebellum dual systems

Fast front-end keeps the floor; slow back-end reasons / calls tools; results **re-enter** the live conversation.

**Critical distinction:** *Thinker–Talker* (semantic vs acoustic modules inside one model) is **not** dual-system. Dual-system requires concurrency + feedback across two control loops.

**When is retrieved information used?** In [MoshiRAG](https://kyutai.org/blog/2026-04-30-moshi-rag/), a retrieval token triggers a lookup and the result can inform the current reply. [VoiceAgentRAG](https://arxiv.org/abs/2603.02206) instead anticipates follow-up topics and caches documents for future requests. A cache hit on the next turn is not an update to the current utterance.

[AmphionLive](https://arxiv.org/abs/2612.13684) illustrates both splits. Its Thinker writes text and its Talker renders speech. A yield head checks for interruptions every 80 ms even after writing has finished. A **separate** agent can keep working after the Talker stops. In [Sage-Interaction](https://arxiv.org/abs/2612.02084), the backend receives only a self-contained task request. A missing constraint can therefore be a handoff error even if the front-end heard it correctly.

### 4.4 Think-while-listening / speaking

The first audible word and the first **committed answer** can occur seconds apart. [Sophon-Realtime v2](https://arxiv.org/abs/2612.12517) uses one model as a private producer and a speaking anchor. The anchor may start a sentence but must wait for support before giving a number or verdict. In the authors’ same-weight 27B ablation on 1,000 Big Bench Audio questions, this rule reduced retractions from 11.6% to 2.2% at a cost of 0.34 s to first sound. That is a within-model result, not a cross-system latency comparison.

### 4.5 Agentic models & harness

A **harness** organizes context, tools, permissions, task state and result delivery *around* the front-end. A native action channel lets a model emit a call; an external runtime can also orchestrate tools from a transcript. For example, [AURA](https://arxiv.org/abs/2506.23049) uses an ASR–LLM–TTS cascade, whereas [DuplexSLA](https://arxiv.org/abs/2605.20755) predicts an action stream alongside speech.

Consider two searches running in parallel. The user says **“Stop reading, cancel the flight search, and make the hotel two nights.”** A correct implementation has three different jobs:

1. **Stop playback** and remember where the user stopped hearing the response. That does not cancel either search.
2. **Cancel one task and revise the other.** [X-Live](https://arxiv.org/abs/2612.14829) separates spoken text from task operations; [Jarvis](https://arxiv.org/abs/2610.23804) checks operations and results against task versions. A late one-night quote must not be read as the new answer.
3. **Deliver the current result when appropriate.** A completed search is not a delivered answer. Nor can canceling a request undo an already executed booking. [ALICE](https://arxiv.org/abs/2612.28911) distinguishes speculative speech from external writes, which wait for the user to yield.

The boundary can move. [Duopra](https://arxiv.org/abs/2611.25773) represents delegation as one more unvoiced tool call. [Inkling Interaction](https://thinkingmachines.ai/news/inkling-interaction/) forks decoding branches for direct calls or backend sessions. To compare them, ask who chooses the action, who executes it and who decides whether its result is still relevant.

### 4.6 Streaming Omni & proactive vision

The visual sampling rate, speech decision interval and audible response latency are different quantities. [D2-Omni](https://arxiv.org/abs/2612.31981) samples a video frame each second but updates speech every 80 ms. [MIRAGE](https://arxiv.org/abs/2612.11602) decides whether to respond on each frame; the demo uses Unmute for speech. [Bandera](https://arxiv.org/abs/2612.37717) instead asks a VLM what to monitor and lets a separate audiovisual controller decide when to intervene.

### 4.7 Embodied interaction

Two control rates are not evidence of mid-task correction. [Helix](https://www.figure.ai/news/helix) and [GR00T N1](https://arxiv.org/abs/2503.14734) illustrate fast–slow control. [Hi Robot](https://arxiv.org/abs/2502.19417) explicitly tests user intervention during execution. Conversely, [OneTwoVLA](https://arxiv.org/abs/2505.11917) accepts corrections but pauses for two to three seconds during reasoning.

[Movens-Live](https://arxiv.org/abs/2612.33213) maintains separate speech and motion memories so an interruption can affect them differently. [Talk2Switch](https://arxiv.org/abs/2612.37610) tests whether a revised plan starts from the physical state the previous action actually left behind. The same distinction applies to [voice-driven computer use](../README.md#agentic-computer-use): changing screen state during speech is meaningful interaction even if feedback is text only.

---

## 5. Evaluation: measure the layer you claim

| Layer | Ask | Traps |
|-------|-----|-------|
| Timing | Does it yield to interruptions but continue through backchannels? | Synthetic speech alone cannot establish robustness to human overlap |
| State | Mid-turn corrections & recovery | Text chat proxies miss acoustic overlap |
| Content | Instruction / knowledge in speech | Half-duplex S2T leaderboards ≠ duplex skill |
| Agents | Tool success under spoken noise & partial turns | Ignoring harness policy hides failures |
| Proactivity | Speak without query at the right moment | Over-talking looks “helpful” but fails UX |
| Omni | Align speech acts with video events | Frame sampling hides continuous-time errors |

Report audio provenance (recorded or synthesized), output modality and interaction protocol separately. [URO-Bench](https://arxiv.org/abs/2502.17810) evaluates speech-to-speech responses, not just transcription or text answers. [ProVoice-Bench](https://arxiv.org/abs/2604.15037) tests whether audio plus digital context warrants intervention, not response latency on a video stream.

Three protocol choices change what a score means:

- **Prediction vs detection.** [TurnBench v1](https://arxiv.org/abs/2612.05869) could reward noticing a transition after the other person started speaking. [v2](https://turnbench.sesame.com/#scoring-notice) measures AUC at hidden decision points 200 ms after onset or offset. Do not put v1 recall and v2 AUC on the same scale.
- **Replay vs closed loop.** [AV-DuplexBench](https://arxiv.org/abs/2612.11004) replays the same cues to test when to change or preserve behaviour. In [DuplexWorld-Omni](https://arxiv.org/abs/2612.14354) actions change the next observation. Neither protocol implies a live human caller.
- **Execution vs delivery.** [τ-Voice](https://sierra.ai/blog/tau-voice-benchmarking-real-time-voice-agents-on-real-world-tasks) checks the database after a simulated call. [AsyncVoiceBench](https://hengtaowu.github.io/xlive/) schedules out-of-order results; [Joi-Bench-Task](https://arxiv.org/abs/2611.12118) interrupts the spoken report. Log task ID, revision, dispatch, completion and the last audio actually played to locate failures.

---

## 6. Industry landscape (snapshot 2026-12-25)

- **OpenAI:** [GPT-Live-1.1 and 1.2](https://developers.openai.com/api/docs/changelog) reached the API on Nov 19 and Dec 18. Version 1.2 adds WebRTC video. [Responses delegation](https://developers.openai.com/api/docs/guides/live-delegation) can forward up to the last 15 seconds of available audio from the caller’s latest turn alongside the transcript. This option is off by default and set at session creation. [Skydive](https://openai.com/index/meet-skydive/) accepts spoken corrections during desktop actions and responds on screen; that is not evidence of simultaneous listening and speech output.
- **Google:** [Gemini Live 1 and Live Duplex 1](https://ai.google.dev/gemini-api/docs/live-api) both arrived Dec 16. The former uses discrete turns with barge-in; the latter processes speech and video during playback, with a bundled reasoning model. Both can work in the background.
- **Alibaba:** [Qwen-Audio-3.1-Live](https://help.aliyun.com/zh/model-studio/qwen-audio-live) names the service. Its duplex example selects `qwen-audio-4.0-realtime-preview` as `session.model`. Client mode uses `delegation_id` for progress, questions and results; Responses mode manages backend delivery on the server. A direct front-end function uses `call_id` instead.
- **Omni assistants:** [MiniCPM-o 5.5](https://platform.modelbest.cn/console/docs/api/o5_5) requires `fc_duplex` for tools and external events; [CPM-o Desktop](https://openbmb.cn/en/application/cpm-o-desktop) supplies a separate harness. [SeedRealtime](https://seed.bytedance.com/en/seedrealtime) and [MOSS-Live 1.1](https://platform.moss.cn/docs/models/moss-live-1.1) support proactive visual interaction.
- **Background work does not imply continuous speech.** [Meta Muse Realtime Voice](https://dev.meta.ai/docs/muse-realtime-voice) delegates across discrete turns. [Nova 2.5 Sonic](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-nova-2-5-sonic.html) documents asynchronous tools; that alone says nothing about a second reasoning model.

**API lifecycle.** [Hume](https://dev.hume.ai/home/support/retired-voice-apis) ended hosted EVI and Octave access on 2026-11-13. [StepAudio 3](https://platform.stepfun.ai/docs/en/announcements/stepaudio-3-release) schedules preview retirement for 2026-12-31. [OpenAI](https://developers.openai.com/api/docs/deprecations) lists 2027-01-20 for `gpt-realtime` and `gpt-realtime-mini`, and 2027-06-01 for `gpt-live-1` and `gpt-realtime-2`. [Alibaba's scheduled 2027-03-01 retirement](https://www.alibabacloud.com/en/notice/detail?id=2345) covers specific hosted IDs, not the open Omni weights. Check the [vendor entries](../README.md#industry) for exact versions.

---

## 7. Open problems

1. **Unified duplex+agent metrics** — timing, state, and tool success under one protocol.
2. **Open dual-system interfaces** — standard message types for inject / cancel / summarize between cerebellum and brain.
3. **Harness safety** — permissions and side effects while audio is still playing.
4. **Data** — real dual-channel, multi-party, barge-in-rich corpora with licenses that allow training.
5. **Omni proactivity** — when *not* to speak in continuous video.
6. **Embodied barge-in** — language corrections that safely preempt motor policies.
7. **Evidence hygiene** — “coming soon”, gated weights, and demo-only duplex should not be labelled 🔓.

---

## 8. How to use the Awesome list

- Prefer section placement by **mechanism**, then skim Industry for product dates.
- Read 🔓/🧩/🔒/📄 before assuming reproducibility.
- For dual-system / harness / closed products, read the one-line mechanism note.
- Rebuild after YAML edits: `python3 scripts/build_readme.py`.

Contributions: [CONTRIBUTING.md](../CONTRIBUTING.md).
