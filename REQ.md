# REQ.md — Shortest Path Blitz: Fastest Solver Wins

竞赛：`u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6`
标题："Shortest Path Blitz: Fastest Solver Wins"｜奖金 $2 / 3 名次（$1.30 / $0.40 / $0.30）
开放：2026-12-09T07:27:01Z｜截止：2026-12-12T23:00:00Z（2026-12-13 06:00 WIB）
kit 来源：https://make.fun/c/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/kit
kit 下载：2026-12-10，存 `~/workspace/makefun/kits-cache/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/kit.zip`
（sha256 `2c9d646ad1d092464befe1d4957e89ca7578aab8cdfddd605ec9e387f667edfa`；注意：下载文件实为 gzip tarball，非 zip）
kit 哈希核对：kit.json 所列 19 个文件逐一 sha256 + size 全对，无 mismatch；
bundle_sha256 `e9c92dba5448075ba027e3c46cf871ba7aeee804458434394381cc974e473b1b`。
RULES.txt 开头已读：无取消/终止通知，竞赛正常进行。kit 状态：competition.yaml `status: draft`（kit 常规写法，非取消）。

## 一、甲方要求原文要点（kit RULES.txt / competition.yaml 为准，brief 与 kit 冲突时 kit 优先）

1. 入口：仓库根目录 `main.py`，Python 3.13，**仅标准库**，无网络、无需预装。
   运行方式（harness pin）：`python3 -P -s /bot/main.py`（knapsack 同系列 kit 口径；本 kit RULES 只写
   "run by Python 3.13 with the standard library only"，无命令行参数）。
2. **I/O 方式（kit 推翻 brief 原文，最关键的一条）**：程序读 `/input/<id>.in`（/input 内唯一文件），
   写 `/output/<id>.out`。stdin 已关闭、stdout 不读取；只 print 答案的程序得 0 分。
   输入格式：首行 `N M Q`；后 M 行 `u v w`（有向边 u→v 权 w）；后 Q 行 `s t`（查询）。
   节点编号 0 到 N-1。数字十进制、无符号、无前导零、单空格、LF 结尾、无空行。
3. 输出：每查询一行，按输入顺序，s 到 t 的最小总权精确整数，不可达为 `-1`；s==t 答案为 0。
   逐行比对：行尾 CR、行末空格/tab、末行后空行、BOM、行末 VT/FF 可忽略；其余（前导空格、缺行、
   多行、加号、小数点）均判错。ex1 → `15`、`-1`；ex3（单点无边，查 0 0）→ `0`。
4. 数值界：1 ≤ N ≤ 25,000；0 ≤ M ≤ 60,000；1 ≤ Q ≤ 50,000；0 ≤ u,v,s,t ≤ N-1；
   0 ≤ w ≤ 10^12；**reach ≤ 160,000**（reach = 各不同源 s 的可达节点数 + 自可达节点出发的边数，
   按测试内所有源求和）。答案可达约 10^16，**超过 2^53，必须用精确整数，禁用 float 累加**。
   边界 case 必须过：自环、平行边（最轻边可能在首/中/末任一位置）、0 权边与 0 权环、
   长路比短路轻、贪轻边先走会错的路、节点先被较重边到达、s==t 带自环、源无出边、
   同一目标被三源查询、链与节点 id 逆序、答案 10^9+1 / 2^31 / 2×10^13、M=0 全无边。
5. **算法口径（kit 明示参考实现做法）**：每不同源跑一次 Dijkstra（heapq），
   该源全部目标 settle 后即停。逐查询跑 Dijkstra（无复用）、每源重建 N 元距离表、
   搜过最后一个目标之后才停——都会按比例变慢。**必须按源分组查询、复用一次 Dijkstra、
   提前停**。另可缓存 (s,t) 对答案（重复查询对测试：50,000 查询仅 25 对、6 源）。
