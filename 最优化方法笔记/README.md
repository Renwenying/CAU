# 最优化方法课程笔记

中国农业大学 2026 年秋季学期，唐明筠老师授课。当前正文包括第一章「基本概念」、第二章「线性规划」、第三章「线性搜索与信赖域方法」、第四章「无约束最优化方法」、第五章「线性与非线性最小二乘问题」、第六章「二次规划」及第七章「约束最优化的理论与方法」。正文沿用中文陈述，术语表给出中英文对照。参考教材为孙文瑜、徐成贤、朱德通、孙海琳编《最优化方法（第三版）》，高等教育出版社，2025 年 1 月。

## 第一章编排与材料

| 节 | 内容与材料 |
|---|---|
| 1.1 最优化问题简介 | 建模、一般形式、问题分类、可行域与最优解。教材第 1–9 页，课件 1-1，9 月 18 日转写，手写第 1–2 页。 |
| 1.2 凸集和凸函数 | 凸集、投影、分离、法卡斯引理、凸性判别、凸规划与水平集。教材第 10–27 页，课件 1-2-1、1-2-2，9 月 22、29 日与 10 月 9 日转写，手写第 2–9 页。 |
| 1.3 最优性条件 | 下降方向、无约束一阶与二阶条件、等式约束和拉格朗日乘子。教材第 27–30 页，课件 1-3，10 月 9、13 日转写，手写第 9–10 页。 |
| 1.4 最优化方法概述 | 迭代格式、评价函数、收敛性和终止准则。教材第 31–34 页，课件 1-4，10 月 13 日转写，手写第 10–11 页。 |
| 1.5–1.6 | 小结、必记公式、易错点、术语表和来源对照。 |

定义按节独立编号，定理、引理、命题和推论共享节内序列。算法、例、注、问题、练习和公式各自按节编号，图和表分别按章编号。正文用 cleveref 生成带类型的交叉引用。

## 第二章编排与材料

| 节 | 内容与材料 |
|---|---|
| 2.1 | 线性规划建模、图解、标准形、顶点与表示定理。课件 2-1，10 月 13 日后半课、10 月 16 日及手写第 12–15 页。 |
| 2.2 | 原始单纯形表、修正单纯形、两阶段法、大 M 法、退化与 Bland 规则。课件 2-2，10 月 20、23 日及手写第 16–24 页。 |
| 2.3 | 写对偶、弱对偶、强对偶、对偶单纯形与选定习题。课件 2-3，10 月 27、30 日手写第 24–31 页。灵敏度分析按课件补读收录。 |
| 2.4–2.6 | 内点法了解部分、复习与来源对照。内点法按考核标准标记为不考。 |

## 第三章编排与材料

| 节 | 内容与材料 |
|---|---|
| 3.1–3.2 | 线性搜索、进退法和三个区间分割法。课件 3-1、3-2、教材 §3.1–3.2、手写第 32–33 页和 11 月 6 日回顾。作为缺课补记。 |
| 3.3–3.4 | 三类插值和精确线性搜索收敛性。课件 3-3、3-4、教材 §3.3–3.4、11 月 6、10 日及手写第 33–37 页。 |
| 3.5–3.7 | 不精确线性搜索、信赖域、柯西点、折线和双折线。课件 3-5、3-7、3-9，教材 §3.5–3.9，11 月 10、13、17 日及手写第 37–43 页。 |
| 3.8–3.9 | 小结、公式、易错点、术语及材料对照。 |

## 样式与文件

第四章对应教材 §§4.1–4.4 及课件 4-1 至 4-4，含习题 1、5、7。课件逐页对照、证明取舍、检验结果和考试要求见 [归档的 requirements-ch04.md](optimization-notes-final.zip)。

第五章对应教材 §5.1、§5.2.1、§§5.3–5.4 中的已讲内容，课件为 5-12、5-34，含第 180 页习题 2 及其 12 月 11 日讲评。三遍核查、编号清单及材料差异见 [归档的 requirements-ch05.md](optimization-notes-final.zip)。

第六章对应教材 §§6.1–6.2 的课堂部分（纸面第 184–192 页）、课件 6 批注第 1–10 页及 12 月 4 日后半段。两道课堂题均完整复算。第 11 页空白；§6.3 有效集方法未讲，不展开。三遍验收及材料差异见 [归档的 requirements-ch06.md](optimization-notes-final.zip)。

第七章对应教材 §§7.1–7.2 的课堂部分（第 199–207 页），课件 7-1、7-2 和 12 月 8、11 日转写。KKT 分类算例、课堂留练、二次罚函数与聚点证明均已收入。复核结果见 [归档的 requirements-ch07.md](optimization-notes-final.zip)。

