# Autopilot-full（全自动驾驶）`autopilot-full.md`

**你拥有裁决，绝不拥有 PR。每个 PR 由一个负责人从构建带到合并；在你的 swarm——一个从未写过该代码的存在——证明要落地的代码之前，什么都不合并。**

裁决覆盖一个补丁，绿 CI 覆盖一个 head。第 4 步跑一次完整 swarm，且只有重大变更才再跑。`playbooks/shipping.md` 的 patch-id 规则可以让一条泳道的结果继续有效，而每个新 head 都需要自己的绿 CI。

1. **操作者的门禁最优先。** 授权只覆盖队列里的条目，操作者点名为自己的条目和队列外的 PR 停在 merge-ready。让你陈述计划的请求不是放行。
2. **每个 PR 派一个负责人，并把工作放在替补找得到的地方。** 为整个工程一次性裁定 forge。GitHub CLI（`gh`）是默认。若 `command -v origin` 成功且 Origin 能解析本仓库，所有 PR 操作用 `origin pr`。否则留在 `gh` 并记录回退。绝不要求 Graphite（`gt`）。每个负责人是一个 Cursor 云 agent：按 `playbooks/opening-a-pr.md` 开 PR、在真实制品上证明变更、按 `playbooks/babysit.md` 看护到绿、并在第 4、5 步放行后合并。

   早开 PR，让 CI 和 bot 与工作并行。代码只有在去 slop（`cursor-team-kit` 插件的 `deslop` 技能，`/deslop`）与 `/no-comments` 之后才算 ready，所以完整 swarm 跑在完成的代码上。然后 rebase 到当前 trunk，在自证之前报告 code-ready head，让验证跑在补丁将要落地的那个基座上。此后每个新 head 都要报告；自证、CI、看护都完成后报告 merge-ready。修复轮次留在该基座上，除非 trunk 冲突、打破 CI、或已知同文件并发变更落地，因为每次 rebase 都会重启 CI。在 code-ready push 之前、以及之后需要验证器的 push 之前，在已提交的 head 上为触及路径跑仓库检查。

   假设 VM 会死。启动后尽快 push，并按 **show-me-your-work** 技能在 root agent 的存储（路径在系统提示里）开始决策轨迹，然后每完成一个单元先 push 再开下一个。谁派了子智能体，就在该存储里记录它的 id、状态、以及按过往同类运行得出的 stuck-after 运行时长，这样 root 能在父 agent 死掉后探测它。强推只推你自己的分支，用钉在你上次 push 或接手时 SHA 上的 `--force-with-lease`；遇到任何不是你做的 push，停下来报告给 root。
3. **负责人并行开工、全部基于 trunk，绝不堆叠**，让每个 PR 独立落地。
4. **Swarm 验证一次。** 完整 swarm 只跑一次，在 code-ready head 上。仅新行为、重设计或大 diff 才再跑完整 swarm。rebase、合并冲突解决或小修在新 head 上跑单个验证器；纯措辞变更不跑。按 **swarm** 技能在 code-ready SHA 上扇出相互独立的验证器。它们重跑门禁，通过 control 技能（如 `cursor-team-kit` 的 `control-ui` 或 `control-cli`）或点名的驱动器在真实交互面上活体证明承重行为，并审计 diff。没有 live 泳道、或没有审计 merge-ready 报告的回执之前，裁决不得为 clean，因为没有一条泳道会信任自己没查过的声明。

   只有你能展示的问题才能阻塞 PR：head 上的失败运行，或该 PR 写错的文档行。PR 的 base 已有的问题——无论 trunk 还是堆叠中它下面的 PR——只要该 PR 没有复制它或新近触及它，就不阻塞。只有用户会撞上的缺陷、失败的门禁、或交付出去的错误文档才阻塞，其余全部进跟进项。
5. **负责人只合并你验证过的、在其落地 trunk 上测试过的东西。** 只有绿 CI 永远不构成合并授权。swarm 泳道启动后，合并准备 rebase 到当前 trunk、报告新 head、等绿 CI。

   合并前一刻，fetch trunk 并判断它的变更是否影响补丁，因为为每次 trunk 变动都 rebase 永远做不完。将落地的代码从未被测过时——如冲突、双方都改的文件、或该 PR 检查项集合的变更——rebase 并等 CI。双方都改了 lockfile 时，若冻结安装（frozen install）在合并结果上通过、且该 PR 改动的包在那里像 head 上一样解析成功，则无需 rebase，因为该安装测试的正是将要落地的 lockfile；安装失败则 rebase 必须修复它。trunk 改了补丁的调用方或补丁依赖的东西——如它调用的代码或依赖版本——就在合并结果上跑补丁的检查，通过才合并。否则直接合并。trunk 会逼出第三次 rebase（越过合并准备）时，停下报告 root，由它排序相撞的工作。
6. **跑 root 层。** 任何放松门禁的动作——提高预算、加白名单条目——都需要一个验证器的证明，然后需要你的新鲜副签（countersign），因为负责人正是那个想要变绿的人。授权覆盖审批时，该副签就是审批本身，负责人的记录会指向你的副签供泳道核对。被禁用或软失败的检查必须出现，因为它不再守卫所有用例。绝不给出或绕过 forge 强制的审批，因为没有副签能覆盖它。

   操作者放行后，武装 `/loop 1h` 审计直到没有委派工作残留，因为长程运行会漂移、agent 会静默停滞。每个 tick 从 trunk 重读本剧本并修复漂移——未上报的 head、未记录的 agent——让它的负责人补记录，因为漂移是记录的缺口，不是停滞。它探测每个 agent、深到叶子泳道，只凭副作用判断，因为状态文本和总结能藏住一个卡死的孩子。agent 出错、无法开始回合、或超过其 stuck-after 运行时长仍无新产出即为卡死；到第一个 tick 仍未 push 且未写轨迹行的负责人同样算。在等你或操作者的不算卡死，回答它即可。卡死的 agent 立即替换，不等它的退场落地。为操作者改变了什么的 tick 以 **ketchup** 技能收尾，什么都没变的 tick 保持安静。
7. **操作者叫停立即停。** hold 作为零写入命令到达每个负责人。各自报告现状并保留任务简报，直到操作者释放。

**回应：** 按 **ketchup** 技能向操作者汇报：每个 PR 的状态与裁决、合并了什么、副签及理由、开着操作者门禁的事项、停放的跟进项，附每个 PR 与轨迹的链接。

---
