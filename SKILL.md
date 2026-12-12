---
name: robotera-gtm-ppt
display_name: 星动纪元 GTM 制稿助手
display_name_en: RobotEra GTM Presentations
description: 用户提出按星动纪元、RobotEra、星动黑色模板、物流标准稿制作或修改 PPT、方案、案例、销售汇报时使用。将文字、图片、数据或旧稿排成可编辑的品牌 PowerPoint。支持任意主题的整稿和单页。
description_zh: 把业务材料制作成星动纪元黑色模板 PPT，内含物流标准页、品牌图片和可编辑图表。
description_en: Build editable RobotEra presentations with a black master, reference pages, and product images.
version: "1.0.0"
author: "RobotEra GTM"
icon: assets/icon.png
---
# 星动纪元 GTM 制稿助手

## 先认准两份标准文件

- 所有新正文都从 `assets/black-theme.pptx` 的“标题与项目符号”版式创建。随包母版沿用《黑色模板》的原版式和 Logo，仅压缩背景图。任意新主题、单页、插页、图表、图片页和自定义正文都保留原母版的黑灰渐变、右上白色 Logo、画幅和版心。已有文稿局部改稿按用户限定的范围编辑原对象。
- 34 页《星动纪元快递物流解决方案》（2026 年 12 月版）按原页码分为五份，分别为 `assets/logistics-01-09.pdf`、`assets/logistics-10-16.pdf`、`assets/logistics-17-22.pdf`、`assets/logistics-23-27.pdf`、`assets/logistics-28-34.pdf`。先看 `assets/standard-pages.jpg` 和 `references/page-map.md`，再打开对应文件核对原稿。文件内页序为原页码减起始页码加一，如 P24 在第 23–27 页文件的第 2 页。
- 需要封面、目录、章扉、封底时直接复用 `references/standard-pages.json`。选用页码依次为 1、2、3、14、18、27、34。保留原图、字号和位置。单页指令直接做该页。整稿按实际章节决定结构，遵守用户指定的页数。

## 把本次材料排进模板

1. 从文字、表格、照片、草图或旧稿提取受众、要讲的结论、页数及必须保留的原文。用户已指定版式或局部修改时优先执行。保留草图的栏目、关系与顺序。
2. 标准物流稿可以原样复用 7 张结构页。新主题保持构图，替换封面标题与日期、目录与章名，按真实顺序给章节编号。总目录概括全稿，章扉每次只引入一个章节。封底默认保留原稿的 THANKS、品牌二维码、官网和 Sales@robotera.com。
3. 依据内容和证据选正文。机型规格用中间产品图加两侧参数，端到端流程用全景图，工位关系用现场图，进场计划用时间轴，动作效果用成对的前后帧。数据页优先可编辑图表。对照标准 PDF 重现内容层次与留白。每张正文都沿用黑色模板的内容布局。
4. 机器人用 `references/page-map.md` 中的真实原图或本次同型号素材。保持面罩、机身、手指、底座和 Logo 的原始造型。产品型号与照片相符，图片等比缩放并保留关键动作。只有在对应客户的案例中使用其数据和现场照。用户换主题时同步替换旧数字、标签、图表数据和备注。
5. 按 `references/slide-plan.md` 编写 UTF-8 JSON。在技能目录运行 `python -B scripts/render.py plan.json result.pptx`。需要 python-pptx 和 Pillow。参考 `references/example.json` 的 12 页整稿与 `references/body-examples.json` 的机型、全景和动作范例。脚本暂未内置的版式，在同一黑色母版上用原生文字、线条、表格、图表和独立图片完成。
6. 渲染并逐页检查成稿。封面、目录、扉页、封底与指定标准页对应，正文有正确的母版和品牌区。核对标题换行、内容裁切、编号、案例单位和日期。确认标题、数字和图片可以单选，图表可以编辑数据。交付可编辑 PPTX。

## 运行与交付

- 仅用于指定星动纪元模板或明确调用本技能的任务。先读取用户的材料和页数要求。原始文档只读，工作文件和成稿写到本次任务的可写目录。不要把客户照片、文件或数据发到外部服务。
- 已具备生成 PPTX 的环境时直接完成制稿。找到含此文件的目录，用该目录下的 `scripts/render.py`。计划与输出使用绝对路径，含空格的路径加引号。可按环境选择 python、python3 或 py -3。
- 先用 `python -c "import pptx, PIL"` 检查依赖。缺少依赖且环境允许时，在项目虚拟环境内运行 `python -m pip install -r scripts/requirements.txt`。生成演示文稿无需联网、账号或 API 密钥。
- 文字超长时拆分页面或压缩措辞，保留用户指定的原文和数值。脚本不可用时优先用平台的演示工具打开随包母版，按同一规范填版。仅能输出文字时按 `references/portable-prompt.txt` 提供逐页内容，说明仍需导出 PPTX。
- 给用户可编辑的 .pptx 成稿。明确指出缺失的关键图片或尚未核实的指标。示例仅演示结构。首次使用和试排可查 `references/quickstart.md`。
