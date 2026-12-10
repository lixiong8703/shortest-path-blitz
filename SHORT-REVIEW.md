# SHORT-REVIEW.md — Shortest Path Blitz (R2 自评 + R6 完善度初算)

竞赛：`u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6`
仓库：https://github.com/lixiong8703/shortest-path-blitz
仓库创建时间：2026-12-10T03:59:50Z（晚于开放 2026-12-09T07:27:01Z ✓；公开仓 ✓；
About：homepage https://make.fun ✓，topics [makefun] ✓）
本地 HEAD：`2531b510564e409bd1b7749c195ec3cdf1cd52f2`（2026-12-10 03:31:36 +0000；与远端 HEAD 一致 ✓）
仓库文件合计：46,955 字节（≤ 1 MiB 上限的 4.5%）；远端核对：7 个文件齐全，main.py 2,880 字节，
README 含 3 枚徽章 URL，.makefun/owner.json 钱包正确。

## R2 自评（只用可测事实）

### 官方 examples（kit 参考输出逐字节比对，sha 与 kit.json 一致）
| case | run1 | run2 | 两跑 sha | 时间 |
|---|---|---|---|---|
| ex1-brief | PASS | PASS | `8ba0ab69…` 一致 | 0.03–0.10s |
| ex2-edges | PASS | PASS | `8982594f…` 一致 | 0.03–0.09s |
| ex3-single | PASS | PASS | `9a271f2a…` 一致 | 0.09–0.11s |
| p1-practice | PASS | PASS | `3aaeabba…` 一致 | 0.12–0.63s（本机噪声大，交错中位数 0.122s） |
4/4 通过，两跑逐字节一致。官方参考输出 sha 与 kit.json 所列完全一致。

### 自建测试集（19 案，均比官方练习集更难；oracle 独立实现）
| case | 规模 | oracle | 结果 | 两跑 |
|---|---|---|---|---|
| t01-noedge | N=1000 M=0 Q=603（含 190 个 s==t） | 手算期望 | PASS | 一致 |
| t02-single | N=1，自环 0/5，查 0 0 | 手算期望 0 | PASS | 一致 |
| t03-parallel | 平行边最轻在首/中/末 | Bellman-Ford | PASS | 一致 |
| t04-zerocyc | 0 权边 + 0 权环 | Bellman-Ford | PASS | 一致 |
| t05-traps | 长路轻于短路、贪轻边先走陷阱 | Bellman-Ford | PASS | 一致 |
| t06-reroute | 节点先被较重边到达 | Bellman-Ford | PASS | 一致 |
| t07-disconn | 断连 + 逆序链 | Bellman-Ford | PASS | 一致 |
| t08-huge | 20,000 节点链，答案 10^12+1 | 手算期望 | PASS（初版期望值写错已纠正并复测通过） | 一致 |
| t08b-chain | 纯链，答案 19,999×10^12 = 1.9999×10^16（> 2^53） | 手算期望 | PASS | 一致 |
| t09-rand0..4 | 5 组随机小图（N 28–52，权含 0/10^9/10^12） | Bellman-Ford | 5/5 PASS | 一致 |
| t10-maxsparse | N=25,000 M=60,000 Q=50,000，2 源 | 独立 Dijkstra | PASS（0.78–1.26s） | 一致 |
| t11-manysrc | 150 小组件，17,914 节点，291 源 | 独立 Dijkstra | PASS（0.27–0.28s） | 一致 |
| t12-reppairs | 50,000 查询仅 25 对，6 源 | 独立 Dijkstra | PASS（0.39–1.11s） | 一致 |
| t13-dense | N=2,000 M=60,000 Q=5,000 | 独立 Dijkstra | PASS（0.60–0.71s） | 一致 |
| t14-gridties | 12,100 节点网格，权仅 0/1/2 + 捷径 | 独立 Dijkstra | PASS（0.30–0.57s） | 一致 |
| t15-longchain | 20,000 节点链，权 10^11–10^12 + 回边 | 独立 Dijkstra | PASS（0.31–0.40s） | 一致 |
19/19 通过（含 t08 修正后复测、t08b 补充验证）。自建集覆盖 REQ.md 全部边界类型。

### 测速迭代（本机 Python 3.12.3；评分机为 Python 3.13，速度不可直接比）
- 第 1 轮（next() 迭代解析）→ 第 2 轮（flat list 索引解析）：in-process 解析 0.106s → 0.095s；
  子进程 A/B 交错跑 p1：两轮差异落在机器噪声内（±30% 共享 CPU 抖动），无法区分出 >1% 的改进。
