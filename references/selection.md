# 旧版逻辑示例与兼容接口

以下为 v4.2 的 --logic 兼容说明。新正文按 [自由构图](art-direction.md) 和 [图层接口](canvas.md) 设计。这些示例仅用来启发思考，关系名称、数量范围和版式编号对新流程均没有约束。

## 第一遍只看内容

先用一句话写受众要做的决定。按用户材料拆出每页要回答的问题、可验证的主张，以及支撑主张的原子信息。观点稿保留来源、约束、文字和图片，暂时不选图形。连读每页主张，检查是否回答了需求、有没有重复、有没有跳步。一页只有一个判断时保留单张证据，无需再补两点。用户只要一页时在这一页内组织层次。

## 第二遍判断关系

用完整的句子解释各项为什么应当放在一起。先区分要点、证据、例子和结果，再统计各层数量。试着互换其中两项。若会改变交付顺序，检查流程；若会打断解释，检查机制；若两项可以交换，检查并列、总分或共同影响。时间先后、相伴出现和因果要严格区分。箭头必须能读出“先后”“交付”或“导致”中的具体一种。

| 读者的问题 | 关系字段 | 选版和条件 |
|---|---|---|
| 为什么会这样？ | drivers | 2–4 个独立因素指向同一个结果，用汇聚图。结果已在原要点中时用 result 指向该项，不再多算一次。否则在观点稿写 focus 和可选 detail。 |
| 一个变化如何引起另一个变化？ | cause | 起因、机制、结果有证据才画因果链。长解释纵向串联。 |
| 谁先做什么，交给谁？ | process | 2–5 步。短动作横向流程，长说明改纵向。若要表达时长、并行或重叠，转 timeline。 |
| 每往上一级多了什么？ | progression | 有累积条件或能力范围时用阶梯，文字多时纵向标层级。高度不代表数值。 |
| 一个整体由什么组成？ | overview | 共同主体明确时用中心全景，有实物可给 image。主体短且分支少可用中心词，解释复杂用总分树，写 focus。 |
| 要点是否地位相同？ | parallel | 两项左右对照，三项给共同主题 focus 用中心全景或总分树，四项独立用四区并列。没有坐标轴就不画高低象限。 |
| 两个方案有什么差别？ | compare | 两个方案直接左右排。四项组成两组时明确 groups。方案配图要两边齐全。 |
| 这四点属于哪两组？ | groups | 2+2。逐组讲时左右分组；逐维度对读时 read_by 取 dimension，上下分组，保持对应项在同一列。解释较长时优先留出正文宽度。 |
| 两个条件交叉，动作如何变化？ | matrix | 两条独立维度、四个有依据的交叉位置才用双轴四象限，按坐标填写 cells。 |
| 哪一项是主张，哪些是支持？ | emphasis | 1+2 或 1+3。primary 指向主项，其余为解释、案例或论据，突出主次。 |
| 一张图或数据就能说明吗？ | exhibit | 用图表、产品图、实拍、原稿版式等现成证据。分析仍要写明它如何支撑判断。 |

## 同样四点的不同判断

工程、运营各有两项任务，按团队介绍时让两个团队左右分区。要跟踪交接时，若两个团队各有准备和交付阶段，团队上下排，准备与交付各占同一列。若四项是依次执行的四步，应当按流程。若是两个条件各有两档，才画双轴。若一项结论由三条材料支撑，应当把结论单独放大。

## 制稿接口

使用 [outline.json](outline.json) 和 [relations.json](relations.json) 对照。它们是独立示范页集合，不是客户业务数据。不要直接照搬示例的主张、顺序或关系。第一份的 brief 写 audience 和 goal，pages 中每页需有唯一 id。正文给 question、claim、points，每项有 title、body。可选 title（短标题）、subtitle、note（公开来源）、notes（演讲备注）、image、focus、detail。结构页使用 id 与 standard 以及必要的覆盖字段。图片相对观点稿所在目录。

第二份按正文 id 索引，每个对象只写 relation、reason 和关系所需的参数。例子如下：

- 多因一果：{"relation":"drivers","result":3,"reason":"前两项是两个独立约束，第三项是共同后果。"}
- 两组并列：{"relation":"groups","reason":"每一组都区分准备与验收。","groups":[{"label":"运营","indices":[1,3]},{"label":"工程","indices":[2,4]}],"read_by":"dimension"}
- 双轴：{"relation":"matrix","reason":"工位和接口是否变化决定复测动作。","axes":{"columns":["接口不变","接口变化"],"rows":["工位不变","工位变化"]},"cells":[1,2,3,4],"highlight":4}
- 专用证据：{"relation":"exhibit","reason":"同一批对象逐环节减少，适合漏斗。","exhibit":{"type":"funnel","categories":["接洽","试用","成交"],"values":[80,20,6],"unit":"家","note":"模拟数据"}}

编号从 1 开始。cells 按左上、右上、左下、右下排列，highlight 引用原要点号。exhibit 中实际给出绘制所需字段，参见 [专用版式](slide-plan.md)。原稿 native 需逐项替换文字和图片，再对照 [原稿构图说明](native-layouts.md) 核查保留对象。

优先自动选版。有明确要求才指定 prefer，可选 converge、chain、horizontal、vertical、rise、hub、branch、sides、bands、matrix、atlas、spotlight 中与关系相容的选项。需同构对读时设 consistent 为 true。信息过长先改写、换方向或按范围拆页，不能删证据凑字数。关系不明时保留原意，按已知主题做总分或并列，不臆造因果。

## 交付前

检查选版说明中的问题、观点和原始要点能否一一对应。只看渲染图能否辨认主次、流程方向和分组？连续同构页若无对读理由，重查前两步。不得为了变化硬改逻辑。脚本和模型各有分工，模型负责理解需求、提炼观点和判断关系，脚本负责核对结构、候选版式与绘制。缺少脚本环境时仍按这两份稿的内容完成分析，使用平台可用的编辑工具。

## 设计方法参考

以下为社区项目，提供方法参考。借鉴选版思路和容量约束，版式代码与黑底视觉单独实现，不依赖外部项目或联网运行。

- [MBB PPT Generator 版式目录](https://github.com/albertojb/mbb-ppt-generator/blob/main/plugins/mbb-ppt-generator/skills/mbb-ppt-generator/references/api-cheatsheet.md) 中的流程、树、阶梯与矩阵。
- [Mck PPT Design Skill 容量表](https://github.com/likaku/Mck-ppt-design-skill/blob/main/references/layout-matrix.yaml) 中按项目数量和文本容量检查版式的思路。
- [MBB Page Maker 的咨询叙事方法](https://github.com/NomiciAI/mbb-page-maker/blob/main/references/consulting-thinking.md) 和 [构图说明](https://github.com/NomiciAI/mbb-page-maker/blob/main/references/layouts.md) 中从决策问题出发、把页面组织与视觉主题分开的方法。
