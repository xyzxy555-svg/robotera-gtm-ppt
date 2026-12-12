# 星动纪元 GTM 制稿助手

根据一段文字、数据表、现场照片或已有演示文稿，制作沿用星动纪元黑色母版的可编辑 PPT。适用于销售方案、产品介绍、项目排期、客户案例和 GTM 汇报。

**[下载 WorkBuddy / 豆包工作安装包（v1.0.0，14.6 MB）](https://github.com/xyzxy555-svg/robotera-gtm-ppt/raw/refs/heads/main/dist/robotera-gtm-ppt.zip)**　·　[安装与试排](references/quickstart.md)　·　[查看全部 34 页版式](assets/standard-pages.jpg)

内含产品原图与客户现场照片。请在已获授权的团队内使用。访问私有仓库需先登录有权限的 GitHub 账号。

## 三步开始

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
| 数字汇报 | 使用本次材料的统计周期、数值、单位与证据。原生柱状图支持编辑数据 |

<details>
<summary>查看 12 页物流示例</summary>

![按模板生成的 12 页物流示例](docs/logistics.jpg)

</details>

<details>
<summary>查看产品参数、物流全景和动作对照三种正文</summary>

![三种正文示例](docs/product.jpg)

</details>

## 环境与验证

客户端需能读取附带资源，并具备本地脚本执行或 PowerPoint 编辑能力。只提供对话的入口可使用[排稿指令](references/portable-prompt.txt)生成逐页文案。脚本生成需要 Python 3.10+、python-pptx 和 Pillow。请在打开 PPT 的设备上检查微软雅黑的实际显示。

本版已在本地解压后试排 21 页，覆盖 12 页物流稿、3 种正文、5 页灵巧手介绍和 1 页可编辑数据图表。物流参考稿分为 5 个 PDF 文件，34 页的文字与渲染画面均已和原稿逐页比对。WorkBuddy 和豆包工作客户端尚未实机验收。

## 维护和打包

[制稿规则](SKILL.md) · [JSON 字段说明](references/slide-plan.md) · [整套稿范例](references/example.json) · [正文范例](references/body-examples.json)

在仓库根目录运行以下命令。安装依赖建议使用独立的 Python 虚拟环境。Windows 可将 `python` 换成 `py -3`，macOS 可用 `python3`。

```sh
python -m pip install -r scripts/requirements.txt
python -B scripts/render.py references/example.json sample.pptx
python -B scripts/render.py references/body-examples.json layouts.pptx
python tools/package.py --check
```

更新规则、脚本或素材后，运行 `python tools/package.py` 重新生成 `dist/robotera-gtm-ppt.zip` 和 [SHA256SUMS](dist/SHA256SUMS)，然后执行 `python tools/package.py --check` 对比每个文件。发布新版本时一并更新版本号、安装包和校验文件。