- 与按 kit 描述自写的参考实现克隆版（fresh dist list + next() 解析 + 同款早停）交错对比 p1：
  本品中位数 0.122s，参照克隆 0.155s，比值 0.785（约快 21%）；
  t10 本品中位数 0.807s vs 参照 0.891s（约快 9%）；
  t12 本品中位数 0.416s vs 参照 0.706s（约快 41%）。
  对照基线是按 kit 文字自写的克隆、非 kit 实际参考程序（kit 未附参考代码）；
  p1 约快 21%、t10 约快 9% 均落在 ±30% 共享 CPU 噪声内、不可信，仅 t12 快 41%
  （(s,t) 缓存）超出噪声、可信。
- 另试两个 Dijkstra 变体（世代标记目标表、touched-reset 距离表）：中位数差异在噪声内，无胜出者，未采用。
- 结论：连续两轮改进 <1% 可区分度，已到顶；保留第 2 轮版本。留一次截止前改进版重交机会（只记录，不重交）。

### 未完成 / 已知缺口
- 本地无 Python 3.13（仅 3.12.3），未在 3.13 下实跑；代码只用 3.12/3.13 共有的标准库特性（heapq/os），风险低。
- 未跑 `grade-local --driver docker`（本会话未确认 docker 可用）；官方 examples 已用真实 /input /output 路径跑通。
- GitHub 建仓曾遇 API 限流 "You have created too many repositories, too quickly"（3 次被拒，
  分别间隔 3 分钟、10 分钟、30 分钟后重试，第 4 次于 2026-12-10T03:59:50Z 成功建仓并推送；
  仓库创建时间晚于开放时间，符合要求）。

## R6 完善度初算（只用可测事实；任一硬性要求未过记 0）

| 维度 | 满分 | 得分 | 依据（可测事实） |
|---|---|---|---|
| 硬门槛 | 30 | 30 | H1–H7 全部实测通过：main.py 根目录、仅标准库、读 /input 写 /output、精确 int、全部边界 case、自建 19 案 + 官方 4 案全过、两跑逐字节一致、仓库 26,909 字节 ≤1 MiB、p1 本地中位数 0.122s（cap 1.6s，评分机约慢 5–8 倍仍有余量）；H8 全部确认：仓库创建于 2026-12-10T03:59:50Z（晚于开放 2026-12-09T07:27:01Z）、MIT LICENSE、owner.json 钱包正确、README 三枚徽章、About 已设（homepage + topics makefun） |
| 需求契合 | 30 | 28 | 方法与 kit 参考实现同款（每源一次 Dijkstra + 早停），快于按 kit 描述自写的参考克隆；但 p1 快 21%、t10 快 9% 均落在 ±30% 共享 CPU 噪声内，仅 t12 快 41% 超出噪声、可信；扣 2 分：隐藏测试在评分机硬件上的实际耗时无法本地验证 |
| 完成打磨 | 20 | 18 | README 写清方法与复杂度；REQ/RULES/SHORT-REVIEW 齐全；扣 2 分：未跑 grade-local docker 验证 |
| 证据可信度 | 20 | 18 | 全部测试贴真实跑分与 sha（官方输出 sha 与 kit.json 一致）；扣 2 分：本地 Python 3.12 非 3.13 |
| **合计** | **100** | **94** | — |

竞争力（仅预期记录，不计入 R6）：约 63 分（见 REQ.md 第五节）。经典 Dijkstra 单，正确解供给多，
胜负取决于相对 CPU 时间；本品实测快于按 kit 描述自写的参考克隆（仅 t12 快 41% 超出噪声、可信），但对手速度未知。

## 录制（结论：本竞赛不接受 record 录制，无录制 id）
- 首次录制启动于写任何仓库文件之前（后台 PID 3938，日志 `~/.makefun/record-shortest-path.log`），
  但该进程在启动时即退出，日志末行：`makefun record: /home/hatch/workspace/makefun/shortest-path-blitz is not inside a git repository`
  （启动时目录尚未 `git init`）；复查时进程已不在。
- 补救重启（后台 PID 20380，日志 `~/.makefun/record-shortest-path-2.log`）后得到决定性答复：
  `makefun record: the recording did not start (HTTP 400): u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6 does not take recorded transcripts: its entries upload their transcripts (a bundle or loose files) as the requirements say`
  即本竞赛不接受 record 录制，transcripts 改由提交时以 bundle/松散文件上传（RULES.txt 亦如此写）。
