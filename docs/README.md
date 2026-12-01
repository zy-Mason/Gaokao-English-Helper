# 高考英语单词助手（Gaokao-English-Helper）

## 这是什么

一个面向**高考英语备考**的本地小工具：把你在笔记本上抄的单词笔记拍成照片，自动识别、整理成词条库，按"高考重要性"打分，再挑出高分词条让大模型写成一篇地道英语小故事，并输出 Markdown / PDF。此外还提供两种"默写版"导出，方便背完就测。

完整链路：

```
笔记照片 → OCR 识别 → 结构化词条(JSON) → 重要性打分 → AI 写故事(md/pdf)
                                              ├→ 默写版（加横线）
                                              └→ 中文默写版（译文+横线）
```

核心特点：

- **全自动流水线**：一次可并发识别几十张图片，OCR、拆词、打分、写作全程由大模型完成。
- **打分有据可依**：按"高三学生已掌握 3500 词"的基线，结合短语优先、熟词生义加分等规则打分，多轮随机分组取平均，拉开分差。
- **故事带动记忆**：200–350 词的连贯小故事，目标词以加粗嵌入语境，符合读后续写/应用文的表达习惯。
- **批量并发写作**：一次交互输入 n，即可并发生成 n 篇故事（各有独立选词与文件名），也支持按分数加权抽样选词。
- **配套默写练习**：在故事基础上自动生成横线填空版（保留英文）和中文提示版（写出英文），一键转 PDF。

## 项目结构

```
src/
├── main.py               # 命令行入口：工作目录问答 + 菜单分发
├── requirements.txt      # 第三方依赖
├── flows/                # 业务流程层
│   ├── ocr.py            # 图片 → 词条（OCR + 结构化 + 并发重试）
│   ├── rank.py           # 词条重要性打分
│   ├── story.py          # 写故事、并发生成 n 篇、批量转 PDF
│   └── dictation.py      # 默写版（横线 / 中文译文）生成
├── llm/                  # 模型调用层
│   ├── client.py         # 大模型调用封装（openai SDK + DeepSeek）
│   ├── prompts.py        # 提示词库（OCR、拆词、打分、写故事、翻译）
│   └── retry.py          # 异步任务通用重试（失败项重试、成功项不重复）
├── core/                 # 领域层
│   ├── schema.py         # 词条 JSON 契约（唯一事实来源，不碰文件系统）
│   ├── store.py          # 词条库读写与分数清除
│   ├── select.py         # 按分数抽取词条（纯函数）
│   └── render.py         # 词条渲染成扁平文本
├── infra/                # 基础设施层
│   ├── paths.py          # 工作目录状态、目录布局、路径沙箱
│   ├── io.py             # 文件读写、图片与 md 查找
│   ├── pdf.py            # md → pdf（pdfpecker 懒加载）
│   └── cli.py            # 命令行输入校验（词条数 / 故事数）
├── scripts/
│   └── smoke.py          # 回归基线：导入链、纯函数行为、依赖方向检查
└── test/                 # 手动调试脚本（需要 API Key，直接 python 运行）
```

依赖方向自下而上单向，禁止反向：

```
infra → core → llm → flows → main
```

`python src/scripts/smoke.py --strict-layers` 会用 AST 扫描全部 import 来强制这条规则；`flows` 之间的横向依赖必须显式列入白名单（目前只有 `story → rank`，因为写故事前会自动补打分）。

工作目录（启动时输入，必须含 `images/`）：

```
<工作目录>/
├── images/               # 待识别的笔记照片（只看这一层，不递归子目录）
├── data/json/            # 词条库（启动时自动创建），固定只有一个 words.json
└── output/               # 生成的故事 md/pdf（启动时自动创建）
```

## 怎么使用

### 1. 环境要求

- Python 3.10+
- 可用的 DeepSeek API Key（模型 `deepseek-flash`）
- 系统装有中文字体（如微软雅黑），否则转 PDF 时中文可能显示异常

### 2. 安装依赖

```powershell
pip install -r src/requirements.txt
```

依赖只有两个：`openai`（调用模型）和 `pdfpecker`（Markdown 转 PDF）。

