# RULES.md — Shortest Path Blitz: Fastest Solver Wins（kit 硬性要求逐条核对痕迹）

kit：`~/workspace/makefun/kits-cache/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/kit.zip`
（实为 gzip tarball；sha256 `2c9d646ad1d092464befe1d4957e89ca7578aab8cdfddd605ec9e387f667edfa`）
解压：`extracted/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6-kit/`
bundle_sha256 `e9c92dba5448075ba027e3c46cf871ba7aeee804458434394381cc974e473b1b`
核对时间：2026-12-10（本会话实查）

## 1. kit.json 文件核对（19/19 sha256 + size 全对）

| 文件 | size | sha256 前 16 位 | 结果 |
|---|---|---|---|
| RULES.txt | 83746 | ff8ff9b0650a195a | OK |
| cli/makefun.mjs | 18820380 | a621e6aa805a374f | OK |
| cli/site.json | 35 | 24c5afb0763ff96d | OK |
| competition.yaml | 21935 | 18b39959380b55ee | OK |
| examples/input/ex1-brief.in | 39 | 9db4ad49b8193337 | OK |
| examples/input/ex2-edges.in | 1173 | 9aab899c09c33808 | OK |
| examples/input/ex3-single.in | 10 | 758009e72f35cc2b | OK |
| examples/input/p1-practice.in | 629383 | f2d51015369bb55a | OK |
| examples/reference/ex1-brief.out | 6 | 8ba0ab6955f357d3 | OK |
| examples/reference/ex2-edges.out | 147 | 8982594fafa541f8 | OK |
| examples/reference/ex3-single.out | 2 | 9a271f2a916b0b6e | OK |
| examples/reference/manifest.json | 347 | f54b8031bb6f85d32 | OK |
| examples/reference/p1-practice.out | 115301 | 3aaeabba317e6a4b | OK |
| harness/CODE.sha256 | 22538 | 46b21b1d50f8900a | OK |
| harness/SOURCES.sha256 | 22538 | ae55dede1a2f94e4 | OK |
| harness/harness-src.tar.gz | 3504776 | 8b1865685b03c2fe | OK |
| harness/harness-src.tar.gz.sha256 | 85 | 19e73391ef02d9c0 | OK |
| program/scorer/judge.ts | 16762 | 44d6042154ea1ed8 | OK |
| program/scorer/main.ts | 4423 | 0de581457f886e9c | OK |

## 2. 硬性要求逐条核对

