<!-- ple-week01-progress -->
# PLE 研究进度

我们用 Physical Engineering’s Last Exam（PLE）研究一个问题：给模型加入可复算的工程约束、可追溯的证据和局部返修，能修复哪些工程判断？第一周梳理 **29 道开发题**，选 **6 道**建立基线；第二周用 RSI-Flow 人工编排，在这六题上追踪 **10 个可独立验收的问题**。目前 **7 项通过、2 项部分完成、1 项尚未通过**。初始六题均已实现 LLM 编排接口。29 题全量跑分和六题自主编排的同条件对照仍是后续实验。

## 仓库分工

| 仓库 | 内容与使用方式 |
| --- | --- |
| [后端应用 · WsyZpc/rsi-data-spring-boot](https://github.com/WsyZpc/rsi-data-spring-boot) | Java 流程、Python 原子能力、交付物生成、断点恢复和 PLE 评分脚本。 |
| [前端应用 · WsyZpc/rsi-data-platform](https://github.com/WsyZpc/rsi-data-platform) | 选择任务、查看人工编排画布、调用后端并展示产物、分数和案例反馈。 |
| [WsyZpc/ple-research](https://github.com/WsyZpc/ple-research) | 组内研究说明。保存十条案例清单、人工调整分析、交付物、历史评分和复跑说明。 |
| [WsyZpc/ple-research-kaggle](https://github.com/WsyZpc/ple-research-kaggle) | 比赛方向实验仓。 |

独立前端仓随仓提供画布包，后端通过 Maven 引用 RSI 引擎 `flow-spring-boot-starter:0.4.14`。本仓也保留三项目的联调快照和评分记录。 [上游画布版本](https://github.com/ymxiong/rsi-flow-visual/tree/43b8f53) · [本仓联调快照](experiments/rsi/)

## 第一周｜数据集调研与六题基线

**第一周已完成 29 道公开开发集任务的调研，并用 `qwen3.5-plus` 完成六题小批量基线复盘。** 交付修正版 `delivery-v1` 在六题上均取得正常结束的测量。按每题最近一次正常结束的结果等权计算，平均得分为 **0.1057**（满分 1），其中 5 题获得部分分，1 题为零分。[六题结果与逐题失分分析](docs/week01-baseline-analysis.md)

| 检查项 | 本周进度 | 查看材料 |
| --- | --- | --- |
| 数据集与任务分类 | 梳理了数据构建方式和评分机制，按工程目标将 29 题归为 6 类，每类列出判定依据和代表题。 | [分类与代表题](docs/week01.md#问题分类) · [29 题逐题调研](data/work/PLE_research.md) |
| 基线代码 | 保存了 minimal、custom-openai 原版和 delivery-v1 三份代码快照，附 WSL 单题复跑说明。 | [基线代码与复跑说明](baselines/README.md) |
| 实验表 | 六题历次实验共 17 个批次、21 条实际运行记录，含同题复跑。其中 13 条取得评分，8 条未取得测量。 | [实验总表](results/baseline.csv) · [minimal 明细](results/minimal_batch_tasks.csv) · [custom-openai 系列明细](results/custom_openai_batch_tasks.csv) |
| 评分证据 | 可按题目核对评分或验证器输出，并查阅火灾验证题的 Word 和 LES 网格题的 PDF。 | [六题评分证据与交付件](results/evidence/week01/README.md) |

**下一步**是将同一基线配置扩展到 29 题，按唯一题目统计覆盖率、得分分布和各类失分问题的出现比例，另行记录环境或接口故障。

## 第二周｜RSI 人工编排

本周从六道 PLE 原题拆出十条可以判定对错的案例，为每条记录原题输入、失败原因、通过判据和修复前后证据。我们在 RSI 中人工选择原子能力、配置节点顺序及分支，再用同一份题目材料检查调整后的交付物。按各案例的验收判据，**7 条已通过、2 条部分完成、1 条尚未通过**。 [十条问题 CSV](results/evidence/week02/周任务_10条修复对照.csv) · [本周证据索引](results/evidence/week02/README.md)

### 十条案例的前后对照

| 案例 | 修复前 | 人工编排后的结果 | 验收状态 |
| --- | --- | --- | --- |
| P01 · LES 火源区网格 | 误用 0.5 m 背景网格，分辨率指标约 7.5。 | 锁定火源区 0.125 m 网格，复算指标约 29.9，判定超出 5–10 目标带。 | 18/18 |
| P02 · LES 探针位置 | 缺少加密区边界，仍断言探针在区内。 | 回查加密区半径与高度，两项均未记录，保留探针位置待核。 | 8/8 |
| P03 · LES 闭合选择 | 提前关闭审查项，缺少 SGS 闭合选择及记录位置。 | 保持 Item 4 开放，并在备忘录写明 SGS 闭合选择应补记在项目 case setup 记录。 | 15/15 |
| P04 · 填土料源与逐点核查 | 当地填料验收误用 Larchwood Pit 的击实试验。 | 核对 Block C 北侧堆料和 FD-14 至 FD-17 的处置，缺同料源 D1557 试验时保留待核。 | 固定回复回放 11/31 → 31/31 |
| P05 · RFI 079 与级配复验 | 遗漏 RFI 079 批准的堆料范围及复验状态。 | 在 Item 012 的覆盖检查中补明批准范围、仍待完成的级配复验和后续动作。 | 固定回复回放 9/9 |
| P06 · 工程估算数量与小计 | 将项目 2.36 误列为 2.35，数量和小计出错。 | 2.36 的 10 EA 已获评分认可，第 2 节小计仍待补齐。 | 部分完成 |
| P07 · 检修坡道对账 | 备忘录遗漏价目表无匹配项的坡道。 | 已指出无匹配单价并说明 C-9 基层做法，仍缺 C-6 平面图出处。 | 部分完成 |
| P08 · 景观批准条件 | 遗漏 Condition 14 与工作人员层级处置的关系。 | 核对批准函、L-4 图纸与范围，写出适用性和处置前提。 | 20/20 |
| P09 · E119 热路径归因 | 将共同热偏差主要归给钢拉结件。 | 增加场均与控制点对照、独立归因审校和定向返修。固定回复回放通过，真实评分的相关条目仍为 0/30。 | 尚未通过 |
| P10 · 数据中心 IFC | 旧门禁放行后，原评分器无法提取历史模型。 | 加入契约及几何检查，修订 IFC 后进入原评分器约束评估，满足 11/17 项。 | 通过模型提取判据 |

### 六题整题成绩与证据口径

| 开发题 | 第一周 delivery-v1 基线 | 第二周归档交付物 | 如何解读 |
| --- | ---: | ---: | --- |
| LES 网格分辨率 | 2/82 | 51/82 | 早期交付物仅得 7/82；后续交付物通过 P01–P03 的三组判据。 |
| 填土压实验收 | 15/108 | 78/108 | 固定模型回复回放产生的交付物，经原评分器复评。通用自动清单版仍待端到端验证。 |
| 景观图纸修订 | 12/77 | 72/77 | 通用自动清单版曾得 65/77；该版与最新交付物的 Condition 14 专项均得 20/20。 |
| 工程估算复核 | 3/46 | 25/46 | RSI 首轮 2/46，清单匹配回放 3/46，重新盘点后 25/46。小计与坡道的 C-6 出处仍待补。 |
| E119 火灾试验验证 | 52/208 | 75/208 | 整题增加 23 分，指定的热路径归因仍为 0/30。 |
| 数据中心 IFC 模型 | 0 | 0.324（满分 1） | 从模型提取失败推进到可评估工程约束，17 项中满足 11 项。 |

第一周取各题最近一次正常结束的基线运行。第二周列出有产物指纹的本地参考成绩，各题使用的人工修订与回放条件有所不同。衡量单条规则的贡献，需要固定输入和初稿做节点前后对照。这些成绩覆盖选定的六题，29 题官方总分仍待测量。[第一周评分口径](docs/week01-baseline-analysis.md) · [六题评分与交付物指纹](results/evidence/week02/reproducible/reference-scores.json) · [必查项提取实验](results/evidence/week02/checklist-extraction/README.md)

### 人工编排做了什么

- **先定位证据再求解。** 扫描工作区、核对文件及版本，生成必查项或提取复算所需数据。估算把图纸中的计量对象拆成独立观察，再关联清单行与单价。同一构件在图纸和表格有不同标识时保留两处出处。
- **独立核对来源、覆盖和数值。** 审计读取原始证据和可核对的结论，检查实体归属、遗漏条目与确定性计算。LES 用原始记录复算网格尺度，E119 用场均与控制点检查热路径归因。
- **按问题局部回修。** 有可验证的残差时，门禁把待补证的条目送回对应节点。证据仍不足时保留待核结论。通信失败单独记录，暂停后可从节点快照恢复，避免重跑已完成的工程步骤。
- **把导出、回读和评分接起来。** Word 或 IFC 的实际路径写入 `artifact_path`。回读节点先确认文档内容或 IFC 契约，随后由原 PLE 验证器给交付物评分。运行记录同时保留回读状态、工程结论和评分。 [编排定义](experiments/rsi/rsi-flow-spring-boot/core-flow/src/main/resources/flow/Orchestration/) · [原子能力注册](experiments/rsi/rsi-flow-spring-boot/core-flow/src/main/resources/flow/Skills/) · [节点回放证据](results/evidence/week02/recovery/)

### 同一条规则怎样跨题验证

凡是需要单独计量、定价或作出验收判断的对象，都保留独立 ID、来源位置与原文。估算题用图纸定位构件，填土题用报告定位测点。在真实材料与已保存的节点输入上控制模型回复，得到以下前后对照。

| 场景 | 旧规则 | 新规则 |
| --- | --- | --- |
| 估算盘点 | 接受按三张图概括的 3 条观察。 | 同样粗略的回复触发返修；从原文得到 8 个对象，加上受控回复补出的 1 个，共 9 个。不同视图可指向同一对象，避免重复计量。 |
| 填土逐点验收 | 通用检查项接受笼统结论，未报告遗漏的测点。 | 对 FD-14 至 FD-17 分别检查。笼统结论留下 4 个缺口；逐点给出处置后缺口为 0；只移除 FD-15 的处置，恰好留下 1 个缺口。 |

这组离线对照验证了节点能识别遗漏。估算的整题得分来自另一次交付物复评；填土的同规则实跑仍待补齐。[节点输入、观察与缺口计数](results/evidence/week02/progress-2026-11-28/estimate-fill-decision-split.json)

### 下一阶段如何检验自主编排

以人工编排为对照，让模型根据题面、文件和证据缺口选择能力、分支与回修节点。沿用相同输入、交付要求和评分器，先在六题上复核 P06、P07、P09，再扩展到 29 题。把“每题都产出可评分文件”定为 100% 交付完成率的目标，另行记录工程判据通过率。达到相同交付完成率后，按题比较人工介入次数、人工修改的节点数、模型调用次数与得分；通信暂停单列。

## 本周任务（2026-12-04）｜景观 L-4 基线深挖与编排复核

本周负责初始六道 PLE 工程题中的景观 L-4 行道树修订。题目要求核对现有景观图纸与重提跟踪表，在给 Callaway 的备忘录中说明能否承诺 2026 年 11 月 30 日重提，以及必须先完成什么。本周核查两次基线的原始运行轨迹，逐项比较已有评分与 Word 结论。本周也完成了初始六题的 LLM 编排接口。

| 验收标准 | 状态 | 完成情况 |
| --- | --- | --- |
| 用运行轨迹区分未查原件和已读未写的要求 | 已完成 | 两次基线都读到了重提跟踪表中的批准条件和 TAB 日历提示，却没继续打开原件。`delivery-v1` 也没跟进图纸指向的 HOA 公共区域附件。两次轨迹都返回了签章要求，交付备忘录仍遗漏签章。 |
| 按同一套 77 分评分项复核各版本，并回读日期结论 | 已完成 | 历史基线 **12/77**（P08 **0/20**），人工专用版 **70/77**（**13/20**），早期通用自动版 **65/77**（**20/20**），后续归档版 **72/77**（**20/20**）。 |
| 实现初始六题的 LLM 编排接口 | 已完成 | 景观 L-4、LES 网格、填土压实、工程估算、E119 火灾验证、数据中心 IFC 均可通过 `POST /api/ple-review` 发起 `llm` 模式。景观 L-4 另支持 `llm-human`，让模型参考人工结构编排。 |
| 交付件写齐审批证据，并在未取得书面判定时明确暂缓承诺 | 部分完成 | 65 分版虽处于 `EVIDENCE_HOLD`，Word 仍答“Conditional Yes”，承诺项获原评分 **10/10**。72 分版补回 **10 月 28 日申报截止、11 月 18 日场次已错过**的证据，改为待书面判定后再承诺。HOA 种植带权属（3 分）和 TAB 建议转交规划委员会（2 分）仍缺。 |
| 固定下游流程，只切换人工清单与自动清单做配对复跑 | 未完成 | 现有两版的清单来源、求解和交付逻辑均有差异，分差反映完整方案的差异。 |

**问题与风险。** 基线算对了现图 58 株和应有 208 株，但用跟踪表的会议日期与内部出图计划支持工期承诺，漏掉了 Condition 14 的适用性、书面重大变更判定和听证申报窗口。65 分版暴露出另一处缺口，流程门禁显示待核，客户可见结论仍可能写成可以承诺。承诺是否正确需要直接核对 Word 正文。

**证据。** [基线复盘](docs/week01-baseline-analysis.md) · [基线评分](results/evidence/week02/baseline/landscape-sheet-revision/grade.json) · [人工专用版评分](results/evidence/week02/landscape/scoring/grade-landscape-sheet-revision-3ukqY0iP/grade.json) · [65 分版运行记录](results/evidence/week02/checklist-extraction/landscape/run.json) · [承诺项评分依据](results/evidence/week02/checklist-extraction/landscape/grade.json#L115-L120) · [72 分版 Word](results/evidence/week02/reproducible/landscape-scored.docx) · [归档评分](results/evidence/week02/reproducible/reference-scores.json) · [编排画布](results/evidence/week02/progress-2026-11-28/canvases/landscape.png)

**下一步。** 先用已归档的 Word 验证导出回读能识别“书面判定未取得，但正文仍承诺日期”的冲突。再固定题面、材料、模型、下游节点和评分器，分别以人工清单和自动清单复跑，检查 HOA 权属、TAB 窗口和建议转交流程能否从原件进入清单并写入 Word。

## 组内复跑

下面以 **Windows 的 IDEA 启动后端，WSL 2 启动前端和评分器** 为例。路径为示例，请换成自己的实际目录。准备 Git、IDEA 和 Java 8、Windows Python 3.12、WSL 中的 Node 24 和 pnpm 10。需要评分时还要准备 Docker、uv 和 PLE 数据集访问权限。

### 1. 克隆仓库并准备题库

在 Windows PowerShell 克隆后端，供 IDEA 和 Windows Python 使用。

```powershell
New-Item -ItemType Directory -Force C:\work\ple-submissions | Out-Null
git clone https://github.com/WsyZpc/rsi-data-spring-boot.git C:\work\rsi-data-spring-boot
Set-Location C:\work\rsi-data-spring-boot
```

在 WSL 克隆前端和研究说明仓。前端从研究说明仓读取案例 CSV，研究说明仓也提供可直接复评的历史产物。

```bash
cd ~
git clone https://github.com/WsyZpc/rsi-data-platform.git
git clone https://github.com/WsyZpc/ple-research.git
```

通过课程数据渠道或获授权的 Hugging Face 数据集取得原题。GitHub 提供六题下载脚本和复评分用的交付物，原始题库由官方按账号授权。若从 Hugging Face 下载，先完成第 4 步的 Kit 安装，再运行六题下载脚本。示例题库放在 Windows 的 `C:\work\ple-data\tasks`，WSL 中读取同一个目录 `/mnt/c/work/ple-data/tasks`。每个任务子目录应含 `instruction.md`、`task.toml`、`environment/` 和用于评分的 `tests/`。先用 LES 核对目录层级。 [PLE 开发集与访问授权](https://huggingface.co/datasets/google/physical-engineerings-last-exam)

```powershell
Get-ChildItem 'C:\work\ple-data\tasks\les-mesh-resolution' -Name
```

### 2. 在 IDEA 启动后端并单跑 LES

在 Windows PowerShell 为后端准备一个固定的 Python 解释器。通过同一个解释器验证依赖是否能导入。

```powershell
Set-Location C:\work\rsi-data-spring-boot
py -3.12 -m venv C:\work\ple-python
$python = 'C:\work\ple-python\Scripts\python.exe'
& $python -m pip install 'python-docx==1.2.0' 'pypdf==7.2.0' openpyxl ifcopenshell shapely
& $python -c "import docx, pypdf, openpyxl, ifcopenshell, shapely; print('Python dependencies OK')"
```

1. 在 IDEA 打开 `C:\work\rsi-data-spring-boot\pom.xml`，选择 Java 8，按课程或组内说明配置 Maven 仓库访问并重新加载依赖。
2. 新建 **Application** 运行配置，模块选择 `core-test`，主类填写 `com.horsecoder.common.whuTalent.core.test.starter.AppTestStarter`，Program arguments 填 `--server.port=18080`。已有同等配置时可直接使用。
3. 在 VM options 填下面一行，再在同一个配置窗口填写环境变量并运行。

```text
-Dsun.net.spi.nameservice.provider.1=dns,local-dns-provider -Dsun.net.spi.nameservice.provider.2=default -Dple.python="C:\work\ple-python\Scripts\python.exe"
```

| IDEA 环境变量 | 示例或用途 |
| --- | --- |
| `PLE_TASK_ROOT` | `C:\work\ple-data\tasks` |
| `PLE_ARTIFACT_ROOT` | `C:\work\ple-submissions`，前端自动评分也指向此目录 |
| `PLE_LLM_BASE_URL`、`PLE_LLM_MODEL`、`PLE_LLM_API_KEY` | 需要模型的流程使用这组设置。填写组内授权的地址、模型和密钥 |
| `RSI_DB_URL`、`RSI_DB_USERNAME`、`RSI_DB_PASSWORD` | 使用需要数据库的运行配置时，按组内设置填写 |

保持 IDEA 后端运行，在 Windows PowerShell 单独发起一次 LES。端口检查通过后，后一个请求会实际调用流程并返回本次黑板。

```powershell
Set-Location C:\work\rsi-data-spring-boot
Test-NetConnection 127.0.0.1 -Port 18080
$board = & .\scripts\run_les_review.ps1 -TaskId les-mesh-resolution -TaskRoot 'C:\work\ple-data\tasks'
$board | Format-List route_status, retry_count, schema_ok, artifact_path, trace_id
Test-Path -LiteralPath $board.artifact_path
```

看到本次 `trace_id`、`schema_ok=True` 和实际存在的 Word，就确认了「读取原题 → 执行编排 → 导出 → 回读」这条路径。`EVIDENCE_HOLD` 表示工程审查还有证据待补，仍可有可读的待核交付物。 [后端启动与调用](https://github.com/WsyZpc/rsi-data-spring-boot#环境和启动)

### 3. 从 WSL 启动前端并验证联调

```bash
cd ~/rsi-data-platform
nvm install 24
nvm use 24
command -v pnpm >/dev/null || npm install --global pnpm@10.34.9
node -v
pnpm -v
pnpm install --frozen-lockfile

export PLE_TASKS_ROOT=/mnt/c/work/ple-data/tasks
export PLE_CASE_FEEDBACK_CSV="$HOME/ple-research/results/evidence/week02/周任务_10条修复对照.csv"
export RSI_BACKEND_ORIGIN=http://127.0.0.1:18080
curl --noproxy '*' -fsS "$RSI_BACKEND_ORIGIN/v2/api-docs" -o /dev/null
```

如果上面的连通检查失败，而 PowerShell 检查显示 18080 已启动，WSL 2 使用 NAT 时可改用 Windows 宿主机地址。镜像网络可继续用 `127.0.0.1`。 [Microsoft WSL 网络说明](https://learn.microsoft.com/windows/wsl/networking)

```bash
windows_host=$(ip route show default | awk 'NR == 1 {print $3}')
export RSI_BACKEND_ORIGIN="http://$windows_host:18080"
curl --noproxy '*' -fsS "$RSI_BACKEND_ORIGIN/v2/api-docs" -o /dev/null
```

连通后在同一个 WSL 终端运行 `pnpm dev`。在浏览器打开 [运行首页](http://localhost:3000/) 或 [六题编排画布](http://localhost:3000/weekly-flows)。

1. 首页选「LES 网格分辨率」并点「运行」。在浏览器 Network 查看 `POST /api/ple-review` 和后续轮询，同时在 IDEA 查看本次流程日志。页面出现本次追踪编号、Word 路径和回读结果，即可证明前端收到了后端产物。
2. LES、填土、景观、估算和 E119 可以从首页发起原题运行。数据中心 IFC 在这个版本提供画布和案例结果，可通过下方命令评分已有候选。每次运行以原题为单位，十条细分案例的验收反馈由 CSV 读取。

### 4. 在 WSL 运行 PLE 评分器

首次只需安装一次。Windows 上启动 Docker Desktop 并启用当前 Ubuntu 的 WSL 集成。

```bash
mkdir -p "$HOME/ple_harness"
git clone https://github.com/google-research/ple.git "$HOME/ple_harness/ple"
git -C "$HOME/ple_harness/ple" checkout 8320f0402fdca9f42476607f72bcfd5271cd50c9
(cd "$HOME/ple_harness/ple" && uv sync --locked)
uv tool install harbor==0.20.0 --with websockets
docker info
```

通过 Hugging Face 取得数据的组员，在数据集页面确认读权限后，在 WSL 执行以下命令。脚本从官方源下载本周复评所用版本的六道题，并检查题面、材料和验证器目录。已从课程取得相同布局的任务可以直接评分。

```bash
cd ~/ple-research
read -rs -p 'Hugging Face read token: ' HF_TOKEN
printf '\n'
export HF_TOKEN
bash experiments/rsi/fetch_week02_tasks.sh /mnt/c/work/ple-data
```

从本仓根目录先验证六个已保存产物，再给 IFC 样例实际评分。IFC 评分无需裁判密钥，参考分为 **0.324**。

```bash
cd ~/ple-research
export PLE_TASK_ROOT=/mnt/c/work/ple-data/tasks
bash experiments/rsi/score_week02.sh all --prepare-only
bash experiments/rsi/score_week02.sh site
```

给五道 Word 题评分需要组内批准的裁判端点。历史对照使用 `qwen3.5-plus`。在同一个 WSL 终端设置变量，密钥由终端隐藏读取。

```bash
export JUDGE_MODEL=qwen3.5-plus
read -r -p 'Judge base URL: ' JUDGE_BASE_URL
export JUDGE_BASE_URL
read -rs -p 'Judge API key: ' JUDGE_API_KEY
printf '\n'
export JUDGE_API_KEY
bash experiments/rsi/score_week02.sh all
```

给刚生成的 Word 评分时，用本轮的 `artifact_path`。下面的 Windows 路径需换成实际返回的值。评分日志会打印本轮目录，结果可在其中的 `score/results.json` 查看。

```bash
artifact=$(wslpath -u 'C:\work\ple-submissions\les-mesh-resolution\实际运行目录\filesystem\CFDME-2025-041_resolution_note_revA.docx')
bash experiments/rsi/score_week02.sh les --artifact "$artifact"
```

### 5. 在前端显示本次实测分数

若希望前端在交付后自动评分，保留第 3 步前端变量、第 4 步裁判变量和 Docker 服务。在**启动前端的同一个 WSL 终端**追加下面三项，然后重启前端。

```bash
cd ~/rsi-data-platform
export PLE_SCORER_SCRIPT=/mnt/c/work/rsi-data-spring-boot/scripts/score_ple_artifact.py
export PLE_EVAL_KIT="$HOME/ple_harness/ple"
export PLE_SCORE_ARTIFACT_ROOT=/mnt/c/work/ple-submissions
pnpm dev
```

再运行一次 LES。页面先等待后端生成交付物，然后调用评分器，显示本次实测分数或未测得原因。前端自动评分记录默认在 `~/ple-score-runs/`。工程审查状态看 `route_status`，回读状态看 `schema_ok`，评分是否完成看评分报告中的 `measured`。 [评分入口与各题短名](experiments/rsi/REPRODUCE.md)

### 常见卡点

| 现象 | 先检查什么 |
| --- | --- |
| 前端提示连接失败 | 在运行 Next.js 的终端重跑第 3 步的连通检查。Windows 后端端口可用时，核对 WSL 的后端地址和防火墙配置。 |
| 前端提示题面或材料缺失 | 比对前端 `PLE_TASKS_ROOT` 和后端 `PLE_TASK_ROOT`。两边路径写法不同，但都应指向同一份题库下的 `tasks` 目录。 |
| 后端返回 `TRANSPORT_PAUSED` | 查看本次追踪编号的日志，恢复模型连接后，把该轮的 `final.json` 传给 `replay_review.py` 执行 `resume`。 |
| Word 已回读，页面仍显示未测得分数 | 核对 Docker、裁判变量及 WSL 中可读的产物根目录。查看本轮 `evaluator.log`，也可用命令行单独复评分同一文件。 |

恢复通信暂停的流程时，在 Windows PowerShell 用该次实际的轨迹路径执行：

```powershell
Set-Location C:\work\rsi-data-spring-boot
& 'C:\work\ple-python\Scripts\python.exe' .\scripts\replay_review.py '<本轮轨迹目录>\final.json' resume
```

[节点回放与通信恢复记录](results/evidence/week02/recovery/)

<!-- /ple-week01-progress -->
