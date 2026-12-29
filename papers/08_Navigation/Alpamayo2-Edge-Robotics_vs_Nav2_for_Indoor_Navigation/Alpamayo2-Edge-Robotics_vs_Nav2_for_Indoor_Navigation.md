---
layout: paper
title: "Can NVIDIA Alpamayo2-Edge-Robotics Replace Nav2? Lessons from Testing a Vision-Language-Action Model for Indoor Navigation"
zhname: "NVIDIA Alpamayo2-Edge-Robotics 能否替代 Nav2？室内导航视觉语言动作模型评测"
category: "Navigation"
arxiv: "2612.31680"
original_check: done
original_check_date: 2026-12-29
original_check_scope: "通读 arXiv PDF v1 全 25 页（含附录 A），对照官方 HTML，核查公开复现入口、推理与速度链路，并离线复算表 3–8"
---

# Can NVIDIA Alpamayo2-Edge-Robotics Replace Nav2? Lessons from Testing a Vision-Language-Action Model for Indoor Navigation
**作者用 540 次闭环仿真对照 Nav2、零样本 Alpamayo 与加 LiDAR 护盾的 Alpamayo，检验建图室内导航中的碰撞、到达与相机配置敏感性。**

> 📅 总结日期：2026-12-29

## 📋 基本信息

