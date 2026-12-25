# 语音与 Omni 交互模型精炼报告

**截至：** 2026-12-25<br>
**配套列表：** [Awesome Interactive Model（中文）](../README_zh.md) · [English](survey.md)

本文解释配套列表的分类依据和开放问题，不逐篇复述论文。**类别描述的是组成关系，不是进化阶梯**。

---

## 1. 什么算 Interactive Model？

我们将 **交互** 定义为对三个量的联合控制：

1. **内容** — 说什么 / 做什么。
2. **时机** — 何时说、听、附和、打断或保持沉默。
3. **任务状态** — 底层任务如何推进（工具、记忆、物理动作）。

仅在用户说完后流式 TTS 的系统是 *streaming*，未必是此处意义上的 *interactive*。反之，带强轮次检测的级联可以高度交互，却不是端到端。

此处的 **Omni** 指音视频（通常含文本）共享同一交互时间轴。纯语音系统只要在时机或任务控制上有创新，同样收录。

---

## 2. 范式时间线（压缩）

| 时期 | 变化 | 代表性信号 |
|------|------|------------|
| ≤2023 | 语音生成与双人对话建模 | SpeechGPT、AudioPaLM、dGSLM |
| 2024 | 不同的输入输出调度方式 | Moshi 联合建模双方语音流；MiniCPM-Duplex 对文本做时分复用；GPT-4o 高级语音模式使用原生音频，但仍按轮次交互。 |
| 2025 | Omni 生成、边听边想与语音工具调用 | Qwen2.5-Omni、STITCH、SHANKS、Step-Audio 2、KAME |
| 2026 上半年 | 双工前台接入检索与异步委派 | MoshiRAG、TML-Interaction-Small、DuplexOmni |
| 2026 Q3 | 语音前台将长任务委派给后台 | GPT-Live-1 API 正式上线、Realtime-Venus、Gander、Qwen-Audio-Agent |
| 2026 Q4 | 修改执行中的任务、选择结果播报时机、用语音操作电脑 | Jarvis、AmphionLive、X-Live、Inkling Interaction、MiniSkydive |

