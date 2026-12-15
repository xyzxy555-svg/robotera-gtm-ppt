# 星动纪元 GTM 制稿助手 v4.2

**[下载 v4.2 技能包](https://github.com/xyzxy555-svg/robotera-gtm-ppt/raw/refs/heads/main/dist/robotera-gtm-ppt.zip?v=4.2.0)** · [Lovable 制稿助手](https://robotera-gtm-ppt.lovable.app/) · [选版指南](references/selection.md) · [12 种原稿构图](references/native-layouts.md) · [校验码](dist/SHA256SUMS)

将文字、数据表、照片或旧稿做成星动纪元风格的可编辑 PowerPoint。适用于销售方案、产品介绍、客户案例、项目计划和 GTM 汇报。

## 把这个链接发给豆包或 WorkBuddy

```text
请读取 https://github.com/xyzxy555-svg/robotera-gtm-ppt 的星动纪元 PPT v4.2 规范和技能包。先按我的需求拆出整套稿每一页要回答的问题、核心观点和证据，连读检查逻辑。再逐页判断因果、流程、递进、总分、主次、并列或对比，区分原因与结果，按分组、要点数、图文和篇幅选择合适的咨询版式或物流原稿构图。不要见三点就排三栏、见四点就排四格。最后套用星动黑灰渐变母版、品牌蓝和微软雅黑，逐页看图检查，交付可编辑 PPTX。只使用已确认的资料，按指定页数制作。
```

发完后可直接附上材料和要求，例如「给物流客户做一页案例，左边放现场照片，右边分开写单机峰值、平均节拍和验收目标」。若暂时只想学习风格，读完后简要说明版式和需要的素材，等收到任务再制稿。

## 新主题先写观点，再选版式

1. 读需求和证据，写清受众、目标、每页的问题和核心判断。连读全稿观点，检查推理是否连贯。
2. 分清结果、机制、证据和例子。三点可能是两因一果，也可能是三个步骤或一个主张加两个支撑。四点按两个主题分组时可左右排，逐项对照时可上下排，真正有两个独立维度时才用双轴四象限。
3. 选好构图后再套星动品牌。模型负责理解和分类，脚本结合关系、内容数量、分组、图像与文字长度筛选构图，并记录采用的理由。全程保留可编辑文字、图层和连接线。

[观点稿示例](references/outline.json) · [关系稿示例](references/relations.json) · [匹配规则与咨询设计参考](references/selection.md)

下面用虚构的门店培训情境演示 12 种版式。可以对照第一排的三页和第二排的三页，看相同的要点数如何因关系变化而改变构图。

![门店培训示例的 12 种逻辑版式，来自 PowerPoint 实际导出](docs/logic-v4.2.jpg)

## 星动纪元 PPT 制稿规范

以下规则可在能读取本页的对话中直接使用。能打开文件时，优先读取[完整制稿规则](https://raw.githubusercontent.com/xyzxy555-svg/robotera-gtm-ppt/main/SKILL.md)、[黑色母版](https://raw.githubusercontent.com/xyzxy555-svg/robotera-gtm-ppt/main/assets/black-theme.pptx)和[34 页参考图](https://raw.githubusercontent.com/xyzxy555-svg/robotera-gtm-ppt/main/assets/standard-pages.jpg)。

1. **确定讲给谁听。** 按本次受众、核心结论和页数安排内容。单页只做一页，局部修改保留其余原稿。数据取自本次材料，保留统计周期、单位、型号与来源。缺少数值时留空或标明待确认，示例数据只用于理解版式。
2. **沿用黑色母版。** 使用 16:9 宽屏和微软雅黑。正文采用黑灰渐变，保留右上白色 Logo。在 960 × 540 pt 画幅上沿用原稿的标题位置和信息层级。标题、正文、数字、英文和图表标签统一用微软雅黑。白色标题、灰色说明，重点数字用蓝色 `#3F66F6`。
3. **按页型复用原稿。** 封面用 P1 的左侧两行标题与右侧抱箱机器人，目录用 P2 的暗色剪影与蓝色编号。公司、洞察、方案、案例的章节扉页依次参考 P3、P14、P18、P27。按本次章节重排编号。封底沿用 P34 的 THANKS、二维码、官网和邮箱。
4. **让版式服务于结论。** 内容和证据适合既有物流画面时，按[原稿对象与版式](references/native-layouts.md)选取主图、引线、局部标注与数据区域。按材料安排页数，普通正文避免默认排成表格。产品参数参考 P10–12，机型居中、两侧列关键参数。物流全景参考 P19，工程工位参考 P22–23，实施时间轴参考 P24。客户案例参考 P30–31，按现场难题、技术动作和结果配实拍图。动作对比参考 P32，使用连续实拍帧。更多细节见[版式索引](https://raw.githubusercontent.com/xyzxy555-svg/robotera-gtm-ppt/main/references/page-map.md)。
5. **保留可编辑对象。** 标题、正文、数据图表和图片可独立选择。使用同型号产品原图，保持比例，客户现场照片只用于对应客户。交付前逐页检查换行、遮挡、裁切、Logo、日期和数据口径。

## 在对话中制作文件

- **能读取文件并制作 PPTX** 时，使用[完整素材与脚本包](https://raw.githubusercontent.com/xyzxy555-svg/robotera-gtm-ppt/main/dist/robotera-gtm-ppt.zip?v=4.2.0)，按包内 `SKILL.md` 选择母版和参考页。可用平台自带的演示文稿工具打开母版，或按下方说明在本地生成。用户的业务材料只用于本次制稿，无需上传到 GitHub。
- **只能阅读网页** 时，按上述规则输出每页标题、结论、分区文案、图片位置、图表数据及参考页码。没有读取到母版或没有实际生成文件时，说明当前可交付的内容。
- **希望后续对话反复调用** 时，可按下方说明导入本地技能。读取链接只提供当前对话的参考，能否保存为长期技能取决于客户端。

## 可选安装

**[下载 WorkBuddy / 豆包工作安装包（v4.2.0，约 14.7 MB）](https://github.com/xyzxy555-svg/robotera-gtm-ppt/raw/refs/heads/main/dist/robotera-gtm-ppt.zip?v=4.2.0)**　·　[安装与试排](references/quickstart.md)　·　[查看全部 34 页版式](assets/standard-pages.jpg)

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

### 物流原稿的 12 种可编辑构图

![12 种版式的 PowerPoint 导出预览](docs/layouts-v4.1.jpg)

用 [layouts.json](references/layouts.json) 试排上述 12 页。产品、客户和数字来自物流示例，制作新稿时应核对每个未替换的对象。样例保留了原稿紧凑的文本框，换字后需查看导出画面。

## 环境与验证

客户端需能读取附带资源，并具备本地脚本执行或 PowerPoint 编辑能力。只提供对话的入口可使用[排稿指令](references/portable-prompt.txt)生成逐页文案。脚本生成需要 Python 3.10+、python-pptx、Pillow 和 pypdf。请在打开 PPT 的设备上检查微软雅黑的实际显示。

公开包从随附的 5 份物流 PDF 读取原页配图，复用原稿的可编辑图层。配图分辨率以公开参考稿为准。源目录的 XML 在安装包内按页压缩为 .xml.gz，脚本支持两种格式。新主题示例使用 12 个独立的练习问题。运行后会生成 analysis.plan.md 和 analysis.pptx。示例数据和情境仅用于演示，不代表客户实测。WorkBuddy 和豆包工作客户端尚未实机验收。

## 维护和打包

[制稿规则](SKILL.md) · [JSON 字段说明](references/slide-plan.md) · [整套稿范例](references/example.json) · [正文范例](references/body-examples.json)

在仓库根目录运行以下命令。安装依赖建议使用独立的 Python 虚拟环境。Windows 可将 `python` 换成 `py -3`，macOS 可用 `python3`。

```sh
python -m pip install -r scripts/requirements.txt
python -B scripts/story.py references/outline.json
python -B scripts/render.py references/outline.json analysis.pptx --logic references/relations.json --plan-only
python -B scripts/render.py references/outline.json analysis.pptx --logic references/relations.json
python -B tools/test_plan.py .
python -B scripts/render.py references/example.json sample.pptx
python -B scripts/render.py references/layouts.json layouts.pptx
python tools/package.py --check
```

更新规则、脚本或素材后，运行 `python tools/package.py` 重新生成 `dist/robotera-gtm-ppt.zip` 和 [SHA256SUMS](dist/SHA256SUMS)，然后执行 `python tools/package.py --check` 对比每个文件。发布新版本时一并更新版本号、安装包和校验文件。
