# 第二周组内复跑

在 Linux 或 Windows 的 WSL 2 里操作。准备 Docker、Git 和 uv，Windows 上先在 Docker Desktop 中启用对应 Ubuntu 的 WSL 集成。克隆到 WSL 的 `~` 下。首次评分需要下载题目和 Docker 镜像。

## 一次性准备

```bash
cd ~
git clone https://github.com/WsyZpc/ple-research.git
mkdir -p ~/ple_harness
git clone https://github.com/google-research/ple.git ~/ple_harness/ple
git -C ~/ple_harness/ple checkout 8320f0402fdca9f42476607f72bcfd5271cd50c9
(cd ~/ple_harness/ple && uv sync --locked)
uv tool install harbor==0.20.0 --with websockets
docker info
cd ~/ple-research
```

在 Hugging Face 用自己的账号申请读权限。以下命令会从官方源下载六道题的题面、材料及验证器，锁定到历史复评所用的数据版本 `e0c21fa`。已经通过课程渠道取得题库时，直接把 `PLE_TASK_ROOT` 指向包含各题 `task.toml` 的父目录。 [PLE 数据集及授权](https://huggingface.co/datasets/google/physical-engineerings-last-exam)

```bash
read -rs -p 'Hugging Face token: ' HF_TOKEN
printf '\n'
export HF_TOKEN
bash experiments/rsi/fetch_week02_tasks.sh
export PLE_TASK_ROOT="$HOME/ple_harness/data/tasks"
```

已在同一个 WSL 环境登录 Hugging Face CLI 的组员可直接运行下载脚本。给 Windows 后端共享本机的同一份题库时，可以指定 `bash experiments/rsi/fetch_week02_tasks.sh /mnt/c/work/ple-data`，随后将 WSL 的题库变量指向 `/mnt/c/work/ple-data/tasks`，IDEA 的 `PLE_TASK_ROOT` 指向 `C:\work\ple-data\tasks`。

## 出第一条分数

```bash
bash experiments/rsi/score_week02.sh all --prepare-only
bash experiments/rsi/score_week02.sh site
```

第一条验证六个评分包的文件路径、指纹和回读。第二条让原 PLE 评分器实际评估 IFC，历史参考分为 **0.324**，无需 LLM 裁判密钥。运行目录默认在 `~/ple-rsi-replays/`，新成绩保存在该轮的 `score/results.json`，细项在其对应的 `verifier/` 目录。每次创建独立的运行目录，用 `--out` 可指定新的仓库外目录。

## 评分六题或给新版产物评分

五道 Word 题的裁判使用组内批准的 OpenAI 兼容端点。历史记录使用 `qwen3.5-plus`，应在同一裁判配置下比较前后结果。评分有波动时，可核对逐项评分。模型密钥保留在本地环境或仓库外的 `--env-file`。

```bash
export JUDGE_MODEL=qwen3.5-plus
read -r -p 'Approved judge base URL (ending in /v1): ' JUDGE_BASE_URL
export JUDGE_BASE_URL
read -rs -p 'Judge API key: ' JUDGE_API_KEY
printf '\n'
export JUDGE_API_KEY
bash experiments/rsi/score_week02.sh all
```

也可以在 `all` 的位置使用单题短名或任务 ID。六题的固定输入、评分路径和指纹由清单管理。[评分包清单](week02_replay.json) · [历史分数及评分条目](../../results/evidence/week02/reproducible/reference-scores.json)

| 短名 | 任务 | 历史参考分 |
| --- | --- | ---: |
| `les` | LES 网格分辨率 | 51/82 |
| `fill` | 填土压实验收 | 78/108 |
| `landscape` | 景观图纸修订 | 72/77 |
| `estimate` | 工程估算复核 | 25/46 |
| `fire` | E119 火灾试验验证 | 75/208 |
| `site` | 数据中心 IFC | 0.324 |

若 RSI 已生成新版交付物，用同一入口替换单题候选。脚本把本地文件复制到该题的评分目录，保留输入文件。失败时会标记该题为未测得，并返回非零状态。

```bash
bash experiments/rsi/score_week02.sh fire --artifact "$HOME/revised-memo.docx"
```

## 从原题材料重新生成 LES

需要本地 LES 任务文件。上一节用 Kit 下载过任务时，评分终端会打印所用数据版本。也可用相同版本下载 LES 到自选目录。下面直接执行仓库内同一套证据提取、物理复算、Word 导出与回读节点，并输出黑板 JSON。

```bash
uv venv --python 3.12 ~/.venv-ple-les
uv pip install --python ~/.venv-ple-les/bin/python -r experiments/rsi/requirements-les.txt
export PLE_TASK_ROOT="$HOME/ple_harness/data/tasks"  # 换成你实际的任务目录
out=$(mktemp -d "$HOME/ple-les-XXXXXXXX")
~/.venv-ple-les/bin/python experiments/rsi/generate_les.py --out "$out/generated"
docx=$(find "$out/generated" -name '*.docx' -print -quit)
bash experiments/rsi/score_week02.sh les --artifact "$docx"
```

六题的评分回放和 LES 的原题重新生成只需要上述环境。用前端画布重新生成其他题目时，还需要组内 RSI Maven 依赖、后端和模型配置。生成后可用 `--artifact` 直接评分。[RSI 平台启动与调用](README.md)