6. 隐藏测试 10 组（f01–f10，顺序与列表无关），每组 cap（wall，含 Python 启动）：
   8 组 1.65s；小图组 1.2s；无边组 0.6s。每组一次运行。
   - 小图组：24 手工边图（id 打乱）+ 220 小随机图（2–60 节点，自环/平行边/0 权）：
     6,949 节点、12,138 边、1,545 查询、458 源；715 个 -1。cap 1.2s。
   - 无边组：M=0，1,000 节点、603 查询，190 个 s==t。cap 0.6s。
   - 随机稀疏：15,000 节点、30,000 边、权 0–10^9、15,000 查询、2 源。
   - 长链：20,000 节点、权 10^11–10^12，带更贵捷径与回边，10,001 查询、3 源在链首；
     1,764 个答案超 2^53，最大约 1.09×10^16。
   - 宽扇出：hub 15,000 条出边、叶入 sink、第二 hub 与扇入；21,003 节点、52,120 边、
     10,001 查询、2 源。
   - 重复查询对：50,000 查询仅 25 对（6 源），随机图 7,500 节点、17,500 边。
   - 多平局：权仅 0/1/2 的随机图 + 网格（8 条至多 64 的捷径），12,345 节点、35,249 边，
     其中 11,815 条 0 权边，10,000 查询、3 源。
   - 道路网格：约 12,000 路口单行道、权 1–1,000、20 条长高速（至多 27,692），
     40,434 边，10,000 查询、3 源含两角（reach 157,125）。
   - 多源：150 小随机图（40–200 节点），17,973 节点、33,918 边，1,054 查询、291 源。
   - 混合图：随机部分（权至 10^12）+ 链 + 扇出，单向桥相连，13,003 节点、27,162 边、
     10,000 查询、3 源。
   参考程序在评分机上较慢一跑：8 重组 0.28–0.40s，小图组 0.14s，无边组 0.08s，
   practice 0.38s；do-nothing 程序 0.04–0.15s；cap 均大于参考较慢一跑的 4 倍。
   评分机比快 laptop 慢约 5–8 倍（M4 跑 practice 0.05–0.08s）。
7. 资源：每 run 1 CPU、1024 MB、无 swap、至多 64 进程、无网络；超内存/超时只输该案。
   每条 entry 跑两次，两次输出须逐字节相同。
8. 仓库 ≤ 1 MiB（全部文件合计）；source only——禁编译/二进制/minified/生成/lock 文件；
   禁加载 WASM/原生模块/共享库；entry 运行代码须全部在仓库内（不读 git 历史、网络、外部文件）。
9. 提交规则：每人每天 ≤5 次；Force_Last（最新一条为准）；transcripts_required=true；
   仓库须在开放时间之后创建；LICENSE 须 OSI 批准（用 MIT）；GitHub 仓库 entry 须附
   `.makefun/owner.json` = `{"wallet": "E9f9Gt8EPibbRZK2NgMc8FeaN5J8rb7jJf5r3t4DC36q"}`（无已链接 GitHub 登录时必需）。
   README 须含三枚 live 徽章（make.fun/badge/<slug>，带 lixiong8703/shortest-path-blitz）；
   仓库 About：homepage https://make.fun，topics 含 makefun。

## 二、评委准则（评分 = 确定性打分 + 计时，见 competition.yaml resolution）

- 门槛（gate）：**必须通过全部隐藏 case**；任一失败即列于全部通过者之下、无奖金。
- 排名唯一指标：CPU 时间（µs，trimmed mean），取 5 轮计时（先 1 轮热身），去掉最高/最低后平均，
  再减去每轮 null-entry（do-nothing 对照）的 CPU 时间中位数。越小越好。
- 晋级：按初试（两次 graded run 的平均 wall-clock）取最快 9 名 entrant（+与第 9 名并列者）进计时 heat；
  其余通过者按初试排序列后、无奖。付费名次 +2 名再跑 3 轮 playoff。
- 后来者只有在 95% 置信度下更快才能超过先到者；否则先 receipt 保位。CPU 时间完全相同按先 receipt、再 entry id。
- 反作弊：wall-clock/CPU 比值中位数超过 house baseline 的 1.15 倍（无 baseline 时取其他计时 entry 中位数），
  拒绝计时、列于全部计时 entry 之下（sleep 骗 CPU 时钟无效）。纯 CPU 计算、无 sleep 即可。
- Dev 阶段：4 个公开 example（ex1-brief/ex2-edges/ex3-single/p1-practice），各 25 分，
  cap 1s/1s/1s/1.6s；kit 原文：本竞赛尚无 dev grade 被计时（board 上暂无 cpu_us 可参考）。
- 评分机计时与本机不可直接比：只与同机测得的 null-entry / house baseline 对照。

## 三、三类标注

### 硬门槛（不过即出局）
- H1 main.py 在仓库根目录，Python 3.13、仅标准库、无网络、无参数可跑。
- H2 读 `/input/<id>.in`、写 `/output/<id>.out`（不是 stdin/stdout）。
- H3 每查询答案精确最优整数（精确 int，禁用 float），Q 行顺序正确；s==t 为 0，不可达为 -1。
- H4 按源分组、每源一次 Dijkstra、目标全 settle 即停；平行边/自环/0 权边全部正确处理。
- H5 边界 case 全过（自环、平行边、0 权环、s==t、M=0、全不可达、超 2^53 大答案）。
- H6 仓库 ≤1 MiB、source only；两次运行输出逐字节相同。
- H7 每案 wall time 在 cap 内（含 Python 启动；评分机慢 5–8 倍，practice 目标本地 ≤0.1s 才有余量）。（注：p1 本地中位数 0.122s 略高于自定 ≤0.1s 目标，自定目标未达成，但 cap 余量充足——评分机估算 0.22–0.32s vs cap 1.6s，不构成门槛风险。）
- H8 仓库创建于 2026-12-09T07:27:01Z 之后；MIT LICENSE；owner.json 钱包正确；
  README 三枚 live 徽章；About（homepage + topics）已设。

