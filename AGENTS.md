# FinTech Research

研究全球资本、平台出海和新兴市场金融基础设施。公开读者需要能复核结论。优先中文，保留法律名称、本地语关键词和原始单位。

先读根 README 和当前专题导读。根据任务打开下表对应的 SKILL.md，仅加载相关文件。名称用作仓库内工作流索引，即使客户端未自动发现也能按路径读取。普通问答不必创建文件。

| 任务 | 工作流 |
| --- | --- |
| 定义问题、收敛范围 | [research-brief](skills/research-brief/SKILL.md) |
| 本地语言检索与原件定位 | [primary-source-research](skills/primary-source-research/SKILL.md) |
| 公司、牌照、产品主体辨认 | [entity-investigation](skills/entity-investigation/SKILL.md) |
| 资金、债权、持仓和比例复算 | [capital-flow-analysis](skills/capital-flow-analysis/SKILL.md) |
| 检查论据、反例与发布表述 | [evidence-audit](skills/evidence-audit/SKILL.md) |
| 比较新披露、更新判断 | [signal-monitor](skills/signal-monitor/SKILL.md) |

- 研究规范见 [方法与工作流程](methodology/research-framework.md)。新专题沿用 `reports/<年份>-<主题>/`。主体按当地登记号和司法辖区匹配。来源记录在 `sources/registry.csv`，专题 `sources.md` 将具体断言与来源、页码或条款对应。
- 区分事实、计算、推断、假设和未知。写明观察期、发布日期、生效日和访问日。缺失就标未知，保留披露修订历史。相同新闻稿的转载只算一条来源。
- 维护原稿和原图的历史语境。未经核实的数字不能作为新稿的确定事实。摘要和图注保留“部分”“可能”“截至”等范围限定。变更前核对专题与全库索引。
- 公开仓库只收可公开信息。保留链接和必要短摘，不提交密钥、受限报告、私密访谈或个人数据。发布、外联、付费任务、启用定时服务需要相应授权。
- 改动后运行 `python3 scripts/validate.py`。校验覆盖文件关联和数据格式，证据是否支持结论仍需读原文。