### 3. 配置 API Key

通过环境变量提供，代码中读取 `DEEPSEEK_API_KEY`：

```powershell
$env:DEEPSEEK_API_KEY = "sk-xxxx"
```

在 PyCharm 里运行的话，也可以写到 Run Configuration 的环境变量中。

### 4. 运行

```powershell
cd src
python main.py
```

启动后先输入**工作目录**：目录必须已存在且其中含有 `images/` 文件夹，任一不满足都会提示后重新输入；`data/` 与 `output/` 不要求预先存在，启动时自动创建。之后按菜单选择流程：

| 选项 | 功能 | 说明 |
| --- | --- | --- |
| 1 | 识别图片为 JSON | 识别 `images/` 下的笔记照片，统一追加写入 `data/json/words.json`；重复识别只追加不覆盖 |
| 2 | 给词条打分 | 给 `data/json/words.json` 中未打分的词条打分，已打分的跳过 |
| 3 | 写故事并转 PDF | 输入取词数量和故事数量 n，从 words.json 中取分数最高的若干个词并发生成 n 篇故事，输出 `output/story_时间戳.md` 和同名 PDF；n>1 时文件名依次加 `_1`、`_2`…，同名时自动追加 `_2`、`_3` 序号，不会覆盖旧故事 |
| 4 | 清除分数 | 把 words.json 的词条分数置空，便于整体重新打分 |
| 5 | 完整流程 | 识别 → 打分 → 询问词条数和故事数量 n → 并发生成 n 篇故事 → PDF 一次走完 |
| 6 | 默写版 | 选一个故事 md（提示符会显示真实默认路径，回车则取**工作目录下最近修改的 md**，已排除 `_dictation` 版），在每个加粗英文后补编号横线，输出 `_dictation.md` + PDF |
| 7 | 指定 md 转 PDF | 输入工作目录内的 md 路径，在同目录生成同名 PDF |
| 8 | 中文默写版 | 用大模型把加粗英文译成中文，替换后补横线，输出 `_dictation_zh.md` + PDF |
| 9 | 按分数概率写故事 | 输入 x、y、n，从分数最高的前 x 个词条里按分数加权抽 y 个，并发生成 n 篇故事再转 PDF；分数越高被抽中概率越大，抽样不放回 |
| 0 | 退出 | |

### 5. 数据与输出

- 工作目录下固定三个子目录：`images/`（输入，必须手动建好）、`data/`（词条库）、`output/`（生成结果）；后两个启动时自动创建。
- 笔记照片直接放在 `images/` 下（只看这一层，子目录里的图片不会被识别），支持 jpg/png/webp 等常见格式；选项 1 不再询问路径，固定识别该目录。
- 唯一词条库为 `data/json/words.json`，结构为 `{"items": [{"en": "英文", "zh": "中文", "score": 8.5}]}`；重复识别只追加，不会覆盖已有词条。
- 所有生成结果落在 `output/`：故事带时间戳，一次并发生成多篇时带 `_1`、`_2` 序号，同名时再追加序号，不会覆盖旧故事；默写版按原文件名加后缀，重复生成会覆盖同名文件。
- `.idea/`、`__pycache__/` 已在 `.gitignore` 中忽略；工作目录放在仓库内时，`data/`、`output/` 同样不会入库。
- 所有文件读写都限制在工作目录内：手输的 md 路径越界时直接提示并取消，不会在目录外产生文件。

### 6. 生成效果示例

故事 md：

```markdown
Critics said she liked to **run the company with an iron fist**, and she never **bother to deny** it.
```

默写版（选项 6）：

```markdown
Critics said she liked to **run the company with an iron fist** 1.________________, and she never **bother to deny** 2.______ it.
```

中文默写版（选项 8）：

```markdown
Critics said she liked to **铁腕管理公司** 1.______________, and she never **费心否认** 2.______ it.
```

## Q&A

**Q1：运行时报错提示没有 API Key / 401？**
检查 `DEEPSEEK_API_KEY` 是否已设置且在启动进程的同一终端里生效。改完环境变量后需要重启终端或 Run Configuration。

