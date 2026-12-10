# SHORT-REVIEW.md — Shortest Path Blitz (R2 自评 + R6 完善度初算)

竞赛：`u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6`
仓库：https://github.com/lixiong8703/shortest-path-blitz
仓库创建时间：2026-12-10T03:59:50Z（晚于开放 2026-12-09T07:27:01Z ✓；公开仓 ✓；
About：homepage https://make.fun ✓，topics [makefun] ✓）
本地 HEAD：`2531b510564e409bd1b7749c195ec3cdf1cd52f2`（2026-12-10 03:31:36 +0000；与远端 HEAD 一致 ✓）
仓库文件合计：26,909 字节（≤ 1 MiB 上限的 2.6%）；远端核对：7 个文件齐全，main.py 2,822 字节，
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
- 与 kit 描述的参考实现克隆版（fresh dist list + next() 解析 + 同款早停）交错对比 p1：
  本品中位数 0.122s，参照克隆 0.155s，比值 0.785（约快 21%）；
  t10 本品中位数 0.807s vs 参照 0.891s（约快 9%）；
  t12 本品中位数 0.416s vs 参照 0.706s（约快 41%）。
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
| 需求契合 | 30 | 28 | 方法与 kit 参考实现同款（每源一次 Dijkstra + 早停）且实测更快（p1 交错中位数快 21%，t10 快 9%，t12 快 41%）；扣 2 分：隐藏测试在评分机硬件上的实际耗时无法本地验证 |
| 完成打磨 | 20 | 18 | README 写清方法与复杂度；REQ/RULES/SHORT-REVIEW 齐全；扣 2 分：未跑 grade-local docker 验证 |
| 证据可信度 | 20 | 18 | 全部测试贴真实跑分与 sha（官方输出 sha 与 kit.json 一致）；扣 2 分：本地 Python 3.12 非 3.13 |
| **合计** | **100** | **94** | — |

竞争力（仅预期记录，不计入 R6）：约 63 分（见 REQ.md 第五节）。经典 Dijkstra 单，正确解供给多，
胜负取决于相对 CPU 时间；本品实测快于 kit 描述的参考实现，但对手速度未知。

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
