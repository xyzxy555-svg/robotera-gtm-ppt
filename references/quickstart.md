# 星动纪元 GTM 制稿助手

## 安装与调用

WorkBuddy 的「技能」中选择「添加技能 → 上传技能」。豆包工作电脑端在技能管理中选择导入本地技能。选择下载好的 robotera-gtm-ppt.zip。若文件选择器要求目录，将 ZIP 解压到 robotera-gtm-ppt 文件夹，选取直接包含 SKILL.md 的这一层。

在新对话里选择「星动纪元 GTM 制稿助手」，附上文字、数据表、照片或旧稿。此后直接描述想讲的内容和页数即可。含客户实拍，限获授权的同事使用。

## 可以这样说

- 用星动纪元模板，按附件做 1 页客户案例。左边按三类包裹放图，右边写现场节拍和验收目标。只用附件中的数据，交付可编辑 PPTX。
- 用星动纪元模板做 7 页 XHAND 客户交流稿。封面、目录、产品扉页、产品图与参数、应用扉页、应用场景、封底各一页。正文用黑色母版，保留手背和掌面原图。
- 把附件里的季度数据做成一页星动纪元 PPT。左边画可编辑的渠道线索量柱状图，右边列出本次最大变化和下一步动作，页脚写清统计周期。

## 新正文逐页试画

先阅读 [构图与素材指南](art-direction.md) 和 [自由画布](canvas.md)，后者有完整的单页试画、改稿与合稿命令。使用 python -B scripts/inventory.py 查看图片和图标。

## 旧稿脚本试排

在解压后的目录内使用 Python 3.10 或以上。建议使用虚拟环境。Windows 可将 python 换成 py -3，macOS 可用 python3。

```sh
python -m pip install -r scripts/requirements.txt
python -B scripts/render.py references/example.json sample.pptx
python -B scripts/render.py references/body-examples.json layouts.pptx
```

第一条制稿命令生成 12 页物流样例，第二条生成产品、全景和动作三种正文。正常制稿请使用本次材料编写新的 JSON。字体使用微软雅黑，缺少该字体时需核对换行。全文版式索引见 page-map.md，输入格式见 slide-plan.md。
