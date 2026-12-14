# Refactoring（重构）`refactoring.md`

**你拥有契约。结构变，行为不变。** 区别于 Feature（增加行为）与 Bug fix（纠正行为）。

若清理过程暴露一个缺失的功能或真实缺陷，把它拆出去，先按钉死的契约交付结构变更。允许重设计，但要明说并路由到 Feature。大型或横切的结构工作归 **figure-it-out** 技能。本剧本管聚焦到中型的变更。

1. 先钉死行为契约。对受影响子系统跑 **how** 技能弄清契约，然后写一个特征测试（characterization test）、快照或等价装置，在任何结构移动之前捕获当前行为。该区域没有覆盖就先写 pin 再动结构。类型检查和 lint 不是 pin。
2. 按 **principle-model-the-domain** 说出代码缺失的结构。形状已经清晰且局部时，无聊的代码就留着。重塑必须删除分支或非法状态，而不是增加间接层。
3. 说出目标形状。说明若今天从零建，模块布局、类型、调用图应该是什么样（**principle-foundational-thinking**、**principle-redesign-from-first-principles**）。目标跨越函数边界时，先跑 **architect** 技能对形状做并行设计探索，再动手。
4. 先减后加。引入新形状之前，删死代码、收掉只有一个调用方的包装、删冗余校验器、清孤儿引用（**principle-subtract-before-you-add**）。到达目标形状的最小变更才交付（**principle-laziness-protocol**）。"可能有帮助"的投机清理要回退。
5. 小步移动，每步保持 pin 绿。API 重塑时，同一波内迁移全部调用方并删除旧 API（**principle-migrate-callers-then-delete-legacy-apis**）。不做兼容垫片，不留新旧并行路径。每个重命名对照真实文件抽查。重命名会静默漏掉字符串、散文、反向引用里的用法。机械编辑委派给子智能体（用你配置的 refactoring 模型，默认 `grok-4.7-xhigh-fast`），范围明确（文件路径、被移动的名字、要保持的行为）。按"子智能体"一节选档位与速度。
6. 在真实制品上证明行为未变，而不是"能编译"（**principle-prove-it-works**）。较大重塑跑等价性检查：diff 新旧输出的脚本、对新代码回放录制的基线、或通过相关 control 技能在对应交互面上做冒烟。
7. 确认变更值得保留。成功度量是读者负荷下降（**principle-minimize-reader-load**）。若 diff 没有在任何地方降低读者负荷，回退它。
8. 重排为小的有序 commit。先减法的 commit，再重塑，再后续清理。用 **sequence-verifiable-units** 原则技能塑形，让每个保持行为的切片在下一切片之前保持绿。运行 **Opening a PR**。

**回应：** 变了的结构、你钉住它的 pin、等价性证明、读者负荷差值、交付了什么回退了什么。无新行为。

---