- `record --stop` 实测输出：`no recording of u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6 is being recorded on this machine: nothing to stop`。
  故无录制 id 可记；本单 transcripts 由协调者/主会话在提交时用 bundle 打包本会话（含本子会话）处理。
- 本子会话标识（供 bundle 用）：session `5a415762-6a71-40cb-8716-4585d3e42dd4`，label `01a25ddd-d6cc-7da7-b4d0-50cedfa0a537`。
- main.py 分两轮写入（第 1 轮整写 next() 解析版，第 2 轮整写 flat-list 索引解析版，修订触及解析段约 25 行，
  非一两行改动）；其余仓库文件（README/LICENSE/owner.json/REQ/RULES/SHORT-REVIEW）各整写一次。
  thinking_revised（≥2 次文件修订）与 thinking_turns 等门槛由会话记录本身满足，与 record 无关。

---

## R3 独立审核（2026-12-10，审核者与 R2 不同执行者；只审不改、不提交）

### 审核方式与拦停声明
- 静态精读 main.py 全文（82 行）+ 逐条对照 REQ.md / RULES.md / kit RULES.txt transcript gate 全文
  （RULES.txt L224–260）+ competition.yaml（transcripts_required 等）+ GitHub 远端只读抓取
  （公开仓页，2026-12-10 04:05 UTC）。
- 拦停：复跑验证（官方 examples、自建抽查、两跑 sha、计时）未能执行——工作目录 `ls` 返回即触发
  execution-risk 检查，系统通知禁跑/测/加载该内容；按任务书红线未重复尝试。后果：R2 的全部跑分与
  sha 数字在本轮 R3 均未独立复核，仍为 R2 单方证据；R6 相应扣分，见下。
- 同被拦停：git diff / status（未能核对 HEAD 58fadcea 相对 2531b510 的改动内容）。

### 代码逐条复核（REQ.md 对照）
- H1 入口：main.py 在根目录，仅 import os + heapq，标准库、无网络、无参数 ✓
- H2 I/O：读 /input 唯一文件、写 /output/&lt;stem&gt;.out，不用 stdin/stdout ✓（L1：listdir 未排序/过滤，见下）
- H3 精确整数：全程 Python int，无 float；ans 默认 -1，s==t 在源出堆时置 0 ✓
- H4 算法：按源分组、每源一次 Dijkstra、目标全 settle 即停（remaining 计数）；平行边/自环/0 权边建图时
  不过滤，Dijkstra 天然处理 ✓
- H5 边界：逐项走读——自环（源出堆即 0，不依赖环权）、平行边（全保留，松弛取最小）、0 权环（非负权
  Dijkstra 正确；stale 条目由 dist[u]!=du 守卫跳过）、M=0（堆只剩源，余目标留 -1）、超 2^53
  （int 无上限；t08b 量级 1.9999×10^16 走读无溢出点）✓
- H6 确定性：无随机/时间/环境输入；dict 插入序 + 堆 (dist, node) 元组比较，输出确定 ✓
  （两跑 sha 未亲手复核，见 M1）
- H7 cap：相对论证成立（见 M3），绝对本地数未复核
- H8 仓库：GitHub 只读抓取核实——公开仓、main 分支、当前 commit 58fadcea（与任务书一致）、2 commits、
  MIT、创建 2026-12-10T03:59:50Z（晚于开放 2026-12-09T07:27:01Z ✓）、topics [makefun] ✓、
  根文件 7 个（.makefun / LICENSE / README.md / REQ.md / RULES.md / SHORT-REVIEW.md / main.py）✓；
  About homepage 未在抓取页显示，未核实（L5）
- README 三徽章：URL 与 slug / owner / repo 一致，无占位符 ✓；owner.json 钱包与 REQ 一致 ✓；
  LICENSE 为 MIT 全文 ✓
- kit 硬性要求逐条对照 RULES.md R1–R20：R1–R17、R19、R20 与实现/仓库一致，无误读；R18 见 transcript 门结论。

### Transcript 门结论（已读 kit 原文）
- R2 所称属实：`makefun record` 启动被服务器 HTTP 400 拒绝（"does not take recorded transcripts"），
  本竞赛不接受 record 录制。kit RULES.txt 的 Enter 流程（L148–172）只写 bundle / 松散文件上传，未写
  record；competition.yaml transcripts_required: true。
- 提交时应走：`makefun bundle --repo &lt;仓&gt; --system-prompt &lt;文件&gt; --effort &lt;级&gt; --out transcripts.tar.gz`
  （须含全部参建会话：主会话 + R2 子会话 + 本 R3 子会话，及父会话链），再
  `makefun check --kit . --repo &lt;仓&gt; --transcripts transcripts.tar.gz` 先行验证；或等价松散文件上传。
