---
name: unslop
description: 去除任何文本中的 AI 腔。
disable-model-invocation: true
---
# Unslop（去 AI 腔）

编辑文字以去除 AI 痕迹。检查下列模式，然后重写。保留原意，匹配预期语气。

规则编号是稳定 ID，其他技能会引用这些编号。删除规则时保留编号空缺。

3. 不要在句末保留不增加事实的 `-ing` 短语（"highlighting..."、"ensuring..."）。
5. 不要使用模糊归因（"experts believe"）。点名来源，否则删除。

7. 避免 AI 常用词：additionally、crucial、delve、enhance、foster、landscape、pivotal、showcase、testament、underscore、vibrant。改用平实词。
8. 直接说 "is" 或 "has"，不要用 "serves as"、"stands as"、"boasts" 或 "features"。
9. 不要使用 "not just X, but Y"。直接陈述要点。
10. 不要强行把想法凑成三项。
11. 每件事只用一个名称。重复使用它。
12. 除非 X 和 Y 位于真实刻度上，否则不要用 "from X to Y"。

13. 不要用 em dash、用作破折号的 en dash 或连字符，也不要用括号替代破折号。改用句号或逗号。
14. 冒号应放在列表或示例之前，不要在句中充当连接符。
15. 不要把每个专有名词或缩写都加粗。
16. 不要用加粗标签和冒号复述本行内容（"**Performance:** Performance improved..."）。以句号结尾并补充新信息的加粗引子可以使用。
17. 标题使用 sentence case。
18. 不要使用装饰性 emoji。
19. 使用直引号。

20. 不要使用聊天机器人套话（"I hope this helps!"、"Let me know if..."）。
22. 不要以赞美或附和开场。直接回应。

23. 删除填充语。"In order to" 改为 "To"。删除 "It is important to note that"。
24. 最多保留一种不确定措辞："may"。
25. 不要写泛泛的结论。陈述具体计划或事实。

26. 不要使用抽象隐喻名词：substrate、wedge、vector、nexus、primitive、harness、surface、scaffolding、paradigm、ratchet、north star、flywheel。改用具体词。
27. 说明事物做什么，而不是它给人的感觉。指出机制或数字。删除可以原样出现在其他项目文档中的句子。
28. 每句只表达一个想法。拆分读者需要回读才能理解的句子。
29. 使用主动语态。除非行动者未知或无关紧要，否则点明行动者。
30. 删除副词，或改用更有力的动词。给出数字。
31. 使用平实词："use"，不要用 "utilize" 或 "leverage"。
32. 如果存在字面表达，就不要使用隐喻、格言、拟人化代码或比喻性动词。
33. 写完整句子，保留冠词和动词。展开箭头和缩写。
