# 从初稿到论文原句

每组 **Before** 是为讲解而写的初稿，**After** 为论文原句。先看两句的信息差，再读点评。例句保留原稿的宏、措辞和可能的拼写问题。借鉴论证方式时，请换成自己能证明的事实。

Each pair compares a constructed draft with one attributed sentence from a published paper's public manuscript. The notes explain the wider argument. Use your own evidence when rewriting.

[群组引用](#群组引用) · [图注](#图注) · [表注](#表注) · [诊断与附录](#诊断与附录) · [逐篇对照](#逐篇对照)

专题点评也会讨论相邻句，页面只引其中一句。每组出处指向该句所在的章节和归档行号。[核验索引](evidence/provenance.json)保留完整证据位置与指纹。每条引文仅合并换行和连续空白。

## 群组引用

### P027 · ICRA 2021 · [arXiv 2103.14127](https://arxiv.org/abs/2103.14127) · 群组引用

**Before · 构造**　Existing methods have many limitations, so we propose a better solution.

**After · 论文原句**

> In our approach a full explicit 3D reconstruction is not required.

出处　Related Work · 0008.tex L172 · P027-1

**点评**　按重建需要的视角分组。单视角歧义和多视角采集成本并列，最后仅撤去“完整显式重建”这一前提。避免扩写成零几何信息。

### P051 · CoRL 2021 · [arXiv 2107.10253](https://arxiv.org/abs/2107.10253) · 群组引用

**Before · 构造**　Prior work has explored skill learning extensively. We build on this research.

**After · 论文原句**

> Although being more efficient than RL over primitive actions, they still require many environment interactions to learn long-horizon tasks.

出处　Related Work · 0006.tex L12 · P051-2

**点评**　组引后立即给共同运算“提取再重组”。先承认相对原子动作的收益，再把瓶颈收窄到下游环境交互，最后交代两种数据的不同角色。转折句里的最高级无需模仿。

### P076 · CVPR 2020 · [arXiv 1910.03151](https://arxiv.org/abs/1910.03151) · 群组引用

**Before · 构造**　Many convolutions are efficient. Our attention module is more effective.

**After · 论文原句**

> As given in Table~\ref{table:channel_keep}, although these efficient convolutions involve less parameters, they show little effectiveness in attention module.

出处　Related Work · 0002.tex L105 · P076-3

**点评**　两组引文各支撑一类卷积。表格把“省参数”与“在注意力中有效”分开验证，转折落在交互邻域与核大小。保留原文语言瑕疵，不把原句当语法模板。

### P101 · NeurIPS 2022 · [arXiv 2203.12602](https://arxiv.org/abs/2203.12602) · 群组引用

**Before · 构造**　Recent approaches have achieved impressive results, but challenges remain.

**After · 论文原句**

> Instead, our VideoMAE aims to use the simple masked autoencoder with recent ViT backbones to perform data-efficient SSVP.

出处　Related Work · 0001.tex L193 · P101-4

**点评**　先概括对比学习及其增强和批量依赖，再交代像素预测已有先例，最后指明采用掩码自编码器与 ViT。避免把既有思想说成首创。

### P113 · ICLR 2022 · [arXiv 2106.08254](https://arxiv.org/abs/2106.08254) · 群组引用

**Before · 构造**　Contrastive learning has attracted considerable attention. Several methods address its limitations.

**After · 论文原句**

> BYOL~\citep{byol} and SimSiam~\citep{simsiam} further eliminate the requirement of negative samples, using various techniques to avoid representation collapse.

出处　Related Work · 0002.tex L566 · P113-5

**点评**　归类后解释正负对操作，再由负样本供给引出队列或大批量。随后转向另一支去负例路线，未直接跳到本文；这是保留反例。

## 图注

### P002 · T-RO 2022 · [arXiv 2109.01365](https://arxiv.org/abs/2109.01365) · 图注

**Before · 构造**　Comparison of tracking performance under various conditions.

**After · 论文原句**

> NMPC shows higher sensitivity to the gain selections when estimation latency appears.

出处　Simulation Experiments · 0012.tex L230 · P002-6

**点评**　对象是估计延迟下的两种控制器及位置 RMSE。点划线识别以往增益。结论限定在出现延迟时的增益敏感性，不能改成始终较差。

### P004 · T-RO 2019 · [arXiv 1905.09727](https://arxiv.org/abs/1905.09727) · 图注

**Before · 构造**　Our approach is more robust across different lighting conditions.

**After · 论文原句**

> With \textit{easy} and \textit{medium} illumination (on which the real model was trained on), the approaches achieve comparable performance.

出处　Experiments · 0006.tex L499 · P004-7

**点评**　任务完成率和两类训练源是比较对象；分别读已见光照与困难光照，作者解释与观察要分开，不能把暴露差异说成已随机控制。

### P026 · ICRA 2019 · [arXiv 1809.08495](https://arxiv.org/abs/1809.08495) · 图注

**Before · 构造**　Our method performs well on synthetic data.

**After · 论文原句**

> The point clouds are projected onto a spherical surface for visualization (car in red, pedestrian in blue).

出处　INTRODUCTION · 0001.tex L90 · P026-8

**点评**　第一句命名域差，第二句解释球面投影及红蓝类别，末句指向具体面板，保留训练域。

### P035 · IROS 2020 · [arXiv 2009.00784](https://arxiv.org/abs/2009.00784) · 图注

**Before · 构造**　Qualitative examples of our improved fusion framework.

**After · 论文原句**

> Dashed red box shows misses and solid red bounding box shows false positives.

出处　INTRODUCTION · 0002.tex L123 · P035-9

**点评**　先给四个分图的模态映射，再定义虚实红框对应的漏检与误检，最后只说能纠正图示两类错误。这是案例，不能替代全数据统计。

## 表注

### P070 · IJCV 2022 · [arXiv 2102.00463](https://arxiv.org/abs/2102.00463) · 表注

**Before · 构造**　Feature ablations demonstrate the effectiveness of our architecture.

**After · 论文原句**

> Note that the default setting of PV-RCNN++ does not use the voxel features $f_i^{(\text{pv}_{1, 2})}$ by considering its negligible gain and higher latency.

出处　Experiments · 0001.tex L821 · P070-10

**点评**　对象是体素集合抽象的特征组合。先定义帧率和固定检测头，再交代为何舍弃收益小却增加延迟的特征。

### P080 · CVPR 2024 · [arXiv 2312.14135](https://arxiv.org/abs/2312.14135) · 表注

**Before · 构造**　Results of the ablation studies.

**After · 论文原句**

> The LLaVA* denotes our VQA model without the visual search mechanism.

出处　Experiments · 0010.tex L52 · P080-11

**点评**　只定义移除搜索和替换检测器的行名，缺少结论句。读者可恢复比较设计，结论仍需正文或表格支持。

### P106 · ICML 2021 · [arXiv 2102.05095](https://arxiv.org/abs/2102.05095) · 表注

**Before · 构造**　TimeSformer offers superior efficiency.

**After · 论文原句**

> We observe that TimeSformer has lower inference cost despite having a larger number of parameters.

出处　Experiments · 0001.tex L577 · P106-12

**点评**　指定对照，区分参数、推理和训练成本。相同预训练条件限定最后一个比较；不要把参数量当运行时间。

### P109 · ICML 2021 · [arXiv 2012.12877](https://arxiv.org/abs/2012.12877) · 表注

**Before · 构造**　Comparison of DeiT variants in terms of speed and size.

**After · 论文原句**

> Smaller models have a lower parameter count, and a faster throughput.

出处　Experiments · 0002.tex L19–23 · P109-13

**点评**　先定模型族，再给可变维度、固定头维度和测时分辨率。把吞吐差异绑定到控制条件。条件也可在结论后补充。

## 诊断与附录

### P098 · NeurIPS 2022 · [arXiv 2204.14198](https://arxiv.org/abs/2204.14198) · 诊断与附录

**Before · 构造**　See the appendix for further details.

**After · 论文原句**

> We provide an illustration, more architectural details, and pseudo-code in Appendix~\maintoappref{app:transformer_resampler}.

出处　Approach · 0009.tex L165 · P098-14

**点评**　分别把训练、消融和重采样器伪代码指向不同目的地，保留自定义引用命令；复用前必须检查目标项目。

### P101 · NeurIPS 2022 · [arXiv 2203.12602](https://arxiv.org/abs/2203.12602) · 诊断与附录

**Before · 构造**　We use a suitable mask and achieve strong results. More details are in the appendix.

**After · 论文原句**

> When increasing the masking ratio from 75\% to 90\% for tube masking, the performance on SSV2 boosts from 68.0\% to 69.6\%.

出处　Experiments · 0001.tex L409 · P101-15

**点评**　引言用时间冗余预测重建捷径。实验固定 tube masking，在 SSV2 改比例并给两个端点。附录只收实现细节，不能把条件性结果写成普适最优。

### P109 · ICML 2021 · [arXiv 2012.12877](https://arxiv.org/abs/2012.12877) · 诊断与附录

**Before · 构造**　Our distillation strategy yields remarkable gains.

**After · 论文原句**

> We have also tested with true labels only but this reduces the benefit of the teacher and leads to a lower performance.

出处　Distillation through attention · 0006.tex L67 · P109-16

**点评**　前提是可获得强教师。额外普通类别标记与仅用真标签分别检查容量和监督解释。此处正文自足，无须杜撰附录键。

### P113 · ICLR 2022 · [arXiv 2106.08254](https://arxiv.org/abs/2106.08254) · 诊断与附录

**Before · 构造**　We train a strong vision model with extensive supplementary experiments.

**After · 论文原句**

> We also report linear probes on ImageNet in Appendix~\ref{app:linear_prob}.

出处　Experiments · 0002.tex L329 · P113-17

**点评**　恢复对象在摘要中写清楚。方法把词元化替代方案送到附录，实验把额外线性探针结果送去另一处，两个引用承担不同功能。

### P119 · ICLR 2024 · [arXiv 2309.16588](https://arxiv.org/abs/2309.16588) · 诊断与附录

**Before · 构造**　Our design solves the artifact problem and improves performance.

**After · 论文原句**

> Using register tokens effectively removes the norm outliers that were present previously.

出处　Experiments · 0007.tex L39–40 · P119-18

**点评**　先把异常值的位置表述为假设，新增寄存器后检查范数分布。另报 OpenCLIP 下游任务略降，紧邻给出分析指针。区分机制读出和任务读出。

## 逐篇对照

### P001 · T-RO 2021 · [arXiv 2109.13494](https://arxiv.org/abs/2109.13494) · Discussion

**Before · 构造**　The observed phenomenon can be attributed to the challenging nature of the evaluation.

**After · 论文原句**

> This phenomenon occurred because laterally displaced queries, which are generally difficult to recognize, are considered as correct rejections when they are missed.

出处　Discussion · 0014.tex L47 · P001-19

**点评**　点明计分规则怎样把漏检变成正确拒绝，解释看似反常的趋势。

先分开旋转与横向换道，再解释 PC 与 CC 各消除什么变化。用多车道场景里一个找到闭环、一个漏检的反例收束，不能把一种不变性推广到所有安装高度。

### P002 · T-RO 2022 · [arXiv 2109.01365](https://arxiv.org/abs/2109.01365) · Introduction

**Before · 构造**　High-speed drone flight requires a highly capable control solution.

**After · 论文原句**

> An accurate trajectory-tracking controller is required to safely execute high-speed trajectories in cluttered environments.

出处　Introduction · 0007.tex L16 · P002-20

**点评**　把安全、高速、拥挤环境同时压进轨迹跟踪要求。

用轨迹可行性重排控制器比较。单点跟踪与多步预测在可行段接近，超过可行包络后 NMPC 有优势，须同时交代求解代价。

### P003 · T-RO 2020 · [arXiv 1907.13098](https://arxiv.org/abs/1907.13098) · Related Work and Background

**Before · 构造**　This important aspect remains largely unexplored in existing work.

**After · 论文原句**

> In contrast, few studies have explicitly exploited this concurrency in representation learning.

出处　Related Work and Background · 0004.tex L34 · P003-21

**点评**　承接上一句的同步信息，限定空白在表征学习如何利用同步性。

从视觉和触觉同时到达却性质不同切入。潜变量学习用跨模态配对，拆掉配对损失比只给完整策略成功率更能说明监督信号的作用。

### P004 · T-RO 2019 · [arXiv 1905.09727](https://arxiv.org/abs/1905.09727) · Method

**Before · 构造**　The framework is also highly practical for real-world deployment.

**After · 论文原句**

> Note however that at test time no privileged information is needed and the quadrotor relies on image data only.

出处　Method · 0004.tex L55 · P004-22

**点评**　把测试时的输入与训练特权信息分开，防止读者误判部署条件。

全局地图对移动门不稳定，于是把局部方向和速度交给网络，执行交给控制器。去掉背景随机化的过门失败解释迁移收益，歧义路线仍另议。

### P005 · T-RO 2022 · [arXiv 2103.07899](https://arxiv.org/abs/2103.07899) · Experimental Results

**Before · 构造**　We evaluate the system using a powerful stereo vision sensor.

**After · 论文原句**

> The VI-Sensor provides two cameras as a stereo pair and we only use the left one for all experiments.

出处　Experimental Results · 0002.tex L687 · P005-23

**点评**　交代硬件能力与实际启用的通道，免得把单目实验读成双目。

用 VIO 漂移与卫星测量噪声的冲突引出紧耦合。分别移去或比较伪距和多普勒，区分约束长期漂移与平滑短期运动的证据。

### P006 · T-RO 2021 · [arXiv 2001.04420](https://arxiv.org/abs/2001.04420) · CONCLUSIONS AND FUTURE WORK

**Before · 构造**　The system is ready for fully autonomous flight.

**After · 论文原句**

> We also plan to use onboard estimation algorithms like VIO instead of an external motion capture system for the real hardware experiments.

出处　CONCLUSIONS AND FUTURE WORK · 0001.tex L1029 · P006-24

**点评**　把机载 VIO 列为计划，并写明当前使用外部动捕，防止未来能力冒充实测结果。

将未知区高速规划与已知自由区应急制动分配给两条轨迹。关闭安全后备时的碰撞比平均速度更直接检验设计理由。

### P007 · T-RO 2026 · [arXiv 2411.11609](https://arxiv.org/abs/2411.11609) · Failure Cases

**Before · 构造**　Despite its success, our method still faces several important challenges.

**After · 论文原句**

> Although the method is effective in finding open-vocabulary targets in both simulation and real-world environments, identifying these targets from multiple views remains challenging.

出处　Failure Cases · 0001.tex L595 · P007-25

**点评**　先界定已验证的环境，再定位剩余困难为跨视角辨认。

用多视角语义冲突引出对象地图与博弈搜索。分别读成功率和路径效率，成功更多不意味着路径更省，末尾回到跨视角分数不稳定。

### P008 · T-RO 2023 · [arXiv 2202.12796](https://arxiv.org/abs/2202.12796) · Results

**Before · 构造**　Unsuccessful trials are recorded according to the evaluation protocol.

**After · 论文原句**

> Any one of the three actions is marked as having failed if no object is successfully picked up.

出处　Results · 0001.tex L649 · P008-26

**点评**　操作性定义让三种动作共享同一失败判据。

把单一抓取机理的覆盖不足改写为模式选择问题。预包络与方向分别消融，末尾区分检测和执行器造成的失败。

### P009 · IJRR 2019 · [arXiv 1808.00177](https://arxiv.org/abs/1808.00177) · begin{abstract}

**Before · 构造**　Our approach exhibits impressive sim-to-real generalization.

**After · 论文原句**

> Our policies transfer to the physical robot despite being trained entirely in simulation.

出处　begin{abstract} · 0012.tex L89–90 · P009-27

**点评**　同句给出训练域和验证域，读者可以判断迁移方向。

实体手采样昂贵，仿真随机化与记忆策略回应迁移问题。实体连续旋转次数和无随机化对照建立证据，再用不同物体检验推广。

### P010 · IJRR 2020 · [arXiv 1904.09251](https://arxiv.org/abs/1904.09251) · begin{abstract}

**Before · 构造**　State estimation is essential for advanced legged robots.

**After · 论文原句**

> Legged robots require knowledge of pose and velocity in order to maintain stability and execute walking paths.

出处　begin{abstract} · 0012.tex L50 · P010-28

**点评**　点出所需状态量与依赖这些量的控制目标。

把初始误差如何破坏线性化放在群上误差定义之前。随机初始化检验收敛，对加入偏置后理论不再精确及不可观方向仍漂移分别交代。

### P011 · IJRR 2021 · [arXiv 1910.02860](https://arxiv.org/abs/1910.02860) · Related Work

**Before · 构造**　Existing controllers differ substantially from our approach.

**After · 论文原句**

> In contrast to our approach, they use a constant grasping force and discrete slow actions.

出处　Related Work · 0001.tex L183 · P011-29

**点评**　把 prior work 与本文的差别落在力的设定和动作离散性上。

从滑动与握紧的冲突引出触觉闭环。用重抓次数和跨线缆测试区分控制稳定性与材质适应，速度上升带来的代价也保留。

### P012 · IJRR 2019 · [arXiv 1909.12837](https://arxiv.org/abs/1909.12837) · DISCUSSION AND FUTURE WORK

**Before · 构造**　The system may struggle in challenging outdoor scenarios.

**After · 论文原句**

> On the other hand, featureless environments, such as for example flat fields or straight corridors, are equally challenging.

出处　DISCUSSION AND FUTURE WORK · 0002.tex L1177 · P012-30

**点评**　用平地和直廊指认同一类几何信息不足，便于复现实验。

以局部不稳定和整体视角依赖夹出中间表征。分开评估描述子定位及接入里程计后的漂移，最后指明重复结构与缺少结构是两种失败。

### P013 · IJRR 2021 · [arXiv 2006.14091](https://arxiv.org/abs/2006.14091) · Experiments

**Before · 构造**　More demonstrations significantly accelerate convergence across tasks.

**After · 论文原句**

> Initializing with three instead of one demonstration improves convergence significantly only on the Driver and Lunar Lander domains.

出处　Experiments · 0006.tex L95 · P013-31

**点评**　给出比较起点、终点及仅有收益的任务，限制结论外推。

把示范当作粗粒度初始化、偏好当作局部修正，再比较信息增益和示范顺序。低质示范与线性奖励限定收益。

### P014 · IJRR 2021 · [arXiv 2006.06444](https://arxiv.org/abs/2006.06444) · Introduction

**Before · 构造**　The predicted quantities must satisfy several practical constraints.

**After · 论文原句**

> The predicted values are subjected to downstream constraints, for example, arising from robot kinematics and collision avoidance.

出处　Introduction · 0006.tex L74 · P014-32

**点评**　把抽象的下游约束落实到运动学和避碰。

难手写的倾倒约束由高斯过程学习，输出仍送给运动规划器。先评约束质量再评规划成功，部分可观测执行留作边界。

### P015 · IJRR 2023 · [arXiv 2107.09822](https://arxiv.org/abs/2107.09822) · Limitations

**Before · 构造**　Our framework could be made more flexible in the future.

**After · 论文原句**

> Finally, our particular formulation is restricted to leveraging only a single control prior for guiding an RL agent.

出处　Limitations · 0002.tex L845 · P015-33

**点评**　把可扩展性问题定位到单一控制先验。

不确定性决定偏向安全先验还是学习策略。分布外到达检验保守性，明确单峰和单先验限制。

### P016 · IJRR 2024 · [arXiv 2401.08553](https://arxiv.org/abs/2401.08553) · Functional Manipulation Benchmark

**Before · 构造**　The proposed benchmark is highly demanding for robotic assembly.

**After · 论文原句**

> Our assembly tasks require inserting objects with diverse shapes into their matching slots, which requires performing fine-grained precise manipulation.

出处　Functional Manipulation Benchmark · 0003.tex L49 · P016-34

**点评**　把任务难度联系到异形物体与匹配槽位之间的精细操作。

把接触丰富度和泛化同时纳入装配任务。力觉与深度的方向不同，再用扁平和分层对照定位多阶段误差。

### P017 · RA-L 2020 · [arXiv 2005.14679](https://arxiv.org/abs/2005.14679) · begin{abstract}

**Before · 构造**　We present an innovative tactile sensing solution for robotics.

**After · 论文原句**

> As a step towards enabling better robotic manipulation, we introduce DIGIT, an inexpensive, compact, and high-resolution tactile sensor geared towards in-hand manipulation.

出处　begin{abstract} · 0001.tex L1 · P017-35

**点评**　用名称、器件类别、设计属性和用途界定贡献。

将器件尺寸与控制计算分开评估，关键点动力学缩短规划时间，实物掉落仍说明闭环有缺口。

### P018 · RA-L 2021 · [arXiv 2010.08196](https://arxiv.org/abs/2010.08196) · Introduction

**Before · 构造**　LiDAR methods are sometimes unreliable in complex environments.

**After · 论文原句**

> When the UAV is operating in cluttered environments where no strong features are present, the LiDAR-based solution easily degenerates.

出处　Introduction · 0001.tex L149 · P018-36

**点评**　将场景限定为缺少强特征的拥挤环境，指出退化条件。

先点出量测维度导致的求逆代价，再把增益计算转到状态维度。点数变化验证耗时，静止初始化单列。

### P019 · RA-L 2019 · [arXiv 1907.01531](https://arxiv.org/abs/1907.01531) · begin{abstract}

**Before · 构造**　We introduce a new planning framework with broad applicability.

**After · 论文原句**

> In this paper, we propose a robust and efficient quadrotor motion planning system for fast flight in 3-D complex environments.

出处　begin{abstract} · 0001.tex L56 · P019-37

**点评**　标题式首句给出平台、运动状态和运行空间；效率仍须后文证明。

按搜索、轨迹平滑和时间调整分解可行性；用栅格变粗时速度与成功率相反变化限定效率主张。

### P020 · RA-L 2019 · [arXiv 1809.03531](https://arxiv.org/abs/1809.03531) · POLICY REPRESENTATION

**Before · 构造**　Partial observability introduces a major challenge for each agent.

**After · 论文原句**

> However, an agent needs to have access to information about its goal, which is often outside of its FOV.

出处　POLICY REPRESENTATION · 0001.tex L207 · P020-38

**点评**　说明策略缺哪条信息，以及局部视场为什么提供不了它。

用局部共享策略回应规模问题，分别报告稀疏与密集场景的扩展性；明确方法不完备。

### P021 · RA-L 2021 · [arXiv 2103.06011](https://arxiv.org/abs/2103.06011) · Discussion

**Before · 构造**　Standard cameras are less reliable under difficult lighting.

**After · 论文原句**

> Standard cameras, for example, rely on increasing the exposure time, which introduces a significant amount of motion blur.

出处　Discussion · 0001.tex L97 · P021-39

**点评**　曝光时间和运动模糊构成可检验的因果链。

从夜间曝光切到同步事件双目和深度生成。跨集重训后仍按昼夜拆分，夜间真值稀疏是额外偏差。

### P022 · RA-L 2022 · [arXiv 2202.08449](https://arxiv.org/abs/2202.08449) · Introduction

**Before · 构造**　Single-vehicle perception still has several well-known limitations.

**After · 论文原句**

> Despite recent advances in single-vehicle perception, the individual viewpoint often results in degraded perception in long-range or occluded areas.

出处　Introduction · 0002.tex L107 · P022-40

**点评**　用单一视点解释远距和遮挡两种退化。

单视点遮挡引出协作仿真，依次辨别伙伴信息的相似性和互补性，声明未模拟通信延迟。

### P023 · RA-L 2025 · [arXiv 2310.07937](https://arxiv.org/abs/2310.07937) · Failure Cases

**Before · 构造**　Detector errors can negatively affect overall navigation performance.

**After · 论文原句**

> In some cases, robots stop prematurely at positions distant from the actual target due to incorrect detections.

出处　Failure Cases · 0001.tex L442 · P023-41

**点评**　把错误检测与提前停车、离目标过远的可见后果相连。

让视觉语言模型只做前沿分配，局部路径交给规划器。分别核对语义地图和团队规模，把误检测停车与探索失败分开。

### P024 · RA-L 2024 · [arXiv 2404.13696](https://arxiv.org/abs/2404.13696) · Limitations

**Before · 构造**　Further extensions to more complex settings are desirable.

**After · 论文原句**

> Finally, we currently consider relatively simple, single-step tasks.

出处　Limitations · 0001.tex L2202–2203 · P024-42

**点评**　用单步这一可辨认的条件描述任务范围。

用任务需要的粒度解释信息瓶颈聚类。对照保留对象数与精度，再区分在线丢帧、过聚类和单步任务假设。

### P025 · ICRA 2019 · [arXiv 1812.03201](https://arxiv.org/abs/1812.03201) · Discussion and Future Work

**Before · 构造**　Real-world deployment requires additional engineering effort.

**After · 论文原句**

> A limitation of our method is that it requires a carefully crafted vision setup to infer positions and angles in the real world.

出处　Discussion and Future Work · 0004.tex L10 · P025-43

**点评**　给出依赖的传感配置、估计量和应用环境。

接触和摩擦难以精确写入控制器，将动作拆成手工项与学习残差。倾斜扰动下和手工控制比较，视觉定位依赖限制外推。

### P026 · ICRA 2019 · [arXiv 1809.08495](https://arxiv.org/abs/1809.08495) · begin{abstract}

**Before · 构造**　Obtaining sufficient training data is a major challenge.

**After · 论文原句**

> Training models for point cloud segmentation requires large amounts of labeled point-cloud data, which is expensive to obtain.

出处　begin{abstract} · 0001.tex L77 · P026-44

**点评**　把成本归因到具体任务所需的成规模点云标注。

把掉点噪声与合成数据缺失强度分开。上下文聚合与强度重建对应不同缺口，分步列出真实域和跨域结果，避免声称域差消失。

### P027 · ICRA 2021 · [arXiv 2103.14127](https://arxiv.org/abs/2103.14127) · Related Work

**Before · 构造**　Previous search procedures have limited effectiveness.

**After · 论文原句**

> However, the cross-entropy method does not work well in the higher dimensional 6-DoF grasp space.

出处　Related Work · 0008.tex L174 · P027-45

**点评**　限定到交叉熵法与六自由度抓取空间，避免泛指所有搜索。

以前端分割、重建误差累积为动机，改由观测点承载接触位置。区分首次抓取和总体成功，最大夹宽与小物体置信度仍限性能。

### P028 · ICRA 2019 · [arXiv 1807.00412](https://arxiv.org/abs/1807.00412) · System Architecture

**Before · 构造**　We adopt a simple and effective representation of the state.

**After · 论文原句**

> However, for the tasks we consider, the observation itself serves as a good enough approximation of the state.

出处　System Architecture · 0010.tex L8 · P028-46

**点评**　明确观测近似状态只对所考察的任务成立。

相机与车况近似状态，接管前行驶距离作奖励。实际安全员、低速和私有道路限定结果，未接管不等于能完成导航任务。

### P029 · ICRA 2019 · [arXiv 1809.10732](https://arxiv.org/abs/1809.10732) · Related work

**Before · 构造**　Mixture models are notoriously challenging to train.

**After · 论文原句**

> However, MDNs are often difficult to train in practice due to numerical instabilities when operating in high-dimensional spaces.

出处　Related work · 0007.tex L77 · P029-47

**点评**　将训练困难关联到高维空间中的数值不稳定。

路口多种意图的均值可能不是可行轨迹。只把误差传给匹配模式，结合模式数实验与直行样本占比解释改进的适用范围。

### P030 · ICRA 2024 · [arXiv 2312.03275](https://arxiv.org/abs/2312.03275) · Vision-Language Frontier Maps

**Before · 构造**　The value map provides a richer semantic representation.

**After · 论文原句**

> However, the value map differs in that it has two channels representing semantic value scores and confidence scores.

出处　Vision-Language Frontier Maps · 0007.tex L57 · P030-48

**点评**　用两个通道各自保存的量解释结构差异。

几何前沿决定能去哪里，语义价值决定先去哪里。用楼梯任务暴露二维地图少一维带来的边界，而非一概归咎于语言模型。

### P031 · ICRA 2023 · [arXiv 2209.07753](https://arxiv.org/abs/2209.07753) · begin{abstract}

**Before · 构造**　LLMs unlock exciting opportunities for the future of robot programming.

**After · 论文原句**

> We find that these code-writing LLMs can be re-purposed to write robot policy code, given natural language commands.

出处　begin{abstract} · 0001.tex L2 · P031-49

**点评**　把语言输入、生成物与用途说全，避免把写代码等同于可靠执行。

把语言到控制拆为程序生成和已有接口调用。层次生成与平铺生成的对照检验递归补全，代码正确性仍受接口表达能力限制。

### P032 · ICRA 2023 · [arXiv 2211.07214](https://arxiv.org/abs/2211.07214) · INTRODUCTION

**Before · 构造**　Obtaining good training labels remains challenging.

**After · 论文原句**

> Although pose errors in training data could be corrected offline, this labeling process could be expensive and imperfect.

出处　INTRODUCTION · 0002.tex L124 · P032-50

**点评**　分开写离线可修正性与标注成本，给下一步设计留出动机。

位姿噪声先使特征错位，检测框与不确定性再约束相对位姿。比较不同噪声水平，不能把免真值位姿监督写成免检测误差。

### P033 · IROS 2020 · [arXiv 1907.03961](https://arxiv.org/abs/1907.03961) · Limitation of the CLEAR Metrics

**Before · 构造**　The evaluation metrics can be sensitive to certain settings.

**After · 论文原句**

> In fact, we observed that different confidence thresholds can significantly affect the performance of the CLEAR metrics.

出处　Limitation of the CLEAR Metrics · 0002.tex L227 · P033-51

**点评**　用具体阈值和指标族说明评价对哪一项设置敏感。

用简单三维过滤与关联建立基线。独立讨论阈值改变评价分数及三维状态对身份切换的作用，比较须保持检测输入一致。

### P034 · IROS 2021 · [arXiv 2012.05877](https://arxiv.org/abs/2012.05877) · Limitations and Future Work

**Before · 构造**　Our approach still needs substantial optimization to be practical.

**After · 论文原句**

> Also, currently iNeRF takes around 20 seconds to run 100 optimization steps, which prevents it from being practical for real-time use.

出处　Limitations and Future Work · 0003.tex L668 · P034-52

**点评**　把优化次数兑换为墙钟时间，再判断能否实时部署。

固定场景网络后把光度残差回传到位姿。射线采样实验检验梯度信息，报告运行时间并把光照、遮挡列为建模缺口。

### P035 · IROS 2020 · [arXiv 2009.00784](https://arxiv.org/abs/2009.00784) · Related Work

**Before · 构造**　Different sensing modalities have complementary advantages.

**After · 论文原句**

> These image-based methods are promising, but when compared to LiDAR-based techniques, they generate much less accurate 3D bounding boxes.

出处　Related Work · 0002.tex L148 · P035-53

**点评**　比较落在三维框精度上；承认前景后限定弱项。

将融合放在候选被抑制之前，用投影重合与置信度重评分。按距离切片显示何处有益；候选没被召回时重评分无法凭空恢复。

### P036 · IROS 2019 · [arXiv 1903.01864](https://arxiv.org/abs/1903.01864) · The Proposed Frustum ConvNet

**Before · 构造**　Voxelization is not always an optimal representation.

**After · 论文原句**

> Although voxels may densely cover the entire 3D space, their sizes and grid positions do not take object boundaries into account.

出处　The Proposed Frustum ConvNet · 0002.tex L133 · P036-54

**点评**　承认空间覆盖的好处，再指出网格与物体边界无关的代价。

固定体素不跟物体边界对齐，沿候选视锥分组并细化框。说明哪些数据集启用细化，前端二维候选仍是条件。

### P037 · IROS 2019 · [arXiv 1905.02082](https://arxiv.org/abs/1905.02082) · Limitations and Handling Invalid Measurements

**Before · 构造**　This solution is subject to certain assumptions about sensing.

**After · 论文原句**

> However, this solution assumes that nothing appears closer than the minimum range of the depth sensor.

出处　Limitations and Handling Invalid Measurements · 0001.tex L311 · P037-55

**点评**　把最近可测距离写成场景前提，为越界反例提供依据。

以动态对象污染地图解释为什么要剔除后再配准。未重访区域仍会残留目标，指出方法需要重新观察自由空间。

### P038 · IROS 2024 · [arXiv 2309.10062](https://arxiv.org/abs/2309.10062) · Introduction

**Before · 构造**　Natural language makes multi-agent planning more challenging.

**After · 论文原句**

> These challenges intensify when tasks are described in natural language, as such descriptions can lack precision and completeness.

出处　Introduction · 0002.tex L124 · P038-56

**点评**　把语言的不精确与不完整拆成两个具体困难。

将异构分配拆成分解、组队和分配。消融组队并设置技能不可行情景，检查系统能否拒绝而非强行分配。

### P039 · IROS 2023 · [arXiv 2302.14355](https://arxiv.org/abs/2302.14355) · Conclusion

**Before · 构造**　GraspCLIP exhibits superior performance on the proposed benchmark.

**After · 论文原句**

> Evaluation on a custom dataset demonstrates that GraspCLIP outperforms established baselines with object grounding only.

出处　Conclusion · 0003.tex L7 · P039-57

**点评**　交代自建数据及对照只做目标定位，避免无限外推。

抓对物体不等于抓对用于任务的部位。交换粗定位和功能定位顺序检验依赖，重遮挡与平面抓取限制仍在。

### P040 · IROS 2025 · [arXiv 2407.03162](https://arxiv.org/abs/2407.03162) · System Evaluation

**Before · 构造**　Our method supports efficient retargeting for complex hands.

**After · 论文原句**

> Our method retargets hand motion on the Ability hand, handling loop joints at a speed comparable to retargeting without loop joints.

出处　System Evaluation · 0012.tex L8 · P040-58

**点评**　指定手型、额外关节约束与速度参照，后续可补时间值。

用四连杆被动关节降维解释如何兼顾实时性。剪刀任务反例将失败归到手型能力，触觉收益也须单独验证。

### P041 · RSS 2021 · [arXiv 2107.04034](https://arxiv.org/abs/2107.04034) · begin{abstract}

**Before · 构造**　The components enable highly responsive adaptation.

**After · 论文原句**

> The combination of these components enables the robot to adapt to novel situations in fractions of a second.

出处　begin{abstract} · 0001.tex L123 · P041-59

**点评**　把响应速度定位到亚秒量级，不冒充精确延迟测量。

从部署不可见的环境参数引出历史估计。实机关闭适应模块诊断依赖，楼梯和多腿受阻说明本体感知的盲区。

### P042 · RSS 2019 · [arXiv 1812.03079](https://arxiv.org/abs/1812.03079) · Introduction

**Before · 构造**　We adopt effective intermediate representations for driving.

**After · 论文原句**

> But to reduce sample complexity, we opt for mid-level input and output representations that take advantage of perception and control components.

出处　Introduction · 0008.tex L15 · P042-60

**点评**　先写样本成本，再引入感知与控制模块提供的中层表示。

专家数据规模无法覆盖闭环偏移。加入轨迹扰动与碰撞损失，比较开环路点误差和闭环行为，防止代理指标替代安全结果。

### P043 · RSS 2019 · [arXiv 1812.11103](https://arxiv.org/abs/1812.11103) · Introduction

**Before · 构造**　The policy can be learned with remarkably little real-world experience.

**After · 论文原句**

> The training requires about 400 rollouts, equating to about two hours of real-world time.

出处　Introduction · 0003.tex L103 · P043-61

**点评**　同一训练代价同时给出回合数和实机时间。

把温度调参写成熵约束下的对偶更新。统一超参对照后报告真实训练时间，并披露每回合重置仍需人工。

### P044 · RSS 2020 · [arXiv 1910.13439](https://arxiv.org/abs/1910.13439) · Introduction

**Before · 构造**　Existing approaches make several restrictive assumptions.

**After · 论文原句**

> But much of this success has come at the price of making a key assumption: rigidity of objects.

出处　Introduction · 0004.tex L6 · P044-62

**点评**　用已述成绩引出其共同前提，落点是物体刚性。

先学随机抓取条件下的放置价值，再反推抓取。独立动作策略失效揭示条件依赖，硬件迁移仍依赖标定。

### P045 · RSS 2022 · [arXiv 2204.02296](https://arxiv.org/abs/2204.02296) · Experimental Setup

**Before · 构造**　We follow an appropriate evaluation protocol for ScanNet.

**After · 论文原句**

> Consequently, for the ScanNet sequences, we only evaluate in visible regions, where the SDF attains strictly positive values.

出处　Experimental Setup · 0001.tex L531 · P045-63

**点评**　写清可见区域和符号条件，避免把局部评价误读成全场景。

表面附近和远离表面分开计量，定位距离场优势。孔洞补全是模型推断，不能据此断言未见区域几何真实。

### P046 · RSS 2023 · [arXiv 2212.06817](https://arxiv.org/abs/2212.06817) · Experiments

**Before · 构造**　We extensively investigate the benefits of data scaling.

**After · 论文原句**

> How do generalization metrics change with varying amounts of data quantity and data diversity?

出处　Experiments · 0001.tex L325 · P046-64

**点评**　把数据量与多样性列为不同自变量，直接导向可区分的实验。

将多任务数据写成数量与多样性两条轴。比较削减方式及混合形态训练，区分混合后受益与直接迁移成功。

### P047 · RSS 2023 · [arXiv 2304.13705](https://arxiv.org/abs/2304.13705) · Introduction

**Before · 构造**　These tasks call for advanced manipulation capabilities.

**After · 论文原句**

> Each of these steps requires high precision, delicate hand-eye coordination, and rich contact.

出处　Introduction · 0001.tex L102 · P047-65

**点评**　明确精度、手眼协调与接触三种操作要求。

动作分块缓解累积误差，过长却损失反应性。长度拐点与移除条件生成模块是两个不同诊断。

### P048 · RSS 2024 · [arXiv 2402.16796](https://arxiv.org/abs/2402.16796) · Limitations

**Before · 构造**　Hardware experiments present additional challenges.

**After · 论文原句**

> Additionally, given the considerable weight and cost associated with the humanoid robot, the occurrence of falls can sometimes result in broken parts.

出处　Limitations · 0001.tex L435 · P048-66

**点评**　把跌倒的风险落实为零件损坏，注明发生条件。

从人体和平台自由度差距推出上下身目标不对称。强跟踪产生步态伪影，去正则出现实机无法接受的高频抖动。

### P049 · CoRL 2021 · [arXiv 2202.00164](https://arxiv.org/abs/2202.00164) · begin{abstract}

**Before · 构造**　We learn dexterous grasping from rich, real-world data.

**After · 论文原句**

> We propose DexVIP, an approach to learn dexterous robotic grasping from human-object interactions present in in-the-wild YouTube videos.

出处　begin{abstract} · 0001.tex L2 · P049-67

**点评**　具体交代人、物、交互形式与数据来源。

把灵巧手高维探索与人手相似性连起来。视频姿态只作接触时的引导，另看成功和稳定性，奖励直接优化的姿态相似度不能单独证明自然性。

### P050 · CoRL 2022 · [arXiv 2212.01247](https://arxiv.org/abs/2212.01247) · Limitations

**Before · 构造**　Tracking quality may be affected by prediction errors.

**After · 论文原句**

> However, if the category is estimated incorrectly, object identity may not be preserved.

出处　Limitations · 0005.tex L273 · P050-68

**点评**　将上游类别判断与跨帧身份保持联系起来，保留可能性。

先统一到世界坐标再关联，跨镜头轨迹又帮助学习运动。身份切换对应核心动机；分类错时身份仍可能中断。

### P051 · CoRL 2021 · [arXiv 2107.10253](https://arxiv.org/abs/2107.10253) · Approach

**Before · 构造**　The method benefits from access to complementary datasets.

**After · 论文原句**

> We assume access to two types of datasets: a large task-agnostic offline dataset and a small task-specific demonstration dataset.

出处　Approach · 0003.tex L21 · P051-69

**点评**　用规模、任务相关性和数据类型写清学习前提。

示范覆盖内外需要不同技能分布。分别只用后验或移去后验的对照检验两端，不能只与逐步模仿比较。

### P052 · CoRL 2021 · [arXiv 2110.15142](https://arxiv.org/abs/2110.15142) · Problem Statement

**Before · 构造**　We formalize the imitation problem in a principled manner.

**After · 论文原句**

> We formalize the demonstrators and the imitator each as a standard Markov decision process (MDP).

出处　Problem Statement · 0001.tex L153 · P052-70

**点评**　点明示范者和模仿者分别建模，为后续对照留出接口。

把动力学差异改写成模仿者能否实现某轨迹，再按可行性重加权。困难示范增多是压力测试，可行不保证最优。

### P053 · CoRL 2022 · [arXiv 2209.05451](https://arxiv.org/abs/2209.05451) · Results

**Before · 构造**　Success is measured using a straightforward scoring scheme.

**After · 论文原句**

> Evaluations are scored either 0 for failures or 100 for complete successes.

出处　Results · 0001.tex L277 · P053-71

**点评**　明确两种终态如何计分；不能据此推断部分成功的规则。

由连续回归的噪声引出体素与离散动作。除总体比较外，插销等精细任务说明离散化和规划器边界。

### P054 · CoRL 2023 · [arXiv 2306.08776](https://arxiv.org/abs/2306.08776) · Related Work

**Before · 构造**　Existing planners use a variety of uncertainty models.

**After · 论文原句**

> A popular approach to account for uncertainty in motion planning is to assume knowledge of the uncertainty distribution.

出处　Related Work · 0005.tex L6 · P054-72

**点评**　按是否已知不确定性分布划分方法族。

从概率失配和最坏情形保守性的两难引出在线适应。比较碰撞时交代离线地图依赖，把理论遗憾与硬件风险分开。

### P055 · CoRL 2023 · [arXiv 2309.16077](https://arxiv.org/abs/2309.16077) · Introduction

**Before · 构造**　We use a powerful encoder to obtain better representations.

**After · 论文原句**

> We adopt a contrastive encoder as the Koopman embedding function to learn the linear latent representation of the original nonlinear system.

出处　Introduction · 0003.tex L134 · P055-73

**点评**　给出编码器在 Koopman 模型中的角色和要学习的表征。本文硬件验证陈述冲突，勿将结论当范例。

任务代价优先于模型误差，像素预测与控制的错位是关键诊断。实机章节写 TurtleBot 部署，结论又称只验证仿真；该稿只作方法措辞与矛盾审计，不采信矛盾的验证结论。

### P056 · CoRL 2024 · [arXiv 2410.03645](https://arxiv.org/abs/2410.03645) · Experiment: Task and Data Generation

**Before · 构造**　Visual inputs are highly beneficial for task generation.

**After · 论文原句**

> Without visual data as input, the performance of the pipeline deteriorates with significantly lower success rates in task generation under both criteria.

出处　Experiment: Task and Data Generation · 0011.tex L40 · P056-74

**点评**　用去除视觉输入的方向性变化定位证据，两项标准须在附近定义。

分开验证任务生成与下游策略。前者删视觉、重采样或提示链，后者比真实、仿真、混合训练，避免把仿真生成成功当作实机成功。

### P057 · TPAMI 2019 · [arXiv 1812.08008](https://arxiv.org/abs/1812.08008) · Failure Case Analysis

**Before · 构造**　Occlusions can significantly affect the quality of our approach.

**After · 论文原句**

> Body occlusion can also lead to false negatives and high localization error.

出处　Failure Case Analysis · 0001.tex L891 · P057-75

**点评**　将遮挡分解为漏检与定位偏差两种后果。

以人数增加时的检测成本引出整体预测。交换亲和场和置信图精炼顺序，检验方向性；拥挤遮挡解释误连。

### P058 · TPAMI 2020 · [arXiv 1908.07919](https://arxiv.org/abs/1908.07919) · begin{abstract}

**Before · 构造**　Our network produces highly informative features.

**After · 论文原句**

> Instead, our proposed network, named as High-Resolution Network (HRNet), maintains high-resolution representations through the whole process.

出处　begin{abstract} · 0006.tex L166–167 · P058-76

**点评**　直接指出持续保持高分辨率的阶段范围。

并行保持高分辨率与反复融合是不同主张。对比只在末端融合和反复融合，防止把全部收益写给分辨率。

### P059 · TPAMI 2019 · [arXiv 1904.01169](https://arxiv.org/abs/1904.01169) · begin{abstract}

**Before · 构造**　Existing methods have limitations in modeling scale.

**After · 论文原句**

> However, most existing methods represent the multi-scale features in a layer-wise manner.

出处　begin{abstract} · 0002.tex L131–132 · P059-77

**点评**　把批评限定在建模层级，为层内多尺度表示铺垫。

将层间多尺度改写为层内感受野问题。逐步增加尺度并检查固定计算量时的通道宽度，说明收益为何可能饱和。

### P060 · TPAMI 2022 · [arXiv 2104.07636](https://arxiv.org/abs/2104.07636) · Introduction

**Before · 构造**　Our training objective is simpler and more effective.

**After · 论文原句**

> In contrast to GANs that require inner-loop maximization, we minimize a well-defined loss function.

出处　Introduction · 0025.tex L132–133 · P060-78

**点评**　通过优化步骤的差异界定对照，避免不必要的优越性判断。

从一对多逆问题引出条件去噪。人评、像素误差和低分辨率一致性回答不同问题，真实纹理丢失限制可用场景。

### P061 · TPAMI 2019 · [arXiv 1906.09756](https://arxiv.org/abs/1906.09756) · begin{abstract}

**Before · 构造**　Increasing the threshold has a major impact on detector performance.

**After · 论文原句**

> While the commonly used threshold of 0.5 leads to noisy (low-quality) detections, detection performance frequently degrades for larger thresholds.

出处　begin{abstract} · 0001.tex L126 · P061-79

**点评**　点出低阈值和高阈值各自的代价，形成需要解释的矛盾。

同时点出正样本稀少与候选质量错配。级联重采样让每一级匹配输入质量，单独提高阈值是反例。

### P062 · TPAMI 2019 · [arXiv 1905.04757](https://arxiv.org/abs/1905.04757) · Related work

**Before · 构造**　The dataset may be insufficient for reliable evaluation.

**After · 论文原句**

> The small number of samples and fixed camera viewpoints are the limitations of this dataset.

出处　Related work · 0001.tex L504 · P062-80

**点评**　把不足拆成样本数量和相机视角两个可检查维度。

动作名称和身体部位的语义联系引出加权池化。减少辅助类别后性能下降，回扣数据规模；骨架仍缺物体细节。

### P063 · TPAMI 2025 · [arXiv 2502.20110](https://arxiv.org/abs/2502.20110) · Failure Cases and Limitations

**Before · 构造**　Our model performs less effectively in difficult scenes.

**After · 论文原句**

> Mirrors remain particularly challenging and ambiguous: without sufficient context, the model often interprets them as just a cavity and accommodates strong deformation.

出处　Failure Cases and Limitations · 0014.tex L141 · P063-81

**点评**　用镜子、上下文缺失和错误几何解释组成失败链。

跨相机问题引出方向与深度分离。边界损失单独消融，将镜面被解释为空腔的现象写成条件明确的反例。

### P064 · TPAMI 2024 · [arXiv 2306.17770](https://arxiv.org/abs/2306.17770) · Discussion of Failure Cases and Future Challenges

**Before · 构造**　There is still considerable room to improve the model.

**After · 论文原句**

> Consequently, one important direction for future research involves investigating methods to refine the alignment between predicted scores and the quality of the corresponding trajectory.

出处　Discussion of Failure Cases and Future Challenges · 0001.tex L962 · P064-82

**点评**　把后续工作落在分数与轨迹质量的校准上；原句还可精简。

共享场景编码解决重复计算，互导查询解决多主体交互。将时延、内存与精度分开，把分数排序错配留给局限。

### P065 · IJCV 2022 · [arXiv 2109.01134](https://arxiv.org/abs/2109.01134) · Conclusion, Limitations and Future Work

**Before · 构造**　Our approach generalizes effectively across diverse benchmarks.

**After · 论文原句**

> The experiments also reveal that CoOp is sensitive to noisy labels given the weak performance on Food101.

出处　Conclusion, Limitations and Future Work · 0001.tex L483 · P065-83

**点评**　保留 Food101 弱结果并提出噪声敏感性解释；若未控制噪声，勿把关联写成因果证明。

手工提示对措辞敏感，冻结模型只学习上下文。按示例数分层，噪声标签导致的弱表现限制泛化结论。

### P066 · IJCV 2021 · [arXiv 2004.02147](https://arxiv.org/abs/2004.02147) · begin{abstract}

**Before · 构造**　Our training strategy improves the model efficiently.

**After · 论文原句**

> Besides, a booster training strategy is designed to improve the segmentation performance without any extra inference cost.

出处　begin{abstract} · 0001.tex L107–109 · P066-84

**点评**　把增益和不增加推理成本这两个主张放在一起。

用细节与语义两路回应速度精度冲突。训练增强与测试开销分开；分辨率缩放是理解速度比较的必要条件。

### P067 · IJCV 2019 · [arXiv 1711.09078](https://arxiv.org/abs/1711.09078) · Introduction

**Before · 构造**　Optical flow may be unsuitable for video enhancement.

**After · 论文原句**

> However, precise flow estimation can be challenging and slow for many video enhancement tasks.

出处　Introduction · 0031.tex L10 · P067-85

**点评**　同时点明精度要求与运行成本，限定到视频增强场景。

把光流真值误差与应用目标分开。保持结构、改变训练目标，跨任务互换后退化说明表征有任务依赖。

### P068 · IJCV 2020 · [arXiv 2009.07736](https://arxiv.org/abs/2009.07736) · Preliminaries

**Before · 构造**　We account for localization quality in our evaluation.

**After · 论文原句**

> Localisation errors occur when prDets are not perfectly spatially aligned with gtDets.

出处　Preliminaries · 0012.tex L28 · P068-86

**点评**　用预测与真值的空间对齐定义误差；缩写须在前文建立。

先指出检测与关联各自偏差，再用可拆解的组合指标。相关性分析与短片用户研究是两类验证，不能混作长时证据。

### P069 · IJCV 2019 · [arXiv 1808.01244](https://arxiv.org/abs/1808.01244) · Experiments

**Before · 构造**　An extensive ablation confirms the benefits of corner pooling.

**After · 论文原句**

> To understand its contribution to performance, we train another network without corner pooling but with the same number of parameters.

出处　Experiments · 0001.tex L762–764 · P069-87

**点评**　明确删除的模块与保持不变的参数量，排除容量差异。

角点缺上下文引出池化，等参数量对照检验组件。替换真值热图测上限，定位仍未解决的角点检测瓶颈。

### P070 · IJCV 2022 · [arXiv 2102.00463](https://arxiv.org/abs/2102.00463) · Introduction

**Before · 构造**　Voxel-based approaches come with important drawbacks.

**After · 论文原句**

> But the voxelization operation inevitably brings quantization errors, thus degrading their localization accuracy.

出处　Introduction · 0001.tex L119 · P070-88

**点评**　用离散化误差衔接表征选择与定位精度。

用体素量化和逐点计算的取舍组织混合设计。速度和内存并列，提示消融只用训练帧子集。

### P071 · IJCV 2024 · [arXiv 2304.05684](https://arxiv.org/abs/2304.05684) · Limitation and Discussion

**Before · 构造**　Current temporal modeling capabilities could be improved.

**After · 论文原句**

> Our generated motion is also limited to a fixed largest length, which cannot support extremely long-sequence generation.

出处　Limitation and Discussion · 0005.tex L257 · P071-89

**点评**　说明最大长度约束直接排除了何种生成任务。

把两人相对关系保留在共同坐标系，再用互注意与空间损失建模。分别检查文本匹配与交互，穿透和长序列仍未解决。

### P072 · IJCV 2024 · [arXiv 2305.10431](https://arxiv.org/abs/2305.10431) · Discussion and Conclusion

**Before · 构造**　Our technique is particularly powerful for image personalization.

**After · 论文原句**

> We also propose a novel delayed subject conditioning technique to balance the identity preservation and the flexibility of image editability.

出处　Discussion and Conclusion · 0029.tex L5 · P072-90

**点评**　用身份保持和编辑灵活性这两个存在张力的目标解释延迟条件化。

把微调成本和多主体身份混合分开。用定位损失消融解释身份保持，人数长尾限定三人以上推广。

### P073 · CVPR 2020 · [arXiv 1911.05722](https://arxiv.org/abs/1911.05722) · Method

**Before · 构造**　The encoder clearly explains why this strategy fails.

**After · 论文原句**

> We hypothesize that such failure is caused by the rapidly changing encoder that reduces the key representations' consistency.

出处　Method · 0001.tex L222 · P073-91

**点评**　把机制解释标成假设，指出本可检验的中间量是键的一致性。

将对比学习拆成字典容量和一致性两个要求。分别改变队列和动量，零动量不收敛是机制证据；下游仍有落后任务。

### P074 · CVPR 2022 · [arXiv 2201.03545](https://arxiv.org/abs/2201.03545) · begin{abstract}

**Before · 构造**　We propose a powerful new architecture for modern vision.

**After · 论文原句**

> In this work, we reexamine the design spaces and test the limits of what a pure ConvNet can achieve.

出处　begin{abstract} · 0002.tex L96 · P074-92

**点评**　把研究问题限定为纯卷积设计空间的能力上限。

先统一训练配方，再逐步修改卷积骨干。将分类外的检测和分割作为迁移检查，避免把训练收益全归结构。

### P075 · CVPR 2020 · [arXiv 1911.09070](https://arxiv.org/abs/1911.09070) · Related Work

**Before · 构造**　Current scaling techniques remain insufficient.

**After · 论文原句**

> These scaling methods mostly focus on single or limited scaling dimensions.

出处　Related Work · 0001.tex L152 · P075-93

**点评**　按同时调整几个维度来概括前述路线，给复合缩放留出动机。

融合权重与整体缩放分别验证。用真实 GPU 速度对照相近精度的归一化方法，明确缩放系数是启发式选择。

### P076 · CVPR 2020 · [arXiv 1910.03151](https://arxiv.org/abs/1910.03151) · Proposed Method

**Before · 构造**　Fully connected layers capture rich channel interactions.

**After · 论文原句**

> For example, one single FC layer predicts weight of each channel using a linear combination of all channels.

出处　Proposed Method · 0002.tex L146 · P076-94

**点评**　把交互具体化为一个输出权重依赖哪些输入通道。

把降维损失与全连接代价拆开，用局部通道交互回应。不同骨干固定核最优点不同，解释为什么检查自适应核。

### P077 · CVPR 2021 · [arXiv 2103.02907](https://arxiv.org/abs/2103.02907) · Experiments

**Before · 构造**　We adopt a standard and fair training protocol.

**After · 论文原句**

> Without extra declaration, we take MobileNetV2 as our baseline and train all the models for 200 epochs.

出处　Experiments · 0001.tex L546 · P077-95

**点评**　同时列出缺省基线与训练轮数，避免逐表重复。

通道池化丢失位置，引出两个方向的聚合。定位可视化和密集任务分别检查位置是否保留以及是否有用。

### P078 · CVPR 2024 · [arXiv 2310.15008](https://arxiv.org/abs/2310.15008) · Conclusions and Future Works

**Before · 构造**　The model struggles with some challenging objects.

**After · 论文原句**

> This limited number of views makes it challenging for our method to accurately reconstruct objects with very thin structures and severe occlusions.

出处　Conclusions and Future Works · 0021.tex L8 · P078-96

**点评**　把视角数、薄结构与严重遮挡连起来，让失败边界可复现。

单图颜色存在几何歧义，联合生成多视图法线与颜色。分别考查几何与外观，有限视角难覆盖薄结构和重遮挡。

### P079 · CVPR 2023 · [arXiv 2208.12242](https://arxiv.org/abs/2208.12242) · Experiments

**Before · 构造**　Our method preserves the subject while allowing flexible edits.

**After · 论文原句**

> If the task is recontextualization, then the subject features are unmodified, but appearance (e.g., pose) may change.

出处　Experiments · 0005.tex L4 · P079-97

**点评**　区分主体特征与可改变的姿态，界定任务成功条件。

实例标识与类别先验分工。保先验改善多样性却可能牺牲主体保真度，用双指标而非单一成功叙述。

### P080 · CVPR 2024 · [arXiv 2312.14135](https://arxiv.org/abs/2312.14135) · Method

**Before · 构造**　The framework combines complementary modules for visual reasoning.

**After · 论文原句**

> It is comprised of a VQA LLM and a visual search model which collaborate and interact through the visual working memory (VWM).

出处　Method · 0007.tex L14 · P080-98

**点评**　说清合作双方和交换信息的介质；代词回指上一句框架。

低分辨率观察遗漏小目标，显式搜索把局部结果送进工作记忆。与无搜索版本及搜索长度对照，同时交代每目标时延。

### P081 · ICCV 2019 · [arXiv 1905.02244](https://arxiv.org/abs/1905.02244) · Network Search

**Before · 构造**　The existing optimization strategy needs improvement.

**After · 论文原句**

> However, we observe the original reward design is not optimized for small mobile models.

出处　Network Search · 0002.tex L160 · P081-99

**点评**　以小型移动模型为条件，指出偏差来自奖励设计。

硬件感知搜索之后还做算子修整。以指定设备的单线程延迟检验速度，不把乘加次数直接当作运行时间。

### P082 · ICCV 2021 · [arXiv 2104.14294](https://arxiv.org/abs/2104.14294) · Conclusion

**Before · 构造**　The learned representations are useful for many downstream tasks.

**After · 论文原句**

> The presence of information about the scene layout in the features can also benefit weakly supervised image segmentation.

出处　Conclusion · 0007.tex L192 · P082-100

**点评**　明确可迁移的信息是场景布局，并给出实际候选任务，保留可能性限定。

自蒸馏必须解释怎样防塌缩。教师更新方式的失败对照比单列最佳精度更有信息，减小图块另有吞吐代价。

### P083 · ICCV 2021 · [arXiv 2102.12122](https://arxiv.org/abs/2102.12122) · Application to Downstream Tasks

**Before · 构造**　We adapt the embedding to different downstream tasks.

**After · 论文原句**

> Therefore, we perform bilinear interpolation on the pre-trained position embeddings according to the input resolution.

出处　Application to Downstream Tasks · 0001.tex L570 · P083-101

**点评**　明确变化量是输入分辨率，操作对象是预训练位置嵌入。

金字塔与压缩键值序列回应密集预测代价。提高输入分辨率后重新对比耗时，避免把局部效率优势写成普遍规律。

### P084 · ICCV 2019 · [arXiv 1904.01355](https://arxiv.org/abs/1904.01355) · begin{abstract}

**Before · 构造**　Our detector substantially simplifies the detection pipeline.

**After · 论文原句**

> In contrast, our proposed detector FCOS is anchor box free, as well as proposal free.

出处　begin{abstract} · 0002.tex L170 · P084-102

**点评**　列明移除锚框和候选区域两项设计依赖。

移除锚框后用分层机制处理归属歧义。先看候选覆盖和歧义样本，再看 AP；后处理依然存在。

### P085 · ICCV 2019 · [arXiv 1812.03982](https://arxiv.org/abs/1812.03982) · Experiments: Action Classification

**Before · 构造**　We adopt a competitive baseline for fair evaluation.

**After · 论文原句**

> For fair comparison, our baseline is the Slow-only counterpart that has 39.0 mAP.

出处　Experiments: Action Classification · 0002.tex L552 · P085-103

**点评**　列出只保留慢分支的对照与实际 mAP，给后文增量定基准。

空间语义与动作变化速度不同，给快慢支路分配不同帧率和通道。弱快支路单独表现与组合增益对照，说明互补而非普遍提升。

### P086 · ICCV 2023 · [arXiv 2308.02097](https://arxiv.org/abs/2308.02097) · begin{abstract}

**Before · 构造**　We develop a powerful framework that combines two tasks.

**After · 论文原句**

> The SegMiF is of a cascade structure, containing a fusion sub-network and a commonly used segmentation sub-network.

出处　begin{abstract} · 0002.tex L95 · P086-104

**点评**　点明两个子网及级联关系，便于读者追踪信息流。

把视觉质量与分割效果分开，跨模态和语义交互连接两者。消融交互部件，并注明评测域是注册图像数据。

### P087 · ICCV 2023 · [arXiv 2303.16196](https://arxiv.org/abs/2303.16196) · begin{abstract}

**Before · 构造**　Novel view synthesis can be challenging under limited data.

**After · 论文原句**

> Neural Radiance Field (NeRF) significantly degrades when only a limited number of views are available.

出处　begin{abstract} · 0001.tex L68 · P087-105

**点评**　把模糊的数据匮乏还原为可改变的视角数量。

粗深度尺度不准，改用局部排序和连续性。区分 DTU 的像素指标与感知指标，未见遮挡区域仍是边界。

### P088 · ICCV 2023 · [arXiv 2304.08465](https://arxiv.org/abs/2304.08465) · Limitations and Discussion

**Before · 构造**　The generated results still contain some undesirable artifacts.

**After · 论文原句**

> MasaCtrl can generate an image consistent with the source image but suffer from the artifact~(the palm marked by the red circle).

出处　Limitations and Discussion · 0002.tex L378 · P088-106

**点评**　把整体一致与局部手掌伪影并列，给出可在图中核查的标记。

身份和姿态编辑存在张力，控制去噪时段与网络层位。过早控制会复制源图，源图里没有的手掌则无从查询。

### P089 · ECCV 2020 · [arXiv 2003.13042](https://arxiv.org/abs/2003.13042) · begin{abstract}

**Before · 构造**　We introduce a powerful new approach to video understanding.

**After · 论文原句**

> We introduce OmniSource, a novel framework for leveraging web data to train video recognition models.

出处　begin{abstract} · 0001.tex L3 · P089-107

**点评**　用名称、训练数据来源与任务在一句内定位工作。

把网页来源差异拆为伪标签过滤与格式转换。先看不过滤的负作用，再看多来源收益；混合增强在微调时证据较弱。

### P090 · ECCV 2020 · [arXiv 2007.07524](https://arxiv.org/abs/2007.07524) · Introduction

**Before · 构造**　Existing approaches are not sufficiently practical.

**After · 论文原句**

> Although they offer a good compromise in terms of PSNR and speed/memory, specially-designed or recursive architectures may be difficult to implement on hardware devices.

出处　Introduction · 0002.tex L103 · P090-108

**点评**　先承认已有权衡，再提出另一种代价，即硬件实现难度。

训练教师可见高分辨率，测试学生不增加输入。并排比较质量和计算代价，保留某些倍率与骨干无增益的例外。

### P091 · ECCV 2020 · [arXiv 2007.09314](https://arxiv.org/abs/2007.09314) · begin{abstract}

**Before · 构造**　Current representations do not perform well under challenging conditions.

**After · 论文原句**

> Existing VI-ReID methods instead tend to learn global representations, which have limited discriminability and weak robustness to noisy images.

出处　begin{abstract} · 0001.tex L80 · P091-109

**点评**　把特征尺度、区分能力和噪声鲁棒性放在同一条因果线上。

把局部噪声和跨模态差异对应到部件注意与图关系。检验部件数或头数过多时的回落。

### P092 · ECCV 2020 · [arXiv 2007.09316](https://arxiv.org/abs/2007.09316) · Introduction

**Before · 构造**　A significant domain gap frequently arises in practice.

**After · 论文原句**

> However, in many real-world scenarios, the training and test samples are often acquired under different criteria.

出处　Introduction · 0004.tex L9 · P092-110

**点评**　把差异追溯到训练与测试样本的采集标准。

跨图关系与单图结构约束解决不同缺口。分别启用和联合启用后再变负样本规模，检验互补性和容量条件。

### P093 · ECCV 2020 · [arXiv 2007.11782](https://arxiv.org/abs/2007.11782) · begin{abstract}

**Before · 构造**　Depth dependency can make a model impractical.

**After · 论文原句**

> The reliance on depth inputs during testing also limits the practical applications of current RGB-D models.

出处　begin{abstract} · 0001.tex L72 · P093-111

**点评**　将约束放到测试阶段，留下训练时使用深度的设计空间。

选择低层边缘和高层深度协作有层级依据。低层同时做显著性反而变差，支持分工；测试时仅需 RGB。

### P094 · ECCV 2024 · [arXiv 2311.16474](https://arxiv.org/abs/2311.16474) · Related Work

**Before · 构造**　Pseudo-labeling approaches may not always be robust.

**After · 论文原句**

> However, most of these methods rely heavily on the predicted pseudo-labels and are vulnerable to incorrect predictions.

出处　Related Work · 0002.tex L187 · P094-112

**点评**　明确依赖预测标签的路线及错误如何传导。

将域差分解为逐步更新的中间分布。直接组合与加入渐进过程的差别检验机制，更新周期体现额外代价。

### P095 · ECCV 2024 · [arXiv 2401.00912](https://arxiv.org/abs/2401.00912) · Limitations

**Before · 构造**　Real-world adoption requires further engineering.

**After · 论文原句**

> ScatterFormer relies on our customized operators, which have not yet been implemented as plugins in TensorRT.

出处　Limitations · 0002.tex L511 · P095-113

**点评**　指出缺的是哪类运行时插件，避免把工程缺口泛化成算法缺陷。

窗口点数不均造成排序与填充，线性注意和分块内核针对这一代价。报告部件消融，区分消费级 GPU 与车载运行时。

### P096 · ECCV 2024 · [arXiv 2407.08256](https://arxiv.org/abs/2407.08256) · Method

**Before · 构造**　The sampler efficiently avoids redundant measurements.

**After · 论文原句**

> Because a consistent posterior sampler is used, the variance along previously selected sensing matrix is necessarily zero.

出处　Method · 0004.tex L355 · P096-114

**点评**　写出一致性条件及其方差推论；应用前需保留采样假设。

用条件协方差选择测量方向，并说明受可行矩阵约束时如何近似。与贪心参考仍有差距，限于线性测量和采样器质量。

### P097 · NeurIPS 2021 · [arXiv 2105.15203](https://arxiv.org/abs/2105.15203) · Experiments

**Before · 构造**　We assess the model under a variety of challenging conditions.

**After · 论文原句**

> In this experiment, we evaluate the robustness of SegFormer to common corruptions and perturbations.

出处　Experiments · 0006.tex L114 · P097-115

**点评**　先声明测试对象、希望测量的性质及扰动类别。

分辨率变化暴露固定位置编码的负担。用不同测试分辨率对比 Mix-FFN 与显式位置编码，再交叉更换编码器；边缘硬件仍需验证。

### P098 · NeurIPS 2022 · [arXiv 2204.14198](https://arxiv.org/abs/2204.14198) · Discussion

**Before · 构造**　Our model can occasionally produce unreliable responses.

**After · 论文原句**

> For example, LM priors are generally helpful, but may play a role in occasional hallucinations and ungrounded guesses.

出处　Discussion · 0009.tex L419 · P098-116

**点评**　先承认语言先验的正面作用，再以弱因果表述标出风险。

冻结两端后以固定数量视觉标记和门控跨注意连接。改变门控、解冻和交错数据分别诊断。附录给重采样器和训练细节，幻觉留正文。

### P099 · NeurIPS 2020 · [arXiv 2006.09882](https://arxiv.org/abs/2006.09882) · Introduction

**Before · 构造**　Our efficient training strategy offers excellent scalability.

**After · 论文原句**

> The features and the codes are learned online, allowing our method to scale to potentially unlimited amounts of data.

出处　Introduction · 0005.tex L21 · P099-117

**点评**　把可扩展性关联到特征与编码在线学习，保留潜在性限定。

以跨视图交换预测代替成对比较，约束分配防塌缩。把多裁剪也施加到对照方法，再看批量变化，附录补实现与迁移设置。

### P100 · NeurIPS 2021 · [arXiv 2107.07651](https://arxiv.org/abs/2107.07651) · ALBEF Pre-training

**Before · 构造**　Our approach identifies challenging image-text negatives.

**After · 论文原句**

> A negative image-text pair is hard if they share similar semantics but differ in fine-grained details.

出处　ALBEF Pre-training · 0009.tex L82 · P100-118

**点评**　用高层相似和细节差异共同定义何为困难样本。

先对齐再融合，动量软目标另对付噪声。分阶段加入损失，区分扩大数据与改目标；附录补训练设置，网页数据风险留正文。

### P101 · NeurIPS 2022 · [arXiv 2203.12602](https://arxiv.org/abs/2203.12602) · Experiments

**Before · 构造**　This benchmark is different from other action datasets.

**After · 论文原句**

> In contrast to Kinetics-400, this dataset contains 174 motion-centric action classes.

出处　Experiments · 0001.tex L260 · P101-119

**点评**　对照有姓名、有类别数，运动中心性给后续差异解释提供依据。

时间冗余会给重建留下捷径。让空间掩码跨帧一致，改变比例和形状分别诊断，再区分预训练规模与域差。实现细节指向附录。

### P102 · NeurIPS 2023 · [arXiv 2305.14720](https://arxiv.org/abs/2305.14720) · Limitations and Failure Cases

**Before · 构造**　The model still has limitations in difficult generation scenarios.

**After · 论文原句**

> In addition, it inherits some weakness of the underlying diffusion model, which may fail to understand text prompts and fine-grained composition relations.

出处　Limitations and Failure Cases · 0005.tex L132 · P102-120

**点评**　明确继承的上游弱点，并标出文本与细粒度组合两种失效。

把主体与背景分离落实为查询及随机背景配对。分别去预训练、文本条件与主体丢弃，区分零样本和微调。附录给过滤条件和指标。

### P103 · NeurIPS 2023 · [arXiv 2302.00111](https://arxiv.org/abs/2302.00111) · Conclusion

**Before · 构造**　Future research should address harder environments.

**After · 论文原句**

> Second, the environments considered in this work are generally fully observed.

出处　Conclusion · 0019.tex L5 · P103-121

**点评**　交代观测条件，为推广到部分可观测环境划界。

把图像作为跨环境接口，先生成视频再逆动力学求动作。消融帧条件与层次结构；说明开放环路、部分观测与时延边界。附录补环境细节。

### P104 · NeurIPS 2025 · [arXiv 2504.08837](https://arxiv.org/abs/2504.08837) · Experiments

**Before · 构造**　The proposed training data are essential for strong results.

**After · 论文原句**

> As we further remove queries from the broader scientific domains, we observe a more pronounced drop in performance.

出处　Experiments · 0005.tex L44 · P104-122

**点评**　写清进一步去掉的数据与下降趋势，读者能定位消融步骤。

组内奖励相同使优势消失。重放非零优势样本与训练反思分别消融，再用仅测试时触发作对照；附录给触发词和数据准备。

### P105 · ICML 2021 · [arXiv 2102.05918](https://arxiv.org/abs/2102.05918) · begin{abstract}

**Before · 构造**　Our approach learns highly transferable features.

**After · 论文原句**

> Our visual representation achieves strong performance when transferred to classification tasks such as ImageNet and VTAB.

出处　begin{abstract} · 0002.tex L98 · P105-123

**点评**　列出迁移任务和两个可追查的评价集，性能形容词仍需结果表。

用噪声图文对规模能否抵消清洗成本设问。先等规模比较，再扩量观察交叉。附录定位近重复处理，单列数据偏差。

### P106 · ICML 2021 · [arXiv 2102.05095](https://arxiv.org/abs/2102.05095) · The TimeSformer Model

**Before · 构造**　The attention scheme greatly improves efficiency.

**After · 论文原句**

> Note that when attention is computed over one dimension only (e.g., spatial-only or temporal-only), the computation is significantly reduced.

出处　The TimeSformer Model · 0001.tex L357 · P106-124

**点评**　把降本结论挂在只沿单维计算这一前提下，列举两种实例。

把时间和空间注意拆开。在两类动作数据上比较空间单独与分解设计，另报联合注意显存失败；正文保留帧数上限。

### P107 · ICML 2022 · [arXiv 2202.03555](https://arxiv.org/abs/2202.03555) · Discussion

**Before · 构造**　Our framework is broadly applicable to many modalities.

**After · 论文原句**

> Despite the unified learning regime, we still use modality-specific feature extractors and masking strategies.

出处　Discussion · 0002.tex L499 · P107-125

**点评**　明确统一了学习方式，保留提取器和掩码的差异。

教师看完整上下文，学生看掩码输入。比较末层和多层平均目标，再改变教师上下文。统一目标不等于统一前端。

### P108 · ICML 2020 · [arXiv 2003.06957](https://arxiv.org/abs/2003.06957) · begin{abstract}

**Before · 构造**　Existing evaluations may not be reliable.

**After · 论文原句**

> However, the high variance in the few samples often leads to the unreliability of existing benchmarks.

出处　begin{abstract} · 0005.tex L129 · P108-126

**点评**　从少样本高方差解释测评不稳定，保留发生频度限定。

共享特征能否转移由冻结骨干、只调预测头检验。重复抽样暴露低样本方差；正文留混淆和漏检，附录列完整阈值结果。

### P109 · ICML 2021 · [arXiv 2012.12877](https://arxiv.org/abs/2012.12877) · Distillation through attention

**Before · 构造**　Adding new tokens can improve distillation performance.

**After · 论文原句**

> This additional class token does not bring anything to the classification performance.

出处　Distillation through attention · 0006.tex L62 · P109-127

**点评**　用无收益的类别标记对照区分增加容量与引入监督。

从数据效率问题引出蒸馏标记和教师监督。普通附加标记、软硬标签与教师类型分开测试。此处靠正文消融交代差异，不强行要求附录。

### P110 · ICML 2023 · [arXiv 2301.12597](https://arxiv.org/abs/2301.12597) · Limitation

**Before · 构造**　In-context learning exhibits certain limitations.

**After · 论文原句**

> However, our experiments with BLIP-2 do not observe an improved VQA performance when providing the LLM with in-context VQA examples.

出处　Limitation · 0006.tex L6–7 · P110-128

**点评**　准确说明增加何种输入、考察什么任务、没有观察到什么收益。

冻结两端后以查询瓶颈对齐。移除表征学习阶段检查问答退化，区分上下文示例无收益与对齐阶段有效；超参另见附录。

### P111 · ICML 2025 · [arXiv 2502.09560](https://arxiv.org/abs/2502.09560) · Limitations

**Before · 构造**　It would be useful to conduct additional evaluations in the future.

**After · 论文原句**

> A key limitation of this work is that our evaluation is conducted solely in simulated environments, without real-world experiments.

出处　Limitations · 0004.tex L197 · P111-129

**点评**　用仿真与实机分界限制评测结论的外推。

把带语言目标的决策形式化为部分可观测过程。分别移去视觉与检测框，比较导航和操作依赖。任务细节与错误定义另列，证据限仿真。

### P112 · ICML 2024 · [arXiv 2402.07872](https://arxiv.org/abs/2402.07872) · Experiments

**Before · 构造**　Additional iterations help the system perform better.

**After · 论文原句**

> We find strong performance even in the first iteration with modest improvement over further iterations.

出处　Experiments · 0002.tex L373 · P112-130

**点评**　区分首轮水平与后续边际增益，避免读者误读为持续大幅增长。

把连续控制转换为候选标注选择，再拟合动作分布。迭代与并行调用分开比较，伸手和抓取分开计分。设备与提示词交给附录。

### P113 · ICLR 2022 · [arXiv 2106.08254](https://arxiv.org/abs/2106.08254) · begin{abstract}

**Before · 构造**　We use a highly effective masked modeling objective.

**After · 论文原句**

> The pre-training objective is to recover the original visual tokens based on the corrupted image patches.

出处　begin{abstract} · 0002.tex L55 · P113-131

**点评**　把受损输入和恢复目标放在同一句，消除预测像素或符号的歧义。

从像素恢复可能偏向局部细节引出离散符号目标。交叉检查像素目标与块掩码，在分类和分割读出收益；附录另给分词器和线性探针。

### P114 · ICLR 2022 · [arXiv 2201.03546](https://arxiv.org/abs/2201.03546) · Introduction

**Before · 构造**　Previous methods still depend on extensive supervision.

**After · 论文原句**

> However, these approaches still require labeled data that includes the novel classes in order to facilitate transfer.

出处　Introduction · 0012.tex L10 · P114-132

**点评**　把标注依赖限定到新类别是否进入训练数据，指出迁移条件。

文本标签嵌入使输出集合可变。分别测试新类别与固定标签，缺真类时只能近邻选择。核心失效解释在正文。

### P115 · ICLR 2022 · [arXiv 2108.10904](https://arxiv.org/abs/2108.10904) · Related Work

**Before · 构造**　Using multiple objectives makes learning more challenging.

**After · 论文原句**

> This creates the challenge of balancing among different losses and datasets, and thus complicates the optimization procedure.

出处　Related Work · 0002.tex L181–182 · P115-133

**点评**　明确多种损失和数据源为何引出权衡问题。

多重损失难平衡，统一为图像前缀下的文本生成。删图文数据检查学习来源；附录分开放设置、样例与勘误，保留弱文本噪声的限制。

### P116 · ICLR 2022 · [arXiv 2112.03126](https://arxiv.org/abs/2112.03126) · Representations from diffusion models

**Before · 构造**　Decoder features are used to improve the representation.

**After · 论文原句**

> Note that we consider only the decoder activations because they also aggregate the encoder activations through the skip connections.

出处　Representations from diffusion models · 0007.tex L86 · P116-134

**点评**　先指出只取解码器，再用跳连说明编码器信息仍在。

把去噪网络是否编码语义化成层与时间步的特征探针。固定噪声再变读出位置，按类结果和提取设置另查附录，推广需要域内生成模型。

### P117 · ICLR 2020 · [arXiv 1910.01442](https://arxiv.org/abs/1910.01442) · Baseline Evaluation

**Before · 构造**　The questions require sophisticated multimodal capabilities.

**After · 论文原句**

> In other words, descriptive questions require strong perception and logic operations on both visual and language signals.

出处　Baseline Evaluation · 0044.tex L85 · P117-135

**点评**　分清描述性问题所需的感知、逻辑操作和两种输入。

按描述、解释、预测与反事实拆题。因果图定义事件依赖，题型差异定位动态推理缺口。补充材料放程序细节；额外监督不可忽略。

### P118 · ICLR 2024 · [arXiv 2307.02485](https://arxiv.org/abs/2307.02485) · Experiments

**Before · 构造**　We conduct a comprehensive module-level ablation.

**After · 论文原句**

> We also tried to remove the Execution Module and let the Planning Module make low-level control directly at every step.

出处　Experiments · 0008.tex L114 · P118-136

**点评**　同时说明移除了什么与由谁接管原职责，实验才可解释。

把部分观测、通信代价与多目标放进分散决策。去执行模块让规划器直接控制，比较时延和任务完成。通信模板另列附录，避免混淆相对改善基准。

### P119 · ICLR 2024 · [arXiv 2309.16588](https://arxiv.org/abs/2309.16588) · Problem Formulation

**Before · 构造**　We select representative tokens for further analysis.

**After · 论文原句**

> From those, we choose a single token at random, either high-norm or normal.

出处　Problem Formulation · 0006.tex L119 · P119-137

**点评**　给出抽样单位、随机化方式和两个比较组。

高范数令牌究竟存什么？位置、重建与分类探针区分局部和全局。插入寄存器后看异常分布及下游表现，OpenCLIP 的例外留正文、分析指向附录。

### P120 · ICLR 2024 · [arXiv 2310.10642](https://arxiv.org/abs/2310.10642) · Experiments

**Before · 构造**　The setting features limited visual supervision.

**After · 论文原句**

> Notably, during each time step, only a single training image from a specific viewpoint is accessible.

出处　Experiments · 0017.tex L17 · P120-138

**点评**　明确每个时刻可见图像的数量和视点，限定比较协议。

用时间边缘分布和条件投影组织动态场景公式。分别关闭四维旋转、时变外观和时间分裂；证明放附录，视频只补动态观感。
