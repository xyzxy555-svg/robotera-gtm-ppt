# 专用证据页与旧版输入

新主题先按 [选版指南](selection.md) 完成观点和关系分析。专用证据页在关系稿中使用 relation=exhibit，将下表中的单页配置放入 exhibit。已有 JSON 可使用以下旧版接口。

顶层为 {"slides":[...]}。JSON 使用 UTF-8；每张有 type，可用 notes 写演讲备注或证据来源。示例见 example.json。外部图片路径相对于 JSON 文件。支持 PNG、JPEG，优先横图。使用可运行 Python 环境从技能目录调用：

    python scripts/render.py references/example.json result.pptx

| type | 输入字段 |
|---|---|
| cover | title，可用换行拆成两行；date 可省 |
| agenda | items 2–4 项，每项 title、可选 points（0–2 个短语）。编号自动生成 |
| chapter | number（1–99），variant 取 company、insight、solution、case；title |
| content | layout 固定为 list，title、可选 subtitle；items 1–5 项，每项 title、body；可选 note |
| figure | title、可选 subtitle；image（照片路径）、可选 caption；items 1–3 项，每项 title、body |
| case | title、可选 subtitle；items 2–4 项，每项 title、body、必填 image；可选 note 记录条件。比较两至四组方案也可用这个版式 |
| timeline | title、可选 subtitle；stages 2–5 个短名称；tasks 1–5 个对象，含 title、start、end，序号从 1 开始并包含首尾；可选 note |
| chart | title、可选 subtitle；categories 2–8 项，values 等长数值数组，series 为指标名，unit 为单位，note 可记期间和来源。生成可右键编辑数据的 PowerPoint 柱状图 |
| closing | 可选 title（默认 THANKS）、contact 和 qr，默认带原稿联系方式和二维码 |

可编辑图表示例，仅演示语法，数值应由本次材料提供：

    {"slides":[{"type":"chart","title":"两班次有效供包量","categories":["早班","晚班"],"values":[780,820],"series":"有效供包量","unit":"件 / 小时","note":"填版示例数据"}]}

标题使用短主谓句；目录标题优先四到六个汉字；单条说明优先一句，不超过两三行。章节标题较长时提取短章名，把范围或限定条件写进首张正文。若用户指定文字不可改，保留原文并另行调整文本框。case 每项都要有对应图片，无图请改走观点稿与关系稿；figure 必须使用真实图片。只有用户明确要求逐行清单才用 content，须附上 "layout":"list"。

## 直接套用标准页

按 `standard` 调用 PDF 原页对应的预设。使用 `{"slides":[{"standard":1},{"standard":2},{"standard":3},{"standard":14},{"standard":18},{"standard":27},{"standard":34}]}` 可以生成七张标准结构页。直接调用时使用原稿内容与原始图案编号。标准页中的图片、章名和文本分别可选。要直接键入新编号，可增加 `"editable_numbers":true`。

- `{"standard":1,"title":"星动纪元\n客户技术交流","date":"2027 年 1 月"}`。换标题且省略 date 会去掉标准稿日期。
- `{"standard":2,"items":[{"title":"业务挑战"},{"title":"实施方案"}]}`。目录根据 items 自动编号。
- `{"standard":18,"number":2,"title":"实施方案"}`。原方案视觉作为本次第二章。
- `{"standard":34}`。默认用原页二维码、官网和销售邮箱，传 qr 或 contact 替换，传空字符串可去除对应字段。
- 正文均继承同一个母版。图片地址可以是相对 JSON 的文件路径，也可用 `@workcell.jpg` 等内置素材名。只在对应主题使用相关原图。

## 新的正文布局

见 `body-examples.json` 中的三个完整例子。使用 `python -B scripts/render.py references/body-examples.json body.pptx` 可直接试排。

- `product` 使用 title、可选 subtitle、images（1–2 张），left 和 right 分别为 1–3 个 title/body 对象，可选 caption、note。原图等比完整放置。
- `panorama` 使用 title、可选 subtitle、image（默认物流全景）、stages（2–6 个环节）、items（1–3 个 title/body 对象）、可选 note。其他主题请提供对应场景图。
- `actions` 使用 title、groups（2–3 栏）、可选 note。每栏含 title、summary、rows（1–3 组），每组带 images（两张按时序排列的原始画面）和 caption。
