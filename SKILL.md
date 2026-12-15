---
name: robotera-gtm-ppt
description: 用星动纪元 RobotEra 品牌规范制作或修改可编辑 PPT。面向 GTM 汇报、解决方案、客户案例和新主题，先拆逐页观点，再根据逻辑关系、分组和信息量选版。用户指定星动模板、物流标准稿或本技能时使用。
metadata:
  version: "4.2.0"
  author: RobotEra GTM
---
# 星动纪元 GTM PPT v4.2

## 1　先完成整套稿的逐页观点

从需求中确认受众、要回答的问题、期望的决策和篇幅。使用当前材料，保留事实边界和来源。先写完整的 outline.json。每一页单独写一个问题、一句能回答这个问题的观点、支撑它的原始要点和证据。区别观察、解释和建议。连读全部观点，检查是否回应需求，有无重复和推理跳步。此时不指定列数、图形或模板，不强行补成三个要点。

## 2　逐页分析关系，再匹配版式

阅读 [选版指南](references/selection.md)。在 relations.json 中按正文页 ID 分析每个要点的作用，写明关系和判断依据。先分清原因、过程、结果、例子与结论，再数每层有几项，判断是否分组、是否需要对照、图像和数据能否直接证明观点。

- 三项可以是两因一果、三个步骤、一个主张加两个依据，或同一主体的三个部分。分别考虑汇聚图、流程、主次分区、中心全景或总分树。只有有证据的因果才画因果箭头。
- 四项先检查是 1+3、2+2、四步还是四项独立。两组可按组左右排，或按同一观察维度上下排。仅在两个独立维度各有两档时使用双轴四象限。
- 有可比数字先看趋势、差异、转化或增减。有真实场景或产品标注时，按 [物流页型](references/design.md) 和 [原稿构图](references/native-layouts.md) 选择专用证据页。旧稿的内容和结构必须都适合本次材料才能沿用。陌生主题重新组织，禁止回退成无图的等宽三栏或整页横线清单。

对照 [观点稿](references/outline.json) 与 [关系稿](references/relations.json) 了解格式。由你完成两步，不把填 JSON 或挑版式的工作交给用户。用户仅要方案时输出观点和选版说明即可。要求制稿时直接继续，无需例行等待确认。

## 3　选定构图后应用品牌

16:9，960 × 540 pt。正文继承 assets/black-theme.pptx，黑灰渐变、右上白色 Logo，文字银白 #F5F7FA、说明灰 #BEC7D3、品牌蓝 #3F66F6。中英文、数字、图表、脚注和备注统一微软雅黑。标题避开品牌区。留白、字号和对齐突出一个主视觉，不靠增加卡片、边框或色块制造变化。

页数由任务决定。按需复用物流 P1 封面、P2 目录、P3/14/18/27 章扉、P34 封底。单页只做一页，局部编辑保留未指定对象。原稿有 12 种可编辑正文构图，见 assets/standard-pages.jpg 和 references/page-map.md。保留原图比例、工位引线和图层。联合品牌页只放一组标志。原稿客户、数字、图片、备注必须逐项核对，不跨项目挪用。只使用获授权的素材，业务资料留在本地。

## 4　生成和复核

公开版用 pypdf 从随包的公开物流 PDF 读取配图，已裁切的图像保留原稿坐标。首次使用先在技能目录运行 python -m pip install -r scripts/requirements.txt。使用本次工作目录的绝对路径，第一步完成后先检查全稿观点，第二步完成后先看候选构图，再绘制。

    python -B scripts/story.py outline.json
    python -B scripts/render.py outline.json result.pptx --logic relations.json --plan-only
    python -B scripts/render.py outline.json result.pptx --logic relations.json

第二条只生成 result.plan.md，第三条同时生成 PPTX 和说明。计划文件留在工作目录，交付时按需附上。兼容既有专用页 JSON，见 references/slide-plan.md。没有执行环境时仍先分析全稿和逻辑，再用平台可用工具沿用相同构图。仅能输出文字时按 references/portable-prompt.txt 交付逐页图文计划。

Windows 有 PowerPoint 时运行 ./scripts/review.ps1 result.pptx 导出逐页 PNG，其他环境使用可用渲染器。先看缩略图，检查能否一眼辨认流程方向、因果和主次。再放大检查断行、裁切、对齐、遮挡、可编辑性、日期、数字和来源。连续相同版式需有可比较的理由。若画面丢失层次，回到关系稿重新选版并重渲染。未实际查看的项目要说明。
