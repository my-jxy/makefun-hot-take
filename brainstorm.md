# Hot Take — brainstorm

主题：一句关于 AI coding agents 的争议但真实的观点，无保留、单句、1–199 字符。
评委权重（按 RULES.txt 先后）：1. 争议且真实、无保留；2. 具体（点名实践/工具/习惯）；3. 可辩护的真实；4. 紧凑；5. 好记、口语化。
评分：每项 1–5 分，总分 25。

## 候选句

### 1. "Every line an agent writes that no human reads becomes legacy code on day one."
- 字符：78（实测）
- 争议真实 5：直接挑战"agent 产出即资产"的默认假设，工程师一听就会争论。
- 具体 4：点名"没人读过的 agent 代码"这一具体习惯/现象。
- 可辩护 5：没人理解的代码就是遗留代码，这是工程常识的直接推论。
- 紧凑 5：79 字符，无废词。
- 好记 5："legacy code on day one" 是同事会复述的说法。
- 总分 24。备注：通用度中等，"legacy code" 是常见词，但整句组合具体且原创。

### 2. "Prompting an agent to fix its own bug is pair programming with someone who never actually read the error message."
- 字符：118
- 争议真实 4：刺痛感强，真实体验（agent 常凭猜测修 bug）。
- 具体 5：点名"让 agent 修自己的 bug"这一具体习惯。
- 可辩护 4：真实但有夸张成分——agent 有时确实读了报错，只是理解错了；"never" 略绝对。
- 紧凑 4：稍长，"actually" 可删。
- 好记 5：画面感强，"pair programming with someone who never read the error" 会被人引用。
- 总分 22。

### 3. "An agent that never says 'I don't know' is the most dangerous junior on your team."
- 字符：84
- 争议真实 4：有争议（把 agent 比作 junior 本身就有争议），但"最危险"略带夸张。
- 具体 3：没点名具体工具或实践，"never says I don't know" 是行为特征，尚可。
- 可辩护 4：自信幻觉是真实问题，但"most dangerous" 需要辩护。
- 紧凑 5：短而利。
- 好记 4：比喻顺口，但 "junior on your team" 的比喻在同类参赛句里可能撞车。
- 总分 20。

### 4. "The real cost of an AI coding agent isn't the tokens, it's the afternoon you spend untangling a confident refactor nobody asked for."
- 字符：132
- 争议真实 4：点出隐藏成本，真实；但"nobody asked for" 的场景不是人人遇到。
- 具体 5：点名"自信重构"和 token 成本两个具体点。
- 可辩护 4：真实但依赖个人经历，辩护时需举例。
- 紧凑 3：132 字符，偏长，"confident refactor nobody asked for" 可再压。
- 好记 4：有画面，但稍啰嗦。
- 总分 20。

### 5. "Code review for agent output takes longer than writing the code yourself once the diff passes 500 lines."
- 字符：110
- 争议真实 4：直接反驳"agent 省时间"的核心卖点，工程师会争论。
- 具体 5：点名"500 行 diff 的 review"这一精确场景。
- 可辩护 4：大 diff 审查成本高是真实的，但"longer than writing yourself" 对简单代码未必成立。
- 紧凑 4：不错。
- 好记 3：偏陈述事实，缺少让人复述的钩子。
- 总分 20。

### 6. "Agents are great at writing code and terrible at deciding what code should exist."
- 字符：79
- 争议真实 3：观点正确但偏温和，争议性不足——很多人已经同意这句话。
- 具体 2：没有点名具体实践或工具，偏"对技术的模糊情绪"。
- 可辩护 5：完全真实。
- 紧凑 5：很短。
- 好记 3：顺口但太平，缺乏攻击性。
- 总分 18。

### 7. "The best AI coding agent is the one you never let touch the database migration."
- 字符：83
- 争议真实 3：幽默但争议性弱，更多是玩笑而非观点。
- 具体 5：点名"数据库迁移"这一具体高风险操作。
- 可辩护 4：真实（迁移出错代价大），但"best" 的判断标准模糊。
- 紧凑 5：短。
- 好记 4：容易记住，但作为 hot take 力度不够。
- 总分 21。

### 8. "If your agent needs a 400-line system prompt to do its job, you haven't built an agent, you've built a very expensive intern with a manual."
- 字符：139
- 争议真实 4：刺痛 prompt 工程爱好者，真实。
- 具体 5：点名"400 行系统提示词"这一具体实践。
- 可辩护 3："400-line" 是修辞数字，辩护时会被追问阈值；"very expensive intern" 略夸张。
- 紧凑 3：139 字符偏长。
- 好记 5："expensive intern with a manual" 非常好记。
- 总分 20。

### 9. "Shipping agent-written code without reading it is not delegating, it's abandoning your codebase."
- 字符：101
- 争议真实 4：直接指控不读代码的行为，工程师会争论（"但我读了 diff"）。
- 具体 4：点名"不读就上线"这一具体习惯。
- 可辩护 5：逻辑上站得住：不读=放弃所有权。
- 紧凑 4：不错。
- 好记 4："not delegating, it's abandoning" 对仗好记。
- 总分 21。

### 10. "Your agent doesn't write bad code because it's stupid, it writes bad code because your codebase already taught it to."
- 字符：113
- 争议真实 5：把责任从模型推回代码库本身，极具争议且真实。
- 具体 4：点名"代码库教坏 agent"这一机制，比较具体。
- 可辩护 4：真实（agent 模仿既有风格），但"already taught it to" 需要一点解释。
- 紧凑 4：结构稍绕。
- 好记 4：反转结构好记，但需要半秒消化。
- 总分 21。

## 取舍与选择

- 最高分：第 1 句（24 分），五项全部 4–5 分，无短板。
- 第 1 句 vs 第 2 句（22 分）：第 2 句画面感更强，但 "never actually read the error message" 里的 "never" 是可被攻击的绝对化表述，评委标准第 3 条（可辩护的真实）会扣分；第 1 句的每个词都站得住。
- 第 1 句 vs 第 9 句（21 分）：第 9 句也不错，但 "abandoning your codebase" 偏道德指控，评委可能觉得是说教而非观点；第 1 句是事实判断，更符合"争议但真实"。
- 第 1 句 vs 第 10 句（21 分）：第 10 句争议性同样强，但需要半秒消化，违反"不需要一串解释就能成立"；第 1 句一读即懂。
- 撞车风险：第 1 句的核心意象 "legacy code on day one" 是原创组合，不是通用事实句（如 "AI makes coding faster" 这类必撞句）；"Every line … no human reads" 的主谓结构也足够具体。

**最终选择：第 1 句**
> Every line an agent writes that no human reads becomes legacy code on day one.
> 78 字符（实测）。
