---
name: robotera-gtm-ppt
description: 按星动纪元 RobotEra 黑色品牌模板和物流解决方案风格制作或修改可编辑 PPT，适用于 GTM 汇报、客户案例、机器人产品及经营分析。用户指定星动模板、物流标准稿或本技能时使用。
metadata:
  version: "4.1.0"
  author: RobotEra GTM
---
# 星动纪元 GTM PPT · 4.1

## 优先复用原稿构图

先读 references/native-layouts.md 和 references/native.json。原稿有匹配页面时优先使用 native，保留可编辑对象组、非等宽区域、图像裁切、局部引线与层级。客户联合标志页使用同一黑底、无重复 Logo 的空白版式。参考页的标题位置优先于通用坐标。内容变化时逐一核对对象，严禁将无关客户、数字或历史结论带进新稿。

普通正文不默认生成清单。仅在用户确实需要逐行清单时使用 content 加 layout=list。动作过程优先放大关键动作，要求总览才使用多列帧。经营图表用于解释真实数据。找不到匹配版式时先按内容重新设计，明确主图、证据与标注的空间关系，不能把独立的视觉元素压成同样大小的行列。交付前将渲染图与对应原稿并排对照，检查主体占比、视觉顺序、标注落点和品牌区，修正错位或重叠。

## 每页先找证据，再定构图

先看 assets/standard-pages.jpg 和 references/page-map.md。对照 assets 下对应页码的物流 PDF，确定主图或数据占比、留白、标题位置和阅读顺序。每张正文先在内部写清「受众看完要记住什么，画面中哪里可以看出这一点」。按 references/design.md 选择最能解释结论的画法。参考稿只提供构图和已核实的素材，客户、数据、现场照片不得跨项目混用。只用用户授权的素材，客户资料留在本地。

按用户指定页数和范围制作。单页、局部修改不额外插页，局部改稿只修改指定对象。整稿从 references/standard-pages.json 按需选用封面 P1、目录 P2、章扉 P3/14/18/27、封底 P34，按实际章节重排编号、标题、日期。短稿可省略目录和章扉。移除不适用的原稿文字、数字和备注。勿把 9 页母版或示例页数当成篇幅。

## 品牌固定项

- 16:9，正文用 assets/black-theme.pptx 中的“标题与项目符号”版式。保留原黑底、黑灰渐变、右上白色 Logo 和版心。结构页沿用原构图。所有可编辑文字统一微软雅黑（Microsoft YaHei），包括英文、数字、图例、坐标轴、页脚及备注。保留原 Logo 图形。缺字库时说明替代显示风险。
- 960 × 540 pt 画幅，正文页标题从左 47、上 35 pt 起，通常 29–35 pt。主文字银白 #F5F7FA，说明灰 #BEC7D3，品牌蓝 #3F66F6 标重点，小字优先浅蓝 #97B3FF。图表透明底。画面优先给产品、动作和关键数据。避免大段白字、重复卡片、无关发光装饰和满屏蓝色。
- 用真实同型号产品和原始现场图。保持图像比例，保留手指、箱体、面单、底座等关键细节。每个标注就近对应画面。无图时用已有数据、关系、流程组织页面，禁止伪造实拍或数据。

## 制作与检查

按 references/slide-plan.md 与 references/design.md 写 UTF-8 JSON。示例见 references/example.json、body-examples.json 和 v4-examples.json。示例经营数字只供测试。首次使用先运行 python -m pip install -r scripts/requirements.txt。公开版利用 pypdf 从随包 PDF 读取配图，保留可编辑文字和图层。在技能目录执行：

    python -B scripts/render.py plan.json result.pptx

输出写入本次可写工作区，使用绝对路径，保留原件。整稿生成时脚本统一主题和文字字体。局部修改旧稿时勿调用全稿字体归一化。脚本未覆盖的内容可在同一母版上用原生对象单独设计。无法运行时按 references/portable-prompt.txt 使用平台可用工具，说明实际交付格式。

Windows 装有 PowerPoint 时可运行 PowerShell 脚本 ./scripts/review.ps1 result.pptx，输出逐页 PNG 和疑似文字溢出项。其他环境用可用的渲染器。先看整稿缩略图对比节奏，再放大每一页按 references/design.md 复核。修复后重渲染。报告尚未验证的项目，未看过画面时不得宣称视觉验收通过。交付可编辑 PPTX。
