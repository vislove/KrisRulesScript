## 自用增补规则集

### 单源维护机制（Surge -> Clash / OpenClash / Stash 自动同步）

- 平时只需编辑 `rules/surge/*.list`（例如 `rules/surge/gemini.list`），提交并 push 到 GitHub 后，GitHub Actions（`.github/workflows/sync-clash-rules.yml`）会自动运行 `scripts/sync_rules.py`，同步生成对应的 `rules/clash/*.yaml`（`behavior: classical` 格式，兼容所有版本 Clash / Mihomo / OpenClash / Stash）。
- 本地也可手动执行 `python3 scripts/sync_rules.py` 立即同步。

#### Gemini & Antigravity 引用示例

- **Surge（Mac / iOS）**：
  ```ini
  RULE-SET,https://raw.githubusercontent.com/vislove/KrisRulesScript/master/rules/surge/gemini.list,"🦥 Gemini","update-interval=86400"
  AND,((DOMAIN-KEYWORD,antigravity),(DOMAIN-SUFFIX,run.app)),"🦥 Gemini"
  ```

- **Clash / OpenClash / Stash**：
  ```yaml
  rule-providers:
    KrisGemini:
      type: http
      behavior: classical
      url: "https://raw.githubusercontent.com/vislove/KrisRulesScript/master/rules/clash/gemini.yaml"
      path: ./ruleset/KrisGemini.yaml
      interval: 86400

  rules:
    - RULE-SET,KrisGemini,🦥 Gemini
    # 若内核为 Mihomo / Stash，可额外保留这一条泛化兜底：
    - AND,((DOMAIN-KEYWORD,antigravity),(DOMAIN-SUFFIX,run.app)),🦥 Gemini
  ```

## 需配合以下规则使用

[ios_rule_script](https://github.com/blackmatrix7/ios_rule_script/tree/master)

[Loyalsoldier](https://github.com/Loyalsoldier)
