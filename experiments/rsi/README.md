# RSI 前后端联调实验

从克隆开始复评分六道题，或直接用原始材料重新生成 LES 交付物，见[组内复跑说明](REPRODUCE.md)。

三个目录保持同级，前端通过 `file:../rsi-flow-visual` 加载画布组件。后端包含本周 LES、填土、景观、估算、E119 流程和 IFC 回读节点。

| 目录 | 上游仓库、分支和起点 | 本周调整 |
| --- | --- | --- |
| rsi-flow-spring-boot | [ymxiong/rsi-flow-spring-boot](https://github.com/ymxiong/rsi-flow-spring-boot)，master，254574c | Windows IDEA、Java 8，AppTestStarter Windows 启动配置使用 18080。FlowCodeRun 将收到的 structure 注册为 result，用于核对接口往返。 |
| rsi-flow-platform | [ymxiong/rsi-flow-platform](https://github.com/ymxiong/rsi-flow-platform)，dev_main，a82a93a | WSL、nvm Node 24、pnpm 10。开发代理指向 127.0.0.1:18080，包含 rc-trigger、rc-align 的 React 19 补丁。 |
| rsi-flow-visual | [ymxiong/rsi-flow-visual](https://github.com/ymxiong/rsi-flow-visual)，dev_main，43b8f53 | 包含联调所用的 dist 构建产物。 |

## 启动后端并调用已有流程

1. 在 IDEA 导入 `rsi-flow-spring-boot/pom.xml`，使用 Java 8 和组内提供的 Maven 仓库配置。后端的 `test` 和 `remote` 数据源读取 `RSI_DB_URL`、`RSI_DB_USERNAME` 与 `RSI_DB_PASSWORD`。
2. 为 Python 安装 `requirements-les.txt` 及 `openpyxl`。需要 IFC 几何检查时另装 `ifcopenshell` 与 `shapely`。在 `AppTestStarter Windows` 的 VM 选项中追加 `-Dple.python=<解释器完整路径>`。
3. 在同一运行配置设置 `PLE_TASK_ROOT`，使用 Java 与 Python 都能访问的任务父目录。运行涉及 LLM 的编排时设置 `PLE_LLM_BASE_URL`、`PLE_LLM_MODEL` 和 `PLE_LLM_API_KEY`。启动该配置，端口为 18080。
4. 用 PowerShell 从仓库根目录调用。可将示例中的任务 ID 换为 `les-mesh-resolution`、`fill-compaction-acceptance`、`landscape-sheet-revision` 或 `fire-test-validation-memo`。IFC 题可用复跑入口评分已有 IFC 候选。

```powershell
$board = & .\experiments\rsi\run_les_review.ps1 -TaskRoot '<任务父目录>' -TaskId engineers-estimate-check
$board | Select-Object route_status, retry_count, schema_ok, artifact_path
```

## 打开前端画布

在前端进程可访问任务文件的环境中，进入 `rsi-flow-platform` 并运行以下命令。若前后端运行在不同环境，使用前端进程可访问的后端地址和任务路径。首页可选题运行，`/weekly-flows` 可浏览六题画布。

```bash
pnpm install --frozen-lockfile
export RSI_BACKEND_ORIGIN=http://127.0.0.1:18080
export PLE_TASKS_ROOT="$HOME/ple_harness/data/tasks"
pnpm dev
```

首页默认读取同仓库的十条问题 CSV。新交付物从运行结果的 `artifact_path` 取得，再交给 [评分入口](REPRODUCE.md#评分六题或给新版产物评分)。

如果希望前端在收到交付物后自动评分，先完成组内复跑说明中的 Docker、Harbor 和裁判配置，然后在上面的前端终端执行下列设置并重启前端。Windows 后端的输出目录填其在 WSL 中的挂载路径，例如 `/mnt/c/Users/你的用户名/ple-submissions`。评分执行在可访问 Docker 的 WSL 进程中。

```bash
export PLE_SCORER_SCRIPT="$(realpath ../rsi-flow-spring-boot/scripts/score_ple_artifact.py)"
export PLE_EVAL_KIT="$HOME/ple_harness/ple"
export PLE_SCORE_ARTIFACT_ROOT="<后端交付物父目录>"
pnpm dev
```

配置后，五道可从前端发起运行的 Word 题会在交付时触发评分。IFC 的既有或修订候选使用终端评分入口。