| 项目 | 内容 |
| --- | --- |
| **中文标题** | NVIDIA Alpamayo2-Edge-Robotics 能否替代 Nav2？室内导航视觉语言动作模型评测 |
| **作者** | Pablo Valle、Paola Roggero、Julio Sebastian Zevallos、Miren Illarramendi、Shaukat Ali、Aitor Arrieta（Shaukat Ali 来自 Simula Research Laboratory，其余来自 Mondragon University） |
| **发布时间** | 2026-12-18（arXiv v1） |
| **发表状态** | arXiv 预印本（cs.RO、cs.SE） |
| **所属模块** | 08 导航（Navigation） |
| **论文** | [arXiv:2612.31680](https://arxiv.org/abs/2612.31680) · [PDF v1](https://arxiv.org/pdf/2612.31680v1) · [HTML v1](https://arxiv.org/html/2612.31680v1) |
| **项目主页** | [Nav2 vs. Alpamayo2-Edge-Robotics](https://pablovalle.github.io/nav2-vs-alpamayo/) |
| **开源代码** | [作者的复现仓库与评测数据](https://github.com/pablovalle/nav2-vs-alpamayo) · [NVIDIA 模型实现](https://github.com/NVlabs/alpamayo2-edge-robotics) |

### 原文核验状态

| 来源 | 2026-12-29 核验结果 |
| --- | --- |
| PDF v1 | 通读全 25 页，核对图 1 的闭环架构、表 1–8 的实验设置与结果、图 5–6 的到达半径分析及附录 A 的六条路线。 |
| HTML v1 | 对照官方 HTML 第 2–4 节、局限与复现包说明。 |
| 论文／项目主页 | 核对 arXiv 题名、作者和 v1 日期，查阅作者项目页的实验协议、表 3–8 与复现入口。 |
| GitHub 源码 | 阅读公开复现版本 [`dad8fff`](https://github.com/pablovalle/nav2-vs-alpamayo/tree/dad8fff63b9ab7f739fd9efc4eaeb5b687d31e98) 的入口、ROS 2 启动配置、VLA 推理服务、控制循环与评测脚本。用发布数据离线复算表 3–8，404 项断言通过。论文使用已发布的模型权重做零样本评测。 |

## ❓ 研究问题

在已建图的室内场地，零样本 VLA 能否像 Nav2 一样把同一目的地请求转成可安全执行的导航？作者分别检查仅减速或停车的 LiDAR 护盾、G1 相机几何和到达判定半径如何影响评测结果。

## 🔧 核心方法

1. **共享任务与执行接口。** 同一规则解析器将语言请求解析为已知目的地。三种配置使用相同的机器人运动控制器，都通过 `/cmd_vel_safe` 接收速度。离线评测读取仿真真值轨迹和接触记录。
2. **Nav2 分支。** G1 用 RKO-LIO 与 SLAM Toolbox，Go2 用 Point-LIO 与 AMCL。NavFn 在二维代价地图上规划到度量目标的路径，Regulated Pure Pursuit 负责跟踪，LiDAR 碰撞监测器按安全区域减速或停车。
3. **Alpamayo 分支。** 回合开始时，评测系统用预建地图、起点与目标计算 A* 路径并生成固定语言提示。约 26 亿参数的 VLA 读取提示与 RGB 帧历史（最多 8 帧，移动 0.25 m 或转动 15° 可加入历史），用 10 步流匹配预测 8 个相对航点。Pure Pursuit 跟踪航点并用里程计估计剩余目标距离。护盾版本把速度先交给碰撞监测器。这个监测器只调整速度，绕行规划和拦截反馈仍是开放问题。

### 三种导航配置（论文图 1）

<div class="mermaid">
flowchart TD
    Parse["语言请求经规则解析得到目的地"]
    Parse -->|度量目标| Nav["Nav2：定位、NavFn 规划与路径跟踪"]
    Parse -->|预建地图与起点| Route["A* 路线转为固定语言提示"]
    Route --> VLA["Alpamayo 用 RGB 历史预测 8 个航点"]
    VLA --> Follow["Pure Pursuit 跟踪并按目标距离停车"]
    Follow -->|加护盾：/cmd_vel| Monitor["LiDAR 碰撞监测器读取 /scan"]
    Nav -->|/cmd_vel| Monitor
    Follow -->|直接执行：/cmd_vel_safe| Robot["运动控制器与仿真机器人"]
    Monitor -->|/cmd_vel_safe| Robot
    Robot -->|真值轨迹与接触记录| Oracle["离线评测"]
</div>

执行速度改变下一时刻的位姿、相机帧和 LiDAR 扫描，三种配置都在仿真器中闭环。

### 公开复现代码的运行时序

`docker/entrypoint.sh` 进入 `run_experiment.py`，后者启动对应仿真器的 `suite_runner` 并传入控制器与护盾配置。VLA 分支的推理线程用 `AlpamayoClient` 向 `/predict` 请求航点，`alpamayo_escort.py` 的控制循环读取最新有效航点并生成速度。纯 Nav2 分支的 `nav2_escort.py` 发送 `NavigateToPose` 目标。 [复现代码](https://github.com/pablovalle/nav2-vs-alpamayo/tree/dad8fff63b9ab7f739fd9efc4eaeb5b687d31e98/workspace)

<div class="mermaid">
sequenceDiagram
    participant Run as run_experiment
    participant Sim as 仿真与 ROS 2
    participant Escort as AlpamayoEscort
    participant VLA as HTTP 推理服务
    participant Monitor as 碰撞监测器
    Run->>Sim: 启动 suite_runner 与对应 ROS 2 配置
    Sim->>Escort: robot/escort 目的地
    Note over Escort: 用静态地图生成本回合的路线提示
    par 推理线程循环
        Sim-->>Escort: RGB 和当前位姿
        Escort->>VLA: POST /predict（路线提示与 RGB 帧）
        VLA-->>Escort: 相对航点
    and 控制循环
        Note over Escort: 重投影最新有效航点并计算速度
        alt 直接执行
            Escort->>Sim: /cmd_vel_safe
        else 加护盾
            Escort->>Monitor: /cmd_vel
            Sim-->>Monitor: /scan
            Monitor->>Sim: /cmd_vel_safe
        end
    end
    Sim-->>Run: 单次结果与轨迹
</div>

公开复现版本的护盾开关还启动 `people_tracker`，其 `people/yield` 信号可以触发暂停。下文按论文报告整套配置的结果，介入次数仍待逐回合核对。 [启动配置](https://github.com/pablovalle/nav2-vs-alpamayo/blob/dad8fff63b9ab7f739fd9efc4eaeb5b687d31e98/workspace/src/rcpt_bringup/launch/pipeline.launch.py#L116-L130)

## 🧪 实验与结果

G1 和 Go2 分别在 MuJoCo、IsaacSim 中走两座重建建筑的 6 条路线，每条路线设 5 档障碍条件。三种配置各跑 120 次，共 360 次。G1 的无护盾 Alpamayo 再用 3 套额外相机配置各跑 60 次，总计 540 次。主判据 PASS 要求在 300 秒预算内于目标 0.60 m 内停稳至少 3 秒，全程无碰撞、跌倒或禁入区违规。ARR 记录到达，允许接触。OSR 只要轨迹曾进入目标半径就计入。

| 默认相机配置（表 3、6） | PASS | ARR | 发生碰撞 | 跌倒 |
| --- | ---: | ---: | ---: | ---: |
| Nav2 | 92/120（76.7%） | 99/120（82.5%） | 7/120（5.8%） | 0 |
| Alpamayo | 8/120（6.7%） | 15/120（12.5%） | 85/120（70.8%） | 5 |
| Alpamayo + 护盾 | 5/120（4.2%） | 9/120（7.5%） | 91/120（75.8%） | 9 |

- **护盾与停滞（表 6）。** 平均低速时长从 43.0 秒增至 63.7 秒。作者指出，速度受限后，近似相同的相机视野可能诱导模型反复给出朝向障碍的航点。
- **相机配置（表 4、7）。** 同一组 60 个 G1 用例中，改用基准相机（高 0.88 m、水平视场 120°、720 × 720）后，Alpamayo 通过数由 5 增至 26，仍有 30 次碰撞。Nav2 通过 42 次，发生 4 次碰撞。
- **仿真器与判定半径（表 5、8）。** 默认相机下，Alpamayo 在两个仿真器各通过 4 个用例，交集只有 1 个。离线把到达半径放宽到 5.0 m 时，Alpamayo 的 OSR 为 53.3%、ARR 为 27.5%、PASS 为 13.3%，同半径下 Nav2 的 PASS 为 77.5%。

## 🧮 具体实例：同一条轨迹怎么计分

按原文图 6a–c，在 IsaacSim 中让 G1 走 `uni_hall` 的 18.5 m 路线（厕所到后门，S0 无新增障碍）。Nav2 全程无接触，停在离目标 0.15 m 处，符合 0.60 m 的主判据。零样本 Alpamayo 在第 18 秒碰到看台，随后最接近目标时相距 0.86 m，回合结束时相距 9.10 m。将半径放宽到 3.0 m 后，轨迹曾入圈，计入 OSR。终点在圈外，ARR 与 PASS 均为零。

加护盾的 Alpamayo 在第 19 秒就发生接触，最终停在 0.47 m 处。在 0.60 m 的判据下，它计入 ARR 与 OSR，沿途碰撞使该回合的 PASS 为零。三条轨迹分别展示了安全停靠、经过目标附近后离开，以及带碰撞到达。表 8 的分数差异来自这些逐回合判定。

## ⚠️ 局限与结论

实验范围是可预先建图的两座重建场景、六条路线及一套零样本权重。移动行人与真实硬件、针对本体微调的 VLA、未建图场景仍待验证。基准相机同时改变高度、俯仰、视场和画幅，因而只能从结果判断整套相机配置的影响。对这批用例，Nav2 的优势在两款机器人、两个仿真器及各到达半径下均成立。
