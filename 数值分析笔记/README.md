# 数值分析课程笔记

2026-12-21 更新第一、九章并复查第二、三章。当前整理第一至第七章和第九章；第八章按用户确认不讲，保留原课程编号。教材沿已核定的李庆扬编《数值分析》第6版，清华大学出版社。第九章范围依据12月10日、14日原始转写、课件与手写，另将课件9-4、9-5中的收敛、稳定性与多步构造列为补充阅读。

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
| 合稿修复.patch | 12 月 18 日合稿时的历史补丁，不包含本次第一章修订 |
| 课程大纲与考试信息.md | 当前范围、考试总表与明确标识的历史记录 |
| 第九章核查与材料对照.md、合稿验收.md | 第九章核查及 12 月 18 日的验收记录 |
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

两入口先设置ifprintmode，再输入共同main。彩色语义色沿既有模板：定义绿、结论蓝、例紫、注意橙、考点和重点红、来源灰。
打印沿用户已确认的微分流形A无框布局，字体和正斜体继承本项目彩色版：白底，定义／结论粗体标题和留白，例用标签及斜体；注意／考点0.4pt黑左线、8pt内距及加粗文字；重点加粗，超链接hidelinks。此已确认布局覆盖早期通用“定义／定理黑框”要求。页眉外侧页码、内侧课程或章名，章首页页码在底部。行距1.16、段距1.5pt；内27、外23、上23、下25mm，装订补偿5mm；双面建议长边翻转。

定义独立按节计数；定理／引理／命题／推论共享按节序列；例／注／问题／练习各自独立。公式按节、图表按章。第七章后显式设置chapter为8再载入第九章，不是漏载。编号引用用cleveref，未编号考试模块按标题引用。未使用标签保留作锚点。

## 当前验收与材料边界

第一章于 2026-12-20 按课件 1-1、1-2 顺序重新整理。第 1.2 节先比较扰动，再区分真值分母与近似分母。第 1.3 节按有效数字、一元至多元函数、加减乘除、综合例题展开。第 1.5 节汇入 12 月 14 日的期末复习要求。其他章节正文保持原样。

第二、三章的习题、复习模块、连续逼近及验收结果见《第二三章修订与验收.md》。

第一章相对误差记号以本次校订为准，其余验收情况见《第一九章修订与四章验收.md》。第六、七章和第四、五章的验收另见各自历史文档。彩色全书158页，黑白全书162页。两版694个标签编号一致。

第一章 4 条待核对项仍保留。9 月 22 日余弦例题中的输入误差限和另一处分母有理化的原式尚缺确切记录。必记公式清单与考核细项按原标记保留，期末复习中已经明确的要求见章末与全书考试信息。

第九章两次课各两段转写接续，但未见对应独立新音频，不能认证逐秒无缺录；第七章12月7日两段转写及三道平台补充例题已对入。现有45处实际TODO，旧验收文档仅反映当时的材料状况。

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

## 第一章相对误差记号校订（2026-12-21）

课件 1-2 的定义为 \(e_r^\ast=e_r(x^\ast)=e(x^\ast)/x\)，其中 \(x\ne0\)。原稿在传播公式中缩写为 \(r_x,r_y,r_i,r_u\)，已改回带自变量的记号。复习表和术语表同步修正。

课件另有以近似值作分母的实用写法。笔记为区分两种分母，用帽号标出实用量及一阶估计，保留 \(\varepsilon_r(x^\ast)\) 表示真值分母下的严格相对误差限。局部推导中的 \(t,\rho\) 仅代指两个辅助比值。

本次检查针对上述记号及相关公式。对照课件嵌入公式，使用 144 组有理数输入复核换分母与四则运算恒等式（跳过结果为零的相对误差），检查彩色、黑白编译及第一章页面。此前验收记录保留原文。