**Q2：转出来的 PDF 中文是方块或乱码？**
`md_to_pdf` 会按字体栈查找系统中文字体（微软雅黑、宋体等），请确认系统已安装中文字体；也可以在 `infra/pdf.py` 的 `md_to_pdf` 里补充字体栈（`cjk_style_sheet`）中的字体名。

**Q3：打分要花很久吗？会不会重复花钱？**
只对未打分的词条发起请求，已打分的直接跳过。如需整体重打，先选 4 清除分数。打分默认 3 轮随机分组取平均，比单轮更稳，但请求量也约为 3 倍。

**Q4：模型返回的条数和输入对不上怎么办？**
打分与翻译都有容错：会把不合格回答接回对话并要求重发，最多 3 次（`flows/rank.py` / `flows/dictation.py` 中的 `MAX_ATTEMPTS`）；整组请求出错也会重试，仍失败的词条保持未打分，下次运行自动补打，不会污染词条库。

**Q5：故事太长/太短、词语用得太少？**
故事长度和用词规则由 `llm/prompts.py` 的 `story_maker` 控制，可以在里面调整字数范围和"尽量多用词条"的要求；选项 3/5 输入的取词数量决定喂给模型的词条上限，选项 9 则从分数最高的前 x 个词条里按分数概率抽 y 个。

**Q6：默写横线为什么有的长有的短？**
横线长度 = 加粗部分可见字符数（不计空格）× 0.5，最少 4 个下划线，让你大致能看出要默写的表达有多长。想整体调长/调短，改 `flows/dictation.py` 里的 `UNDERLINE_RATIO`。

**Q7：中文默写版用的是哪个模型的翻译？**
同一套 DeepSeek 模型，由 `llm/prompts.py` 中的 `translator` 提示词约束：译文要能反向提示出英文原表达，不扩写成解释；返回条数与输入不一致时会自动要求重发。

**Q8：可以识别手写笔记吗？**
OCR 提示词要求忽略手写内容、只识别印刷文字。手写笔记建议先誊写或用其他方式数字化后再录入。

**Q9：图片一次放太多会被限流吗？**
识别、打分和写故事都有并发控制（`flows/ocr.py` 的 `IMAGE_CONCURRENCY`、`flows/story.py` 的 `STORY_CONCURRENCY`，`flows/rank.py` 的 `MAX_CONCURRENCY`）；单张图片识别失败会自动重试（`flows/ocr.py` 的 `IMAGE_MAX_ATTEMPTS`），仍失败只跳过该图。如果仍遇到接口限流，把这几个值调小即可。

## 开发自检

改完代码跑一遍回归基线，既不需要 API Key，也不需要装 `pdfpecker`：

```powershell
python src/scripts/smoke.py --strict-layers
```

它检查四件事：全部模块能否导入、导入后有没有意外把 `pdfpecker` 拖进来、纯函数与词条库读写的行为是否稳定、模块依赖方向是否严格单向。加 `--strict-layers` 时依赖违规直接判定失败，适合提交前跑；不加则只报告不拦截。

`src/test/` 下的脚本是手动调试用的，会真实调用模型接口，需要先设置 `DEEPSEEK_API_KEY`：

```powershell
python src/test/ai.py           # 模型连通性
python src/test/dsocr.py        # 识别同目录 test.jpg
python src/test/word_jsoner.py  # OCR 文本 → 词条 JSON
```

## 许可

本项目采用 **GNU Affero General Public License v3.0（AGPL-3.0）** 发布，完整条款见仓库根目录的 [LICENSE](../LICENSE) 文件。

Copyright (C) 2026 Mason 朱懿

简单提醒：

- 可以自由使用、修改、分发本项目的代码，但衍生作品需同样以 AGPL-3.0 开源，并保留版权声明。
- AGPL 的关键要求：**即使只通过网络提供服务**（例如部署成在线服务），也必须向使用者提供对应的完整源码。
- 本项目调用的第三方模型 API（DeepSeek 等）及生成内容的合规性，需自行遵守相应服务条款。