共用文档类提取自 2026 年 12 月 1 日的微分流形笔记。课程信息、正文和数学记号由各课程提供。模板采用 11pt、A4 双面版心、5 mm 额外装订边，并采用同页课程题头和目录、奇偶页页眉和外侧页码。电子版以低饱和蓝、绿、紫、橙、红和灰区分定义、结论、例、注意、重点和来源。中文用 Fandol，西文正文用 TeX Gyre Pagella，西文标题用 TeX Gyre Heros，数学用 TeX Gyre Pagella Math。黑白版沿用数值分析 A 版的标题、字体、间距和页眉设置，定义和定理类加细黑框，例题保留文字标签与斜体，注意和考点用左侧细线，重点用文字标签与粗体。打印链接采用 hidelinks，背景为白色。两版共用数学正文、对象编号和字体设置。

| 文件或目录 | 用途 |
|---|---|
| main-color.tex、main-print.tex | 两个编译入口，分别设定彩色与打印模式。 |
| course-notes.cls | 共用模板。定义字体、题头与目录、版心、页眉页脚、编号、浅色文本块和打印模式。 |
| main.tex、preamble.tex | 课程信息、语言、章文件、专用数学记号和算法环境。 |
| chapters/ | 第一至七章的正文与复习材料。 |
| print-style.tex | 黑白排版覆盖层。只由黑白编译入口启用。 |
| figures/ | 独立插图的 TikZ 源码和矢量 PDF。第七章插图随章文件以 TikZ 绘制，使用正文的语义颜色。 |
| codes/ | 正文编译和插图重建脚本。 |
| main-color.pdf、main-print.pdf | 位于笔记根目录的两版成品。 |
| TODO.md | 待核事项、记录缺失与材料差异。 |
| [optimization-notes-final.zip](optimization-notes-final.zip) | 12 月 18 日验收快照，含全部源码、双版 PDF、分章核查记录、全书验收表及补丁。核查文件位于压缩包的 optimization-notes/ 目录。 |

## 编译

在笔记根目录运行。需要 XeLaTeX，推荐使用完整的 TeX Live。中文字体用 TeX Live 自带的 Fandol，西文与数学字体用 TeX Gyre Pagella、TeX Gyre Heros 和 TeX Gyre Pagella Math。

主要宏包包括 ctex、geometry、fontspec、amsmath、amsthm、unicode-math、thmtools、hyperref、bookmark、cleveref、xcolor、tcolorbox、TikZ/PGF、graphicx、booktabs、tabularx、array、enumitem、fancyhdr、float、needspace 和 emptypage。独立图还使用 standalone。当前正文使用 TikZ 图，tikz-cd 供需要交换图时按需加载。

Windows PowerShell 自动构建两版。

~~~powershell
.\codes\build-notes.ps1
~~~

脚本自动复编至交叉引用和目录稳定，把两版 PDF 写回本目录。成功后清理工作目录，失败时保留日志。要逐版检查日志，可手动从项目根目录运行下列入口。每个入口先编译两次，日志仍提示重跑时再编译，直到提示消失。

~~~powershell
xelatex -interaction=nonstopmode -halt-on-error -file-line-error main-color.tex
xelatex -interaction=nonstopmode -halt-on-error -file-line-error main-color.tex
xelatex -interaction=nonstopmode -halt-on-error -file-line-error main-print.tex
xelatex -interaction=nonstopmode -halt-on-error -file-line-error main-print.tex
~~~

两入口各自设置 \ifprintmode，再加载同一份 main.tex 和分章源码。已有插图 PDF 随工程交付。修改独立 TikZ 图后，先运行 .\codes\build-figures.ps1，再运行正文构建脚本。正文内嵌 TikZ 图随正文编译。A4 双面打印采用长边翻转。

## 常见问题

| 情况 | 处理 |
|---|---|
| 找不到 ctexbook、tcolorbox 或字体 | 检查 TeX Live 是否装齐上述依赖，确认编辑器使用 XeLaTeX。 |
| 找不到分章或插图 | 在工程根目录编译，并保持 chapters/ 与 figures/ 的相对目录结构。 |
| 首轮出现问号、目录页码未更新 | 对同一入口复编到日志稳定。若仍有问号，检查标签拼写及该章是否已接入 main.tex。 |
| 打印输出出现彩色 | 检查编辑器主文件是否选择 main-print.tex。 |
| PDF 无法覆盖 | 如本机阅读器锁定文件，关闭对应 PDF 后复编。 |
| 要查看未决材料问题 | 见 [TODO.md](TODO.md) 的按章汇总。验收结果与警告统计见[最终工程包内的 acceptance.md](optimization-notes-final.zip)。 |
