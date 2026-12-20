# 数值分析课程笔记

更新：2026-12-18（全书合稿验收）。当前整理第一至第七章和第九章；第八章按用户确认不讲，保留原课程编号。教材沿已核定的李庆扬编《数值分析》第6版，清华大学出版社。第九章范围依据12月10日、14日原始转写、课件与手写，未系统讲的理论不因教材存在而扩写。

## 文件与入口

| 文件／目录 | 用途 |
|---|---|
| main-color.tex / main-color.pdf | 彩色入口及唯一现行彩色PDF |
| main-print.tex / main-print.pdf | 打印入口及唯一现行打印PDF |
| main.tex | 共用主文件，依次载入ch01—ch07、ch09和考试信息 |
| course-notes.cls、preamble.tex、print-style.tex | 共用字体、环境、记号及A打印布局 |
| chapters/ch01.tex—ch07.tex、ch09.tex | 完整分章源码；不存在ch08.tex是有意安排 |
| figures/ | 五幅既有TikZ图，无外部照片依赖 |
| exam-information.tex | 12月14日全书考试说明与考务更新 |
| build.ps1 | XeLaTeX双版构建脚本 |
| 合稿修复.patch | 本轮工程与文档修改的完整统一差异 |
| 课程大纲与考试信息.md | 当前范围、考试总表与明确标识的历史记录 |
| 第九章核查与材料对照.md、合稿验收.md | 本次三轮核查、要求打钩、编号及交付验收 |
| TODO-summary-final.md、TODO.md | 现行逐条定位与原有历史TODO记录 |
| 第七章核查与材料对照.md | 生成第七章时的历史核查，不作为当前PDF页数依据 |

所有必要共用源码须保留，不能只拿两个入口tex脱离目录编译。build/为可再生临时目录，交付后清理；未制作重复日期版PDF或压缩包。

## 编译

从本工程根目录使用XeLaTeX；TeX Live 2025完整安装可用：

```powershell
.\build.ps1
.\build.ps1 -Edition color
.\build.ps1 -Edition print
# 若编译器未加入PATH，可传本机实际路径：
.\build.ps1 -XeLaTeX 'D:\texlive2025-20250308\texlive\2025\bin\windows\xelatex.exe'
```

默认每个入口编译三遍，创建build目录，所有请求版本都成功并通过日志检查后才更新根目录PDF。检查包括未定义引用、重复标签、缺字、字体替代、横向或纵向溢出、标签未稳定及预期PDF存在性。两份输出依次复制，不构成文件系统原子事务；PDF被查看器占用时应关闭后重试。

不能运行PowerShell脚本时，依次执行以下完整顺序：

```text
xelatex -halt-on-error -interaction=nonstopmode main-color.tex
xelatex -halt-on-error -interaction=nonstopmode main-color.tex
xelatex -halt-on-error -interaction=nonstopmode main-color.tex
xelatex -halt-on-error -interaction=nonstopmode main-print.tex
xelatex -halt-on-error -interaction=nonstopmode main-print.tex
xelatex -halt-on-error -interaction=nonstopmode main-print.tex
```

也可使用latexmk -xelatex自动重跑。以最后一遍日志为准，勿把中间遍待更新目录或引用的提示当作最终结果。不要并发写入同一入口的PDF或辅助文件。

## 依赖、字体与版式

共享类基于ctexbook，UTF-8、A4、11pt、twoside、openany。中文Fandol；西文TeX Gyre Pagella/Heros，数学TeX Gyre Pagella Math。没有硬编码本机字体目录。宏包包括geometry、fontspec、amsmath、amsthm、unicode-math、graphicx、float、booktabs、tabularx、array、enumitem、xcolor、fancyhdr、emptypage、needspace、tcolorbox（most）、hyperref、bookmark、thmtools、cleveref、tikz，TikZ库arrows.meta、positioning。当前没有tikz-cd交换图，也没有算法环境，不强加未使用依赖。

两入口先设置ifprintmode，再输入共同main。彩色语义色沿既有模板：定义蓝、结论绿、例紫、注意橙、考点和重点红、来源灰。
打印沿用户已确认的微分流形A无框布局，字体和正斜体继承本项目彩色版：白底，定义／结论粗体标题和留白，例用标签及斜体；注意／考点0.4pt黑左线、8pt内距及加粗文字；重点加粗，超链接hidelinks。此已确认布局覆盖早期通用“定义／定理黑框”要求。页眉外侧页码、内侧课程或章名，章首页页码在底部。行距1.16、段距1.5pt；内27、外23、上23、下25mm，装订补偿5mm；双面建议长边翻转。

定义独立按节计数；定理／引理／命题／推论共享按节序列；例／注／问题／练习各自独立。公式按节、图表按章。第七章后显式设置chapter为8再载入第九章，不是漏载。编号引用用cleveref，未编号考试模块按标题引用。未使用标签保留作锚点。

## 当前验收与材料边界

本轮两版各三遍编译通过：彩色129页、打印133页。未定义引用、重复标签、缺字、溢出及最终常规Warning均0；打印另有6处原章Underfull hbox提示（第一章5处、第五章1处），新增内容无此提示。日志另各有3条fontspec Info，实际字形及14种字体嵌入正常。

全书680个标签实际目标页核验通过，238组编号连续、两版一致；598个未使用标签保留。彩色129页和打印133页均逐页渲染，与本轮验收前像素一致；打印全书灰度检查通过，另抽查章首页、定理、例题和考点页。尚未实物试印。全部TeX／类文件及原TODO.md共21个受保护文件SHA256不变。

第九章两次课各两段转写接续，但未见对应独立新音频，不能认证逐秒无缺录；第七章12月7日独立转写仍缺。第七章三份补充例题原件现已在4页补充PDF找到，原件缺失不再是现行事实，尚需对入旧章。54处实际TODO全部保留；疑点不随编译通过消失。

## 常见问题

| 情况 | 处理 |
|---|---|
| 找不到ctexbook或宏包 | 安装TeX中文集合及对应包，勿随意删加载行 |
| 找不到字体或出现缺字 | 确认XeLaTeX，安装Fandol及TeX Gyre字体包 |
| 找不到cls或图文件 | 从完整工程根目录编译，保留相对目录 |
| 引用显示问号或目录未更新 | 对同一入口重跑至日志稳定，勿混用两版辅助文件 |
| PDF被占用或看到旧版 | 关闭查看器后编译并打开根目录现行PDF |
| 目录从7跳9 | 第8章不讲，特意保留教材与课堂章号 |
| 定义与定理数字相同 | 它们分别计数，连同中文类型看，不手改编号 |
| 何时删除TODO | 必须有材料依据，不能因编译成功而删除 |