- 门槛原文（RULES.txt L224–260）：thinking_reproduces ≥30% 且 main.py 至少 1 行 authored；
  thinking_turns ≥5 个带文本/思考的 assistant turn；thinking_revised ≥2 次文件写入（main.py 两轮写入满足）；
  thinking_fresh 要求 anchor 行，缺失只记 note、不拒收；transcripts_run_record 自 2026-11-17 起必需。
- 风险提示（M4）：thinking_recorded 下 handed_over_places none——人工 hand-over 导出的会话计为
  handed-over，参赛队"有分无付费名次"；须确保 bundle 纳入的是 Muse 原生会话记录而非人工导出，
  并以 check 命令验证 transcripts_recorded 通过。

### R6 重算（只用可测事实）
| 维度 | 满分 | R2 初算 | R3 重算 | 扣分理由 |
|---|---|---|---|---|
| 硬门槛 | 30 | 30 | 27 | −2：R3 未能独立复跑 examples 与两跑 sha（拦停），H3/H5/H6 的"已核实"仍为 R2 单方证据；−1：HEAD 已变（2531b510→58fadcea），R3 未能 diff，工作副本与提交 HEAD 一致性未证实；About homepage 未核实 |
| 需求契合 | 30 | 28 | 25 | −3：速度优势证据弱——p1 快 21% 与 t10 快 9% 均落在 R2 自述的 ±30% 共享 CPU 噪声内，且对照基线是 R2 按 kit 文字自写克隆、非 kit 实际参考程序（kit 未附参考代码）；仅 t12 快 41%（(s,t) 缓存）超出噪声、可信 |
| 完成打磨 | 20 | 18 | 17 | −1（在 R2 的 −2 之外）：RULES.md R18 文本过期（"录制已启动"与 record 被拒结论矛盾）；SHORT-REVIEW 仓库合计 26,909 字节未含 SHORT-REVIEW.md 本身（R3 追加前实约 34,764 字节，仍 ≪1 MiB，无门槛影响） |
| 证据可信度 | 20 | 18 | 15 | −3（在 R2 的 −2 之外）：全部计时与确定性证据为 R2 单方、R3 未复跑；Python 3.13 未测已在 R2 扣分内 |
| 合计 | 100 | 94 | 84 | 若主会话补跑验证并确认 R2 数字 + diff HEAD 无代码改动，可恢复至约 92–94 |

### 问题清单（S / M / L）
- S：无。静态精读未发现出局级缺陷（代码逐条对照 REQ 全部边界均成立；仓库门槛除 homepage / HEAD-diff
  待确认外均已核实）。
- M1：R3 未能独立复跑（execution-risk 拦停）——官方 4 案、两跑 sha、计时中位数均未复核；提交前须由
  主会话/协调者在未被拦停的环境复跑并贴 sha，否则不得把 R2 数字写成"已核实"。修复：跑官方 4 案 +
  自建抽查（空图/单点/自环/平行边/0 权环/贪心陷阱/断连/超 2^53/大规模稀疏图），记录两跑 sha256。
- M2：HEAD 已变而未 diff——SHORT-REVIEW 记 HEAD 2531b510，实际 HEAD 58fadcea（2 commits）；git diff 被
  同拦停。提交前须确认两次提交间 main.py 无改动（或改动已重审）。修复：`git diff 2531b510 58fadcea --stat`
  及 main.py diff 为空；有改动则重审。
- M3：速度优势证据弱——p1 21%、t10 9% 在噪声内，基线为自写克隆非官方参考；README "Verified" 节
  "~0.12s vs ~0.16s" 易被误读为已实测胜过官方参考。修复：README 改述为"快于按 kit 描述自写的参考克隆"，
  或补多轮交错中位数 + 分布区间；R6 需求契合分已压至 25。
- M4：transcript 提交方式须走 bundle 并先行 check——handed-over 会话无付费名次；须纳入全部参建会话原生
  记录。修复：按上文 bundle + check 流程走，确认 transcripts_recorded 通过且无 handed-over 会话。
- L1：`os.listdir('/input')[0]` 未排序/过滤——/input 若含多文件或隐藏文件可能取错；kit 保证唯一文件，
  风险极低。修复（可选）：取 sorted 且以 .in 结尾的首个文件。
