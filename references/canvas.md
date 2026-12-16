# 逐页自由绘制

模型根据本次材料设计画面，脚本只落实对象坐标和检查可验证的条件。画布不要求页型名、固定逻辑名、固定组数或固定要点数。可在平台自带的设计工具完成同样步骤。下例只示范图层语法。

## 工作文件

outline.json 先写完整的 brief，含 audience 与 goal。pages 按故事顺序排列。每页写唯一字符串 id、question、claim 和 points，后者每项写 title、body。要点可以是一项观察、证据、结论或必要限定。可给 title 指定更短的显示标题，另有 subtitle、note（页脚）和 notes（演讲备注与来源）。结构页用 id 与 standard，见 [原稿说明](page-map.md)。先连读全稿判断，避免把同一段素材拆成毫无关联的小标题。

design.json 是按正文 id 索引的对象。每页用自然语言写 logic（材料的逻辑关系）、concept（画面为什么能解释观点）、reading（具体阅读顺序）。可增写 reference、alternative、check，分别记录借鉴手法、不同画面的取舍和复核重点。这些字段只进工作记录。layers 是从底到顶的绘制指令。引用不同资料可以在同一页面重排、叠加放大、改为不对称或共享背景。

每个图层用 box 表示左、上、宽、高，单位 pt。画面 960 × 540。保留右上标志安全区，凡 y < 84 的对象右边界不超过 820。标题默认为原稿左边距 47.5 和 30 pt。直接用 claim 或指定 title。普通正文从 y 约 100 开始，带副标题时再向下。若自定标题，写 header 为 false，并在图层中加入 name 为 Title 的可编辑文字，另行排好副标题和必要来源。

- text 直接填文案，或用 {{claim}}、{{title}}、{{1.title}}、{{1.body}} 等按序号引用原文，可在字符串内组合。size、color、bold、align（left/center/right）、wrap 可调。用显式换行控制中文语义。每个要点至少被引用一次，重写后的短句、实拍或图形证据用 uses 数组注明对应的原始要点号。如 [1,3]。检查会提示遗漏，仍需人工确认语义和限定完整。
- image 配 source，填写能追溯的素材来源。默认 contain 保留完整比例，cover 等比填满，alignImage 设水平和垂直对齐分数。crop 为原图里的 [左,上,右,下] 比例坐标，如 [0.4,0.3,0.65,0.6]。局部放大只改变 PowerPoint 的可编辑裁切框。原图路径相对 outline.json。PNG 透明背景可直接叠在其他图层上。
- icon 用 inventory.py 列出的名称，box 为正方形，stroke 和 weight 改颜色和线宽。shape 填标准 Office 形状名，例如 rect、ellipse。line 用页面绝对坐标点数组代替 box，允许折线。dash 和 arrow 指定虚线和箭头。箭头需有方向依据。
- path 用自定义节点，view 默认 [1000,1000]，相对于 box 存放 M、L、Q、C、Z 命令。值为命令和若干点坐标组成的数组。可以表达曲线、不同宽度的带状区、独立图标等。路径节点须落在设计范围，避免跨越标志。
- fill 与 stroke 都可为六位 RGB、[颜色,不透明度] 或渐变对象。渐变 stops 中每项为 [位置,颜色,不透明度]，位置和不透明度取 0–1。angle 顺时针，0 为从左到右，90 为从上到下。可选 radial 与 center。文字的 paint 可用同样格式。优先把渐变留给底图、图形与少量强调。
- 整页已有合适的专用图表时可用 exhibit 代替 layers，保留 logic、concept 和 reading。参照 [专用接口](slide-plan.md)，原始数据直接放入 exhibit。原生图表或复杂媒体与自由图层混排时，可使用平台工具补充。旧的 --logic 单独兼容已有输入。

例子中的 line 直接使用页面坐标。下面这条曲线使用图层自己的 view，横向 600 对应页面上的 300 pt，纵向 200 对应 100 pt。首尾和控制点均在局部范围内。

    {"line":[[100,220],[160,220],[180,200]],"stroke":"94BAFF"}
    {"box":[180,150,300,100],"view":[600,200],"path":[["M",0,100],["C",150,0,450,200,600,80]],"stroke":"94BAFF","weight":1.5}

## 最小可运行片段

示例取一个真实产品的两种视角，演示可编辑文字和图片的绑定。不要将这些尺寸或排法作为新正文的起点。

outline.json

```json
{"brief":{"audience":"产品讲解员","goal":"辨认手背和掌面"},"pages":[{"id":"hand","question":"如何分辨两个视角？","claim":"同一只灵巧手的两个视角","points":[{"title":"手背","body":"观察指节外形"},{"title":"掌面","body":"观察指腹和掌心"}]}]}
```

design.json

```json
{"hand":{"logic":"同一主体的两个观察方向","concept":"两张产品图共用基线，让指腹差异直接可见","reading":"沿手指看向掌心，再回看手背","layers":[
{"shape":"rect","box":[60,410,840,66],"fill":{"angle":0,"stops":[[0,"224DD4",0],[0.5,"2453E4",0.45],[1,"193DC0",0]]}},
{"image":"@hand-back.png","source":"物流 P12 手背原图","box":[95,96,360,310]},
{"image":"@hand-palm.png","source":"物流 P12 掌面原图","box":[508,96,360,310]},
{"text":"{{1.title}}　{{1.body}}","box":[100,428,350,36],"align":"center","size":17},
{"text":"{{2.title}}　{{2.body}}","box":[510,428,350,36],"align":"center","size":17}
]}}
```

## 逐页试画与合稿

在技能目录安装 scripts/requirements.txt。Windows PowerShell 如显示中文乱码，先运行 $env:PYTHONIOENCODING='utf-8'。把下列相对路径换成项目目录的实际路径。--proofs 使用本次专用目录。用户只要一页时仍可用 --proofs 逐页检查，直接输出相应单页即可。

```sh
python -B scripts/story.py outline.json
python -B scripts/inventory.py
python -B scripts/render.py outline.json result.pptx --design design.json --plan-only
python -B scripts/render.py outline.json result.pptx --design design.json --proofs proofs
```

先看 result.plan.md 的构思与交叠提醒，打开 proofs 里的每页样张。Windows 有 PowerPoint 可执行 ./scripts/review.ps1 proofs/001.pptx 或 ./scripts/review.ps1 proofs 生成 PNG。无 PowerPoint 时选可用的渲染器。逐页看图，记录问题，修改源稿。下例只重绘 id 为 hand 的页面，随后合稿。

```sh
python -B scripts/render.py outline.json result.pptx --design design.json --proofs proofs --page hand
python -B scripts/render.py outline.json result.pptx --design design.json --assemble proofs
```

合稿用经检查的图层重新构建，保留母版和可编辑对象。它会比对试样、观点、构图和自由图层引用的图片，发现过期版本就要求重画。不要在中间 PPTX 上做希望保留的手改。若直接编辑成品，用平台的原生合并功能保留手改。脚本只校验版本一致性，无法替代人眼。最终整稿需再次导出复核。如需快速草图可省略 --proofs 和 --assemble 一次渲染。