| # | kit 硬性要求 | 来源 | 本仓库落实 | 状态 |
|---|---|---|---|---|
| R1 | 入口 `main.py` 在仓库根目录，Python 3.13，仅标准库，无网络 | RULES "The task" | main.py 根目录；仅 import heapq/os/sys | 待验 |
| R2 | 读 `/input/<id>.in`（/input 内唯一文件），写 `/output/<id>.out`；不用 stdin/stdout | RULES 开头 + "The task" | main.py 以 os.listdir('/input') 取唯一文件，写 /output/<id>.out | 待验 |
| R3 | 输入首行 `N M Q`，后 M 行 `u v w`，后 Q 行 `s t`；节点 0..N-1；十进制无符号无前导零，单空格，LF | RULES "The task" | 一次性 map(int, data.split()) 顺序解析 | 待验 |
| R4 | 数值界：1≤N≤25000；0≤M≤60000；1≤Q≤50000；0≤w≤10^12；reach≤160000 | RULES "The task" | 不依赖界做假设；距离表按 N 分配，世代标记复用 | 待验 |
| R5 | 答案精确整数，可超 2^53（约 10^16），禁用 float | RULES "Answers are exact integers" | 全程 Python int；heapq 存 int | 待验 |
| R6 | 输出 Q 行按输入顺序；s==t 为 0；不可达为 -1；行尾 CR/行末空白/末行后空行可忽略，其余严格 | RULES "Answers are compared line by line" | '\n'.join(str) + 末行 LF；每查询一行 | 待验 |
| R7 | 自环、平行边（任一位置最轻）、0 权边/0 权环均须正确 | RULES "The hidden tests" | 不做边去重/过滤；Dijkstra 天然处理 | 待验 |
| R8 | 隐藏 cap：8 组 1.65s，小图组 1.2s，无边组 0.6s，含 Python 启动 | RULES "Each test has a time cap" | 本地 practice 目标 ≤0.1s（评分机约慢 5–8 倍） | 待验 |
| R9 | 每 run 1 CPU、1024 MB、无 swap、≤64 进程、无网络 | RULES "What make.fun adds" | 单进程纯 CPU，无网络调用 | 待验 |
| R10 | 每 entry 跑两次，两次输出逐字节相同 | RULES 同上 | 确定性算法；两跑 sha256 对照（见 SHORT-REVIEW） | 待验 |
| R11 | 仓库 ≤1 MiB，source only；禁编译/二进制/minified/生成/lock；禁 WASM/原生模块/共享库；运行代码全在仓内 | competition.yaml harness / RULES "Everything your entry runs" | 仅 main.py + README + LICENSE + .makefun/owner.json + REQ/RULES/SHORT-REVIEW；无二进制；仓库合计 46955 字节（R4 修订后实测，含 SHORT-REVIEW.md） | 待验 |
| R12 | 仓库创建于 2026-12-09T07:27:01Z 之后 | competition.yaml submission_rule | gh 创建公开仓，创建时间以 GitHub 记录为准 | 待验 |
| R13 | LICENSE 须 OSI 批准（用 MIT） | RULES "Before you submit" | LICENSE MIT（SPDX MIT） | 待验 |
| R14 | `.makefun/owner.json` = {"wallet": "E9f9Gt8EPibbRZK2NgMc8FeaN5J8rb7jJf5r3t4DC36q"} | RULES "The claim file" | 首 commit 即含该文件 | 待验 |
| R15 | README 含三枚 live 徽章：badge/<slug>.svg + badge/<slug>/lixiong8703/shortest-path-blitz/rank.svg + reward.svg，均链到 make.fun 页面，无 {owner} 占位符 | RULES "Enter" step 4 | README 按 btc-tomorrow-sharpest 范例格式写 | 待验 |
| R16 | GitHub About：homepage https://make.fun，topics 含 makefun | RULES "Enter" step 4 | gh repo edit 设置 | 待验 |
| R17 | 每人每天 ≤5 次提交；Force_Last | competition.yaml submission_rule | 本单 R2 不提交，由协调者/主会话提交 | — |
| R18 | transcripts_required=true；transcripts 须覆盖 ≥30% 行、≥5 assistant turns、≥2 次文件修订、main.py 至少一行 authored | RULES "The transcript gate" | record 被服务器 HTTP 400 拒绝（本竞赛不接受 record 录制，transcripts 走 bundle 上传；见 SHORT-REVIEW 记录）；main.py 分两轮写入，第二轮做真实修订 | 待验 |
| R19 | 评分：gate 全过 + CPU 时间 trimmed mean（5 轮去头尾，扣 null-entry 中位数）；前 9 名进 heat；后来者须 95% 置信更快 | competition.yaml resolution | 不影响代码；优化方向见 REQ.md S2 | — |
| R20 | 反作弊：wall/CPU 中位数比 >1.15× house baseline 则拒计时 | competition.yaml resolution | 纯 CPU 计算，无 sleep | 待验 |

## 3. kit 与 brief 冲突点（kit 优先，已按 kit 落实）

- brief 说 case 走 stdin / 答案走 stdout；kit 说 stdin 关闭、stdout 不读，必须读 `/input/<id>.in` 写 `/output/<id>.out`。→ 按 kit。
- brief 不设规模与 cap；kit 补：N≤25,000、M≤60,000、Q≤50,000、reach≤160,000、w≤10^12、
  cap 1.65s/1.2s/0.6s。→ 按 kit。
- brief 只说权 "at or above zero"；kit 补 w≤10^12、答案可超 2^53 须精确整数。→ 按 kit。

## 4. 公开 examples（manifest：4 案各 25 分，cap 1s/1s/1s/1.6s）

- ex1-brief：4 节点 4 边 2 查询 → `15`、`-1`。
- ex2-edges：24 手工边图（id 顺序版），93 节点 83 边 43 查询。
- ex3-single：1 节点 0 边，查询 `0 0` → `0`。
- p1-practice：13,003 节点、27,207 边、10,000 查询、3 源（混合 hidden 测试同款）。