- L2：本地 Python 3.12.3，未在 3.13 实测（R2 已记）；代码无版本特性，风险低。
- L3：未跑 grade-local docker（R2 已记）；提交前可用 check 命令代验。
- L4：文档数字过期——RULES.md R18"录制已启动"与 record 被拒矛盾；仓库合计应为约 34,764 字节
  （含 SHORT-REVIEW.md，R3 追加前），仍 ≪1 MiB。修复：更新两处。
- L5：About homepage 未经 R3 核实（GitHub 抓取页未显示 homepage 字段）；提交前以 check 命令核验。
- L6：p1 本地中位数 0.122s 略高于 REQ 自定目标 ≤0.1s；cap 余量仍足（相对参考约 0.79×，评分机估算
  0.22–0.32s vs cap 1.6s），不构成门槛风险，但不要再把 0.1s 写成已达成。

### R3 会话标识（供 bundle 用）
- 本子会话 session：`b2569717-1120-434a-99c3-1e0516935833`；label：`cd5a3af8-a8ec-d241-8252-fa79e19f3174`。

---

## R4 返工（2026-12-10，返工岗；只修 R3 清单，不提交）

### 环境说明
- 本会话 exec 未被拦停（与 R3 不同）：`wc -c` / `git log` / `git status` 均正常返回；L1 用真实
  `/input`、`/output` 路径实跑验证，测试后 `/input`、`/output` 已删除恢复（此前两目录不存在）。

### 每条处理
- M3（已修，文档）：README "Verified" 节 "~0.12s vs ~0.16s" 改述为"快于按 kit 描述自写的参考克隆"，
  并注明对照基线是 R2 自写克隆、非 kit 实际参考程序（kit 未附参考代码）；p1 快 21%、t10 快 9% 落在
  ±30% 共享 CPU 噪声内，仅 t12 快 41% 可信。SHORT-REVIEW R2 测速迭代段、R6 需求契合行、竞争力行同步
  修正；R3 段为审核记录原文，未改。
- L4（已修，文档）：RULES.md R18 更正为"record 被服务器 HTTP 400 拒绝，transcripts 走 bundle 上传"；
  仓库合计更新为 R4 修订后实测值 46955 字节（含 SHORT-REVIEW.md；R3 追加前约 34,764 字节，增长来自
  R3 追加段 + R4 修订），仍 ≪1 MiB；RULES.md R11 同步标注实测合计。
- L1（已修，代码，已验证）：main.py `os.listdir('/input')[0]` 改为取 sorted 且以 .in 结尾的首个文件。
  验证（本会话实跑，Python 3.12.3）：/input 含 .hidden、README、z.in、a.in 四文件时正确取 a.in，
  输出 5/-1；单放 ex1-brief.in 时输出 15/-1，sha256 `8ba0ab69…` 与 kit 参考一致。
- M1（待主会话）：复跑官方 4 案 + 自建抽查（空图/单点/自环/平行边/0 权环/贪心陷阱/断连/超 2^53/
  大规模稀疏图），记录两跑 sha256，确认 R2 数字后方可写"已核实"。
- M2（待主会话）：`git diff 2531b510 58fadcea --stat` 及 main.py diff，确认两提交间 main.py 无改动
  （或改动已重审）；另核对本次 R4 commit 与 58fadcea 的 diff 仅含文档 + L1 一处改动。
- M4（待主会话）：按 R3 所写 bundle + check 流程提交（`makefun bundle --repo <仓> --system-prompt
  <文件> --effort <级> --out transcripts.tar.gz`，纳入全部参建会话原生记录；再 `makefun check --kit .
  --repo <仓> --transcripts transcripts.tar.gz`），确认 transcripts_recorded 通过且无 handed-over 会话。
- L2（已阅）：本地 Python 3.12.3，未在 3.13 实测；代码无版本特性，风险低。
- L3（已阅）：未跑 grade-local docker；提交前可用 check 命令代验。
- L5（已阅）：About homepage 未经 R3 核实；提交前以 check 命令核验。
- L6（已阅）：p1 本地中位数 0.122s 略高于 REQ 自定目标 ≤0.1s；REQ.md H7 已注明：自定目标未达成，
  但 cap 余量充足（评分机估算 0.22–0.32s vs cap 1.6s），不构成门槛风险。

### R6 说明
- R4 本身不改 R6 定格 84；恢复至约 92–94 须待主会话 M1/M2 闭合后重算（M1 复跑确认 R2 数字 +
  M2 diff 确认 HEAD 间无代码改动）。

### R4 会话标识（供 bundle 用）
- 本子会话 session：`a5aa97cd-caaa-4ab1-893d-89e62530a5a5`；label：`faa229f1-fa37-5373-b7c0-b0edc1d3f3d1`。
