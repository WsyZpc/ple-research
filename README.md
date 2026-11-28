<!-- ple-week01-progress -->
# PLE 研究进度

## 仓库分工

| 仓库 | 内容与使用方式 |
| --- | --- |
| [WsyZpc/rsi-data-spring-boot](https://github.com/WsyZpc/rsi-data-spring-boot) | 后端应用。包含 Java 流程、Python 原子能力、交付物生成和统一评分脚本。按该仓 README 配置数据目录并启动后端。 |
| [WsyZpc/rsi-data-platform](https://github.com/WsyZpc/rsi-data-platform) | 前端应用。选择任务、查看人工编排画布、调用后端，展示运行反馈和本地 CSV 案例记录。 |
| [WsyZpc/ple-research](https://github.com/WsyZpc/ple-research) | 组内研究说明。保存十条案例清单、人工调整分析、交付物、历史评分和复跑说明。 |
| [WsyZpc/ple-research-kaggle](https://github.com/WsyZpc/ple-research-kaggle) | 比赛方向实验仓。 |

前端随仓提供固定版本的上游画布包。后端通过 Maven 引用 RSI 引擎 `flow-spring-boot-starter:0.4.14`。本周改动位于两个应用及其业务编排。 [上游画布版本](https://github.com/ymxiong/rsi-flow-visual/tree/43b8f53)

## 第二周｜RSI 人工编排

本周从六道原题拆出十条典型案例。人工调整集中在证据定位、物理复算、覆盖核查、局部返修和交付回读。按当前问题表，**7 条已通过、2 条部分完成、1 条尚未通过**。这些记录包含真实模型运行、固定回复回放和既有交付物复评。 [十条问题 CSV](results/evidence/week02/周任务_10条修复对照.csv) · [本周证据索引](results/evidence/week02/README.md)

| 案例 | 人工调整及结果 | 整题本地参考分 |
| --- | --- | ---: |
| case1–case3 · LES 网格分辨率 | 核对火源区尺度、加密区证据及 SGS 闭合记录，补做复算和待核交付。 | 51/82 |
| case4–case5 · 填土压实验收 | 核对料源、逐点压实结果及 RFI 079。固定回复回放通过，通用自动版待实跑复评。 | 78/108 |
| case6–case7 · 工程估算核查 | 绑定图纸与清单行，并反查检修坡道。数量已核验，小计仍待复评，坡道的 C-6 出处待补。 | 25/46 |
| case8 · 景观修订 | 核对 Condition 14 适用性和工作人员层级处置的前提。该问题已通过，整题仍保留待补证据。 | 72/77 |
| case9 · E119 火灾试验验证 | 增加热路径对照和定向返修。共同偏差的归因仍待真实模型产物复评。 | 75/208 |
| case10 · 数据中心 IFC | 加入契约回读和几何检查。修订后通过模型提取并进入约束评分。 | 0.324 |

整题参考分对应已保存的交付物。各案例的验收状态以问题 CSV 为准。 [整题评分及交付物指纹](results/evidence/week02/reproducible/reference-scores.json) · [必查项提取实验](results/evidence/week02/checklist-extraction/README.md)

## 组内复跑

1. 按后端仓 README 配置 PLE 数据目录和模型，启动 RSI 后端，再按前端仓 README 安装依赖并启动页面。前端的案例反馈可以直接读取本仓的周任务 CSV。
2. LES、填土、景观、估算和 E119 可由前端发起后端运行。配置评测工具后，页面会等待本次交付物评分。数据中心 IFC 在当前前端可看画布和验收记录，评分通过命令行复现。
3. 在 WSL 2 或 Linux 按复跑说明配置 PLE 工具。可先运行 `bash experiments/rsi/score_week02.sh site` 复评 IFC。其余五题的 Word 评分需要本机裁判配置。 [组内复跑说明](experiments/rsi/REPRODUCE.md)

当前页面按原题启动流程，十条 case 的验收反馈从 CSV 读取。逐 case 的独立前端运行仍待验收。

## 第一周｜数据集调研与六题基线

**第一周已完成 29 道公开开发集任务的调研，并用 `qwen3.5-plus` 完成六题小批量基线复盘。** 交付修正版 `delivery-v1` 在六题上均取得正常结束的测量。按每题最近一次正常结束的结果等权计算，平均得分为 **0.1057**（满分 1），其中 5 题获得部分分，1 题为零分。[六题结果与逐题失分分析](docs/week01-baseline-analysis.md)

| 检查项 | 本周进度 | 查看材料 |
| --- | --- | --- |
| 数据集与任务分类 | 梳理了数据构建方式和评分机制，按工程目标将 29 题归为 6 类，每类列出判定依据和代表题。 | [分类与代表题](docs/week01.md#问题分类) · [29 题逐题调研](data/work/PLE_research.md) |
| 基线代码 | 保存了 minimal、custom-openai 原版和 delivery-v1 三份代码快照，附 WSL 单题复跑说明。 | [基线代码与复跑说明](baselines/README.md) |
| 实验表 | 六题历次实验共 17 个批次、21 条实际运行记录，含同题复跑。其中 13 条取得评分，8 条未取得测量。 | [实验总表](results/baseline.csv) · [minimal 明细](results/minimal_batch_tasks.csv) · [custom-openai 系列明细](results/custom_openai_batch_tasks.csv) |
| 评分证据 | 可按题目核对评分或验证器输出，并查阅火灾验证题的 Word 和 LES 网格题的 PDF。 | [六题评分证据与交付件](results/evidence/week01/README.md) |

**下一步**是将同一基线配置扩展到 29 题，按唯一题目统计覆盖率、得分分布和各类失分问题的出现比例，另行记录环境或接口故障。
<!-- /ple-week01-progress -->