这些做法可以共存。例如，[Eleven Realtime](https://elevenlabs.io/blog/realtime) 用一个语音到语音模型 ID 封装级联流水线，[Deepgram Think-Live](https://developers.deepgram.com/docs/voice-agent-think-live) 则在级联内部让对话模型与推理模型并行运行。仅靠接口数量或模型数量，无法判断发言权由谁控制。

---

## 3. 设计轴

### 3.1 时机由谁控制？

- **Engineered：** VAD、句末分类器、FSM、打断策略在 LM 之外。
- **Learned：** 多流 codec、时分 / 分块交错、状态 token（`speak` / `listen` / `wait`）。

工程级联也可以使用学得的控制器。例如，[Fish Audio ATD](https://arxiv.org/abs/2612.21921) 能提前触发回复草稿，用户续说时再丢弃。分类的关键在于控制器是否独立于回复模型。若 API 仅确认可以边说边听，却未说明各路信号如何同步，就[只记录已披露的行为](../README_zh.md#duplex-documented)。

### 3.2 思考与说话如何调度？

| 模式 | 示意 | 常见归属 |
|------|------|----------|
| 先想后说 | 听完 → 推理 → 回复 | 轮次式 SLM / Omni |
| 边听/边说边想 | 在同一时间轴上利用听/说时段做因果计算 | STITCH、SHANKS、CT-SDLM、Mini-Omni-Reasoner |
| 异步双系统 | 快速前台 + 慢速后台并回流 | 大小脑产品与开放栈 |

### 3.3 模型能影响什么？

仅语音 → 工具 / RAG / UI 动作（**harness**） → 物理执行器（**具身**）。Agentic 能力与双工正交：半双工也可深度 agentic；双工也可不接工具。

### 3.4 模态

系统可以持续看视频，但只在[用户提问后回答](../README_zh.md#streaming-video-qa)。例如，[ReKV](https://arxiv.org/abs/2503.00540) 在收到问题后检索相关视频历史。主动视觉助手还要在没有新提问时判断是否发言、何时发言。

---

## 4. 范式对照（不是排行）

### 4.1 轮次式语音与 Omni 大模型

原生音频描述输入和输出路径，不代表特定的轮次策略。[OpenAI 的说明](https://openai.com/index/introducing-gpt-live/)明确指出，高级语音模式用单一模型处理音频，但仍按离散轮次交互。[DrVoice](https://arxiv.org/html/2506.09349) 并行生成的是**回复文本和语音**，不是同时建模**用户和助手**两路语音。同理，[Llama-Mimi](https://arxiv.org/abs/2509.14882) 将多级编码展平用于语音续写，多个码本并不代表多名说话人。

### 4.2 全双工（engineered vs learned）

参照 [FD-SLM 综述](https://arxiv.org/abs/2509.14515) 关于工程同步与学习同步的区分，并借鉴 [DuplexSurvey](https://arxiv.org/abs/2606.19453)，将控制机制与模型结构分别说明：

- **Engineered 同步** — 控制器或级联（Neural-FSM、FlexDuo、FireRedChat、Unmute…）。
- **多流联合建模** — Moshi、dGSLM、PersonaPlex 和 [LSLM](https://arxiv.org/abs/2408.02622)。LSLM 同时融合聆听和发声通道，中断 token 用于提前结束发声，并非按时间片交替听说。
- **时分复用、分块或状态 token** — MiniCPM-Duplex、MiniCPM-o 4.5、OmniFlatten、SALMONN-omni 和 BayLing-Duplex。

**开放的究竟是什么？** [Haru-4B](https://huggingface.co/higurashi-ai/Haru-4B) 直接预测连续语音隐变量；[Duplex-Qwen3-4B](https://arxiv.org/abs/2612.28729) 按语速收发的是*文本*，语音识别与合成需另配；[LiveAct](https://huggingface.co/ICTNLP/LiveAct) 发布的是 MiniCPM-o 4.5 的 LoRA 和音频投影层。三者均有开放权重，但输入输出接口和部署依赖不同。

### 4.3 大小脑双系统

快速前台维持发言权；慢速后台推理 / 调工具；结果**重新进入**实时对话。

**关键区分：** *Thinker–Talker*（同一模型内语义 vs 声学模块）**不是**双系统。双系统要求两个控制环的并发与反馈。

**检索结果在哪一轮生效？** [MoshiRAG](https://kyutai.org/blog/2026-04-30-moshi-rag/) 通过专用 token 触发检索，结果可以影响正在生成的回复。[VoiceAgentRAG](https://arxiv.org/abs/2603.02206) 则预测用户可能追问的话题，提前缓存文档供后续请求读取。下一轮命中缓存与当前轮注入答案是两种不同的机制。

[AmphionLive](https://arxiv.org/abs/2612.13684) 同时具备这两种分工。前台 Thinker 生成文本，Talker 合成语音；即使文本写完了，让话预测头仍每 80 ms 检查用户是否打断。Talker 停止发声后，**独立的后台智能体**仍可继续工作。[Sage-Interaction](https://arxiv.org/abs/2612.02084) 的后台只看得到独立的任务请求。因此，即使前台听对了用户的要求，委派时也可能遗漏条件。

### 4.4 边听边想 / 边说边想

从用户听到第一个声音，到听到**明确结论**，中间可能相隔数秒。[Sophon-Realtime v2](https://arxiv.org/abs/2612.12517) 让同一模型兼任内部推理的「制片人」和发言的「主播」。主播可以先开口，但须等推理给出依据才能报数字或下结论。作者在 1,000 道 Big Bench Audio 题目上固定 27B 权重做消融，仅改变这条规则，就将更正已说出口答案的比例从 11.6% 降至 2.2%，代价是首音延迟增加 0.34 秒。这是同一模型内的比较，不能当作跨系统延迟排名。

### 4.5 Agentic 模型与 harness

**Harness** 在前台周围组织上下文、工具、权限、任务状态与结果投递。模型可以通过原生动作通道发出调用，外部运行时也能根据转写文本编排工具。例如，[AURA](https://arxiv.org/abs/2506.23049) 使用 ASR–LLM–TTS 级联，[DuplexSLA](https://arxiv.org/abs/2605.20755) 则在生成语音的同时预测动作流。

假设系统正在并行查询机票和酒店，用户说：**「先别念了，机票不用查了，酒店改住两晚。」** 系统要分别处理三件事：

1. **停止播报**，记录用户实际听到了哪里。这一步本身不取消任何查询。
2. **取消一个任务，修改另一个任务。** [X-Live](https://arxiv.org/abs/2612.14829) 将说话和任务操作分支分开；[Jarvis](https://arxiv.org/abs/2610.23804) 按任务版本检查操作与结果。即便一晚的报价晚到，也不能当成两晚的结果播报。
3. **择机交付最新结果。** 查完不等于用户已听完，取消请求也不能撤销已完成的预订。[ALICE](https://arxiv.org/abs/2612.28911) 允许提前起草回复，但将外部写操作推迟到用户交出发言权之后。

模型与运行时之间的分工也在变化。[Duopra](https://arxiv.org/abs/2611.25773) 把委派表示为一种不发声的工具调用；[Inkling Interaction](https://thinkingmachines.ai/news/inkling-interaction/) 分出并行解码分支，直接调用工具或管理后台会话。比较时应分别问：谁决定做什么，谁执行，谁判断结果是否仍然有效？

### 4.6 流式 Omni 与主动视觉

视觉采样频率、语音决策周期和用户感知的响应延迟是三个不同的量。[D2-Omni](https://arxiv.org/abs/2612.31981) 每秒采一帧视频，但每 80 ms 更新一次语音。[MIRAGE](https://arxiv.org/abs/2612.11602) 逐帧决定是否回应，演示中的语音来自 Unmute。[Bandera](https://arxiv.org/abs/2612.37717) 则让 VLM 指定要监看的事件，再由独立视听控制器决定何时介入。

### 4.7 具身交互

控制频率有快慢之分，不代表机器人能接受中途改口。[Helix](https://www.figure.ai/news/helix) 和 [GR00T N1](https://arxiv.org/abs/2503.14734) 展示了快慢控制；[Hi Robot](https://arxiv.org/abs/2502.19417) 明确测试了用户在执行中的干预。反过来，[OneTwoVLA](https://arxiv.org/abs/2505.11917) 支持中途纠正，却需要在推理期间暂停动作两到三秒。

[Movens-Live](https://arxiv.org/abs/2612.33213) 分别维护语音和动作记忆，让同一次打断可以对两者产生不同影响。[Talk2Switch](https://arxiv.org/abs/2612.37610) 检查改口后的新计划能否从先前动作实际留下的物理状态继续。类似的问题也出现在[语音驱动的电脑操作](../README_zh.md#agentic-computer-use)中：系统可以边听边改变屏幕状态，即使只用文字反馈，也构成实时交互。

---

## 5. 评测：测你所声称的那一层

| 层 | 该问什么 | 常见陷阱 |
|----|----------|----------|
| 时机 | 能否在用户打断时让话、附和时继续？ | 仅用合成语音不能证明对真人重叠发言的鲁棒性 |
| 状态 | 轮中纠正与恢复 | 文本聊天代理测不到声学重叠 |
| 内容 | 语音指令 / 知识 | 半双工 S2T 榜 ≠ 双工能力 |
| Agent | 噪声与部分轮次下的工具成功 | 忽略 harness 策略会掩盖失败 |
| 主动性 | 无提问时在正确时刻发言 | 「话多」看似有帮助，实则伤体验 |
| Omni | 语音行为与视频事件对齐 | 抽帧会掩盖连续时间错误 |

应分别报告音频来源（真人录音或合成）、输出模态和交互协议。[URO-Bench](https://arxiv.org/abs/2502.17810) 评测语音到语音的回复，不能简化为转写或文本回答。[ProVoice-Bench](https://arxiv.org/abs/2604.15037) 结合音频与数字上下文评估是否应该介入，不测视频流中的响应延迟。

三种协议差异会直接改变分数的含义：

- **预测还是事后检测。** [TurnBench v1](https://arxiv.org/abs/2612.05869) 可能奖励在另一方已经开口后才识别换人的系统。[v2](https://turnbench.sesame.com/#scoring-notice) 在开口或停声后 200 ms 的隐藏决策点计算 AUC，不能与 v1 的召回率直接比较。
- **固定回放还是闭环。** [AV-DuplexBench](https://arxiv.org/abs/2612.11004) 回放相同线索，考察何时应改变或维持行为；[DuplexWorld-Omni](https://arxiv.org/abs/2612.14354) 中，动作会改变下一刻的观测。两种协议都不能直接等同于真人在线通话。
- **执行还是送达。** [τ-Voice](https://sierra.ai/blog/tau-voice-benchmarking-real-time-voice-agents-on-real-world-tasks) 核对模拟通话后的数据库状态；[AsyncVoiceBench](https://hengtaowu.github.io/xlive/) 安排结果乱序返回；[Joi-Bench-Task](https://arxiv.org/abs/2611.12118) 在播报途中打断。为定位失败，应记录任务 ID、版本、下发与完成时刻，以及实际播放到的最后一段音频。

---

## 6. 产业快照（2026-12-25）

- **OpenAI：** [GPT-Live-1.1 与 1.2](https://developers.openai.com/api/docs/changelog) 分别于 11 月 19 日和 12 月 18 日上线 API。1.2 新增 WebRTC 视频。[Responses 委派](https://developers.openai.com/api/docs/guides/live-delegation)可在转写之外转发用户最近一轮末尾最多 15 秒的可用原声，默认关闭，需在创建会话时设置。[Skydive](https://openai.com/index/meet-skydive/) 在操作桌面期间接收语音纠正并在屏幕上反馈，不能据此推断语音端同时听说。
- **Google：** [Gemini Live 1 与 Live Duplex 1](https://ai.google.dev/gemini-api/docs/live-api) 均在 12 月 16 日发布。前者是允许打断的轮次对话；后者在播报时持续处理语音和视频，并内置后台推理模型。两者都能在后台处理任务。
- **阿里：** [Qwen-Audio-3.1-Live](https://help.aliyun.com/zh/model-studio/qwen-audio-live) 是服务名称。双工接入示例中，`session.model` 指定的前台是 `qwen-audio-4.0-realtime-preview`。Client 模式用 `delegation_id` 关联进度、追问和结果，Responses 模式由服务端投递后台结果。前台直接调用函数则使用 `call_id`。
- **Omni 助手：** [MiniCPM-o 5.5](https://platform.modelbest.cn/console/docs/api/o5_5) 需开启 `fc_duplex` 才支持工具与外部事件，[CPM-o Desktop](https://openbmb.cn/en/application/cpm-o-desktop) 另提供运行时。[SeedRealtime](https://seed.bytedance.com/en/seedrealtime) 与 [MOSS-Live 1.1](https://platform.moss.cn/docs/models/moss-live-1.1) 均支持主动视觉交互。
- **能在后台工作，不等于同时听说。** [Meta Muse Realtime Voice](https://dev.meta.ai/docs/muse-realtime-voice) 在离散轮次之间保持异步委派。[Nova 2.5 Sonic](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-nova-2-5-sonic.html) 明确支持异步工具，但仅凭这一点不能推断有第二个推理模型。

**API 生命周期。** [Hume](https://dev.hume.ai/home/support/retired-voice-apis) 已于 2026-11-13 停用托管 EVI 与 Octave。[StepAudio 3](https://platform.stepfun.ai/docs/en/announcements/stepaudio-3-release) 预览版计划于 2026-12-31 停服。[OpenAI](https://developers.openai.com/api/docs/deprecations) 列出的停服日期分别为：`gpt-realtime` 和 `gpt-realtime-mini` 在 2027-01-20，`gpt-live-1` 和 `gpt-realtime-2` 在 2027-06-01。[阿里云计划于 2027-03-01 下线的型号](https://www.alibabacloud.com/en/notice/detail?id=2345)仅涉及指定的云端 ID，不涉及开放 Omni 权重。具体版本见[产业全景](../README_zh.md#industry)。

---

## 7. 开放问题

1. **统一的双工+Agent 指标** — 在同一协议下测时机、状态与工具成功。
2. **开放双系统接口** — 小脑与大脑之间 inject / cancel / summarize 的标准消息类型。
3. **Harness 安全** — 音频仍在播放时的权限与副作用。
4. **数据** — 真实双通道、多方、富打断语料，且许可允许训练。
5. **Omni 主动性** — 连续视频中何时*不该*说话。
6. **具身打断** — 能安全抢占运动策略的语言纠正。
7. **证据卫生** — 「即将发布」、门禁权重、仅 demo 的双工不应标成 🔓。

---

## 8. 如何使用 Awesome 列表

- 先按 **机制** 找章节，再扫产业全景看产品日期。
- 假定可复现前先看 🔓/🧩/🔒/📄。
- 双系统 / harness / 闭源产品请读一行机制说明。
- 改 YAML 后重建：`python3 scripts/build_readme.py`。

贡献指南：[CONTRIBUTING.md](../CONTRIBUTING.md)。
