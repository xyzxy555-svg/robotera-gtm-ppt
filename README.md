# 星动纪元 GTM 制稿助手 v4.3

**[下载 v4.3 技能包](https://github.com/xyzxy555-svg/robotera-gtm-ppt/raw/refs/heads/main/dist/robotera-gtm-ppt.zip?v=4.3.0)** · [Lovable 制稿助手](https://robotera-gtm-ppt.lovable.app/) · [构图与素材指南](references/art-direction.md) · [自由画布](references/canvas.md) · [校验码](dist/SHA256SUMS)

用星动纪元的视觉语言制作可编辑 PPT。根据每页真正要讲的事重新构图。适用于销售方案、客户案例、产品介绍、GTM 汇报和陌生主题。

## 直接发给豆包或 WorkBuddy

```text
请读取 https://github.com/xyzxy555-svg/robotera-gtm-ppt 的星动纪元 PPT v4.3 规范和技能包。先根据我的需求和资料梳理全稿，写清每页的问题、观点和依据。逐页判断逻辑，想清观众第一眼看什么、如何读懂。参考物流原稿和咨询案例的构图手法，自由设计每页，不按要点数或固定模板填空。先看可用素材，再按需组合实拍、局部放大、原生图表、可编辑图标、渐变或专门绘制的概念插图。保持星动黑灰渐变母版、品牌蓝、右上白标和微软雅黑。逐页试画、看图修改，再合成整稿复核并交付可编辑 PPTX。概念图须与实拍区分，只使用有依据的事实。
```

附上主题、受众、材料和页数。也可直接要求从某页开始迭代，保留此前已确认的部分。

## 如何设计一页新内容

1. **读完整套材料。** 按受众和目的写出每一页要回答的问题、观点和依据，连读检查顺序和缺口。此时不指定模板。
2. **先想画面。** 逐页分析对象、动作和关系。先看这次能用的图片与数据，按需借用物流原稿的取景、局部放大或引线手法。难页先构思两种不同的讲法，选择最能让人读懂的一种。要点数量只用来估计容量。
3. **逐页画好再合稿。** 作者可以独立安排文字、原图、任意曲线、透明渐变和 35 个可编辑线性图标。可配合所在平台的生图工具单独创作插图。逐页试画，看图纠正裁切、阅读顺序、证据遗漏和对齐。合稿后再通看整套。
4. **保持品牌一致。** 正文继承 [黑色母版](assets/black-theme.pptx)，16:9、右上白色标志、银白标题、品牌蓝 #3F66F6。中英文、数字、图表和备注统一微软雅黑。保持已确认的客户、机型、数据口径和素材使用范围。

[完整制稿规则](SKILL.md) · [物流 34 页视觉参考](assets/standard-pages.jpg) · [可运行的自由绘图例子](references/canvas.md) · [跨平台文字指令](references/portable-prompt.txt)

### 门店培训中的一次耳机试戴

这张虚构示例把一次接待放回顾客行走的空间。入口处问需求，试听台比较听感，在柜台确认体验。概念图由 AI 单独生成，文字、引线与图标在 PowerPoint 内分层绘制。示例只展示构图方法，不代表真实客户或业务项目。

![虚构耳机门店的自由构图试样](docs/earphones-v4.3.png)

### 逐页工作方式

解压后按 [自由画布说明](references/canvas.md) 创建本次材料对应的 outline.json 和 design.json。由 AI 负责理解与构思，脚本在本地完成绘制。设计不依赖模板编号。试画和合稿之间要实际看图、改稿。脚本会检测试样是否过期，审美和内容仍需看图确认。

```sh
python -m pip install -r scripts/requirements.txt
python -B scripts/story.py outline.json
python -B scripts/render.py outline.json result.pptx --design design.json --proofs proofs
# 在 Windows PowerPoint 可用时运行 ./scripts/review.ps1 proofs 导图复核
python -B scripts/render.py outline.json result.pptx --design design.json --assemble proofs
```

## 在对话中制作文件

- **能读取文件并制作 PPTX** 时，使用[完整素材与脚本包](https://raw.githubusercontent.com/xyzxy555-svg/robotera-gtm-ppt/main/dist/robotera-gtm-ppt.zip?v=4.3.0)，按包内 `SKILL.md` 选择母版和参考页。可用平台自带的演示文稿工具打开母版，或按下方说明在本地生成。用户的业务材料只用于本次制稿，无需上传到 GitHub。
- **只能阅读网页** 时，按上述规则输出每页标题、结论、分区文案、图片位置、图表数据及参考页码。没有读取到母版或没有实际生成文件时，说明当前可交付的内容。
- **希望后续对话反复调用** 时，可按下方说明导入本地技能。读取链接只提供当前对话的参考，能否保存为长期技能取决于客户端。

## 可选安装

**[下载 WorkBuddy / 豆包工作安装包（v4.3.0，约 14.8 MB）](https://github.com/xyzxy555-svg/robotera-gtm-ppt/raw/refs/heads/main/dist/robotera-gtm-ppt.zip?v=4.3.0)**　·　[安装与试排](references/quickstart.md)　·　[查看全部 34 页版式](assets/standard-pages.jpg)

产品原图、客户现场照片及品牌标识请在获得相应授权的范围内使用。

1. 下载上方的 `robotera-gtm-ppt.zip`。请直接使用这个安装包，GitHub 的「Code → Download ZIP」会打包整个代码仓库并额外套一层目录。
2. 在 **WorkBuddy** 选择「技能 → 添加技能 → 上传技能」。在 **豆包工作电脑端** 进入技能管理，选择导入本地技能。若选择器只接受文件夹，将安装包解压到 `robotera-gtm-ppt`，选择直接含 `SKILL.md` 的目录。
3. 选择「星动纪元 GTM 制稿助手」，附上本次材料，写清对象、页数和要强调的结论。示例可以直接复制。

> 用星动纪元模板，把附件做成 1 页客户案例。左侧用现场图展示三个环节，右侧分别写出实测峰值、平均节拍和验收目标。缺少的数据留空。交付可编辑 PPTX。

> 用星动纪元模板，做 7 页 XHAND 客户交流稿。依次为封面、目录、产品扉页、产品参数、应用扉页、应用场景和封底。用手背与掌面原图，正文沿用黑色母版，只使用附件中的参数。

## 版式与配图

| 任务 | 使用方式 |
| --- | --- |
| 单页或插页 | 直接从[黑色母版](assets/black-theme.pptx)创建正文，保留右上白色 Logo、黑灰渐变和统一标题位置 |
| 整套方案 | P1 封面、P2 目录、P3 / P14 / P18 / P27 章节扉页、P34 封底可直接调用，按本次内容调整标题、章序与日期 |
| 产品、工位、进场计划、客户证据 | 依据[版式索引](references/page-map.md)选取图文比例和层级。机器人使用同型号原图，客户数据和照片仅用于对应案例 |
| 数字汇报 | 使用本次材料的统计周期、数值、单位与证据。原生柱状图和折线图支持编辑数据，漏斗与瀑布图用可编辑图形呈现，修改数值后需重新生成 |

### 按需参考物流原稿的可编辑构图

![12 种版式的 PowerPoint 导出预览](docs/layouts-v4.1.jpg)

用 [layouts.json](references/layouts.json) 试排上述 12 页。产品、客户和数字来自物流示例，制作新稿时应核对每个未替换的对象。样例保留了原稿紧凑的文本框，换字后需查看导出画面。

## 环境与验证

客户端需能读取附带资源，并具备本地脚本执行或 PowerPoint 编辑能力。只提供对话的入口可使用[排稿指令](references/portable-prompt.txt)生成逐页文案。脚本生成需要 Python 3.10+、python-pptx、Pillow 和 pypdf。请在打开 PPT 的设备上检查微软雅黑的实际显示。

公开包从随附的 5 份物流 PDF 读取原页配图，复用原稿的可编辑图层。配图分辨率以公开参考稿为准。源目录的 XML 在安装包内按页压缩为 .xml.gz，脚本支持两种格式。旧版的 12 个独立练习问题可继续用 --logic 运行。示例数据和情境仅用于演示，不代表客户实测。WorkBuddy 和豆包工作客户端尚未实机验收。

图标取自 [Lucide](https://lucide.dev/)，已转成可编辑的路径。分发时保留 [完整许可证](references/lucide-license.txt)。

## 维护和打包

[制稿规则](SKILL.md) · [JSON 字段说明](references/slide-plan.md) · [整套稿范例](references/example.json) · [正文范例](references/body-examples.json)

在仓库根目录运行以下命令。安装依赖建议使用独立的 Python 虚拟环境。Windows 可将 `python` 换成 `py -3`，macOS 可用 `python3`。

```sh
python -m pip install -r scripts/requirements.txt
python -B scripts/inventory.py
python -B tools/test_canvas.py .
# 以下用于检查旧版兼容性
python -B scripts/story.py references/outline.json
python -B scripts/render.py references/outline.json analysis.pptx --logic references/relations.json --plan-only
python -B scripts/render.py references/outline.json analysis.pptx --logic references/relations.json
python -B tools/test_plan.py .
python -B scripts/render.py references/example.json sample.pptx
python -B scripts/render.py references/layouts.json layouts.pptx
python tools/package.py --check
```

更新规则、脚本或素材后，运行 `python tools/package.py` 重新生成 `dist/robotera-gtm-ppt.zip` 和 [SHA256SUMS](dist/SHA256SUMS)，然后执行 `python tools/package.py --check` 对比每个文件。发布新版本时一并更新版本号、安装包和校验文件。