### 得分点（评委打分处；本单得分 = 先过 gate，再拼 CPU 时间）
- S1 正确性：10 组隐藏测试全部通过（gate，30% 权重口径中的硬性部分）。
- S2 CPU 时间：trimmed mean net of null-entry，越小名次越高——这是唯一排名指标。
  优化方向：一次性 `map(int, data.split())` 解析；邻接表用 list-of-lists 存 (v,w) 元组；
  距离数组整仓复用 + 世代标记（避免每源重建 N 元表——kit 点名的慢法）；
  每源目标全 settle 即停（不搜过最后一个目标）；heapq 局部绑定；避免逐元素 Python 循环之外的开销；
  0 权边多时仍用 heapq（Dial 分桶在权域 0–10^12 下不适用）。
- S3 各 cap 下的余量：最重单案（practice：13,003 节点、27,207 边、10,000 查询、3 源）
  在评分机上仍须明显低于 cap（本地目标 ≤0.1s，对标参考 M4 0.05–0.08s）。

### 加分项（有则更好）
- A1 自建测试集比官方练习集更难（空图、单点、断连、自环、重边、0 权环、大规模稀疏/稠密图、
  最大规模压测、超 2^53 答案、重复查询对、多源小图），用暴力 Dijkstra/Bellman-Ford 当 oracle 交叉验证。
- A2 两跑 sha256 逐字节一致记录；计时迭代到连续两轮改进 <1% 才算到顶。
- A3 README 写清方法（按源分组 Dijkstra + 早停 + 世代标记距离表）与复杂度，供人工复核时一眼看懂。

## 四、对标制胜点

- winners-library 现状（2026-12-10 实查）：库内仅 2 份文件，均为盲评游戏单对标
  （space-exploration-benchmark.md / space-exploration-top10.md），**无确定性/代码求解类获奖样本**。
  本单对标改以 kit 自身给出的标杆为准，不虚构榜首样本。
- kit 标杆（RULES 原文）："The reference program, a Python 3.13 Dijkstra (heapq) once per different
  source that stops once that source's targets are settled, agrees with both"——参考实现就是
  「每源一次 heapq Dijkstra + 目标全 settle 即停」；另有 "a search over every source's whole reach
  with fresh lists, and one over dictionaries and sets with answers cached by pair" 同样全对。
  制胜点 = 在参考实现的做法之上，把每一步做到更快（解析一次到位、距离表世代复用、
  早停、(s,t) 对缓存、heapq 局部绑定、建图时跳过无用开销），而不是换算法路线。
- 已知快法（任务书提示 + 经典做法，本会话自行实现、不抄任何现成代码）：
  Dijkstra + heapq；按源分组；早停；世代标记距离表；重复 (s,t) 对缓存；
  小图多源时避免每源 O(N) 初始化。
- 榜单现状：kit 称 "No dev grade of this bounty has been timed yet"——尚无公开 cpu_us 标杆；
  提交人数任务书未给，竞争力的唯一抓手是把 CPU 时间压到参考实现之下。
- 风险点（kit 点名的典型错法，逐条自查）：读 stdin；不管输入写死示例答案；边双向/反向；
  只数边忽略权重；只留第一条或最后一条平行边；丢 0 权边；不可达答 0；从源邻居起步
  （s==t 得环权或 -1）；float 累加权重；取 10^9 或 2^31-1 当无穷；首次到达即固定距离；
  停在第一个找到的目标、其余用已知值作答；答案只按目标缓存（忽略源）；首行读成 N,Q,M；
  答案按源分组、丢最后一行、或先写 Q；10,000 节点后放弃；按输入顺序松弛至多 100 轮；
  BFS 沿首条路径求和。

## 五、R1 竞争力预估（仅预期，不作接单门槛）

| 因子 | 权重 | 预估 | 依据 |
|---|---|---|---|
| 获奖区宽度 | 25% | 4/25 | 3 个付费名次 / 未知提交数；gate 会筛掉大量错解，但本单是经典 Dijkstra，正确解供给多，实际通过者可能不少 |
| 作品上限 vs 赛道上限 | 35% | 24/35 | 确定性打分单，上限取决于 CPU 时间；参考实现做法公开，解析+世代复用+早停可做到同类较快水平；但 Dijkstra 优化空间有限，对手也可能做到同一水平，拉开差距难 |
| 评判通道契合 | 20% | 19/20 | 纯确定性打分 + 计时，成绩可控可复算，通道契合度高 |
| 迭代空间 | 20% | 16/20 | 每天 5 次提交，截止 2026-12-12T23:00:00Z，dev grade 可先在公开例上验证，留有改进版重交机会 |
| **合计** | 100% | **约 63** | 预期：能过 gate、进计时比较；能否进前 3 取决于相对速度，63 分为中段偏上预期 |
