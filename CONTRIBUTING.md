# Contributing / 贡献指南

Thanks for helping improve **Awesome Interactive Model**!  
感谢帮助完善本列表！

This file is bilingual. English first, 中文在后。

---

## English

### What to add

We welcome:

- New **interactive** speech / Omni models (especially full-duplex, dual-system, think-while-*, harness / agentic, streaming omni, embodied).
- Benchmarks and datasets tagged by **interaction layer**.
- Industry API updates with **dates** and verified **deprecations**.
- Fixes to wrong arXiv IDs, dead links, or openness status.

Out of scope (unless clearly boundary-marked): generic ASR/TTS catalogs, non-interactive audio tagging, price lists.

### Entry format

Edit YAML under `data/entries/` (do **not** hand-edit generated `README.md` / `README_zh.md`).

```yaml
- id: unique-kebab-id
  name: ShortName
  title: Full paper or product title (English)
  date: "2026-09"          # YYYY-MM preferred
  venue: "ICLR'26"         # optional
  org: "Org"               # optional
  status: open_weights     # open_weights | code_only | closed | paper_only
  star: false              # true only for highly representative items
  links:                  # at least one primary source; omit unused keys
    arxiv: https://arxiv.org/abs/xxxx.xxxxx
    web: https://...
    code: https://github.com/...
    hf: https://huggingface.co/...
    blog: https://...
    docs: https://...
    data: https://...
  sections: [duplex-multistream]   # see data/sections.yaml ids
  note_en: "One-line mechanism note when useful."
  note_zh: "有用时写一行机制说明。"
```

**Rules**

1. Use leaf sections in `data/sections.yaml`. Distinguish simultaneous listening and speaking from parallel text/speech output, streaming video QA and listening while acting. Only list vendor products in Industry.
2. Use `open_weights` only for a directly available model or component. Link its checkpoint in `hf` or `web` and specify dependencies. Use `code_only` for code, runtimes, data, or gated/partial releases; note restrictions. Use `closed` for hosted products and `paper_only` for papers or demos without a verified release. A dataset is not a model checkpoint.
3. Same logical project = one `id`; reuse `sections` instead of duplicating. Separately released artifacts can share a paper. Use `name` to identify the artifact and `title` for the original arXiv title when `links.arxiv` is present. Mention a different proceedings title in the note.
4. `name`, `title`, `venue`, and `note_en` must be in English (the build fails on Chinese characters in these fields); put Chinese notes in `note_zh`.
5. Record the paper or release month, distinguish a planned retirement from confirmed shutdown and omit prices.
6. Keep unverified leads in [data/pending.yaml](data/pending.yaml), outside the generated catalog. Confirm the paper actually demonstrates the claimed mechanism; a matching title alone is insufficient.

### Rebuild & checks

```bash
python3 scripts/build_readme.py --check-only
python3 scripts/build_readme.py
python3 scripts/check_links.py
python3 -m unittest discover -s tests
python3 scripts/verify_arxiv.py
# Alternative if the batch API is unavailable:
# python3 scripts/verify_arxiv.py --source pages
# optional HTTP probe:
python3 scripts/check_links.py --http --limit 80
```

The build checks the [500 KiB GitHub README limit](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-readmes). The offline tests also catch stale generated files. The arXiv check is read-only and fails on missing or unverified IDs and title mismatches. Review discrepancies against the paper; do not replace titles blindly. A blocked HTTP probe is not proof that a resource is missing.

### PR checklist

- [ ] Valid YAML; `build_readme.py --check-only` passes
- [ ] Correct `sections` ids from `data/sections.yaml`
- [ ] Links resolve; arXiv ID matches the paper
- [ ] Status icon justified in PR description if non-obvious
- [ ] No commit secrets / personal data

---

## 中文

### 欢迎补充的内容

- 新的**交互式**语音 / Omni 模型（尤其全双工、大小脑双系统、边听边想、harness / agentic、流式 Omni、具身）。
- 按**交互层**标注的 benchmark 与数据集。
- 带**日期**与已核实**停用**信息的产业 API 更新。
- 错误 arXiv ID、失效链接或开放状态的修正。

一般不收录（除非明确标为边界）：普通 ASR/TTS 目录、非交互音频标签、价格表。

### 条目格式

请改 `data/entries/` 下的 YAML（**不要**手改生成的 `README.md` / `README_zh.md`）。字段见上方英文示例。

**约定**

1. 按机制选用 `data/sections.yaml` 中的叶子章节。区分同时听说、并行生成文本与语音、流式视频问答和边听边做。仅厂商产品再加 Industry 小节。
2. `open_weights` 仅标注可直接获取权重的模型或组件，须在 `hf` 或 `web` 链接到权重并注明依赖。代码、运行时、数据、受限或部分开放的权重用 `code_only`，注明限制。托管产品用 `closed`，只有论文或演示且未核实发布物时用 `paper_only`。数据集不算模型权重。
3. 同一项目一个 `id`，用 `sections` 跨节复用。独立发布的组件或数据可以引用同一篇论文。`name` 指明具体对象；如有 `links.arxiv`，`title` 用 arXiv 原题，会议发表版异名写进说明。
4. `name`、`title`、`venue`、`note_en` 必须是英文（含中文字符时构建会报错）；中文说明写在 `note_zh`。
5. 日期标注论文或发布事件的月份，区分计划下线与确认停服，不写价格。
6. 未核实的线索放入 [data/pending.yaml](data/pending.yaml)，不进入正式清单。核对论文实际展示的机制，不能只看标题。

### 重建与检查

同上英文命令。构建时检查 GitHub 的 500 KiB 展示上限，离线测试会比对生成文件与源码。arXiv 检查只读，编号缺失、未能核验或题名不符都会返回失败。批量 API 不可用时可用 `--source pages` 逐篇检查。不要自动用错引论文的题名覆盖条目，也不要把站点拒绝探测当作资源不存在。

### PR 检查清单

- [ ] YAML 合法；schema 检查通过
- [ ] `sections` 使用 `data/sections.yaml` 中的 id
- [ ] 链接可访问；arXiv 与论文一致
- [ ] 状态非显然时在 PR 说明依据
- [ ] 无密钥与个人隐私

---

## License

Contributions are accepted under [CC0-1.0](LICENSE). By opening a PR you agree to dedicate your contribution to the public domain under CC0.
