# 微分流形课程笔记

中国农业大学2026年秋季，授课教师：刘晓军。已结课，课程范围为现有十章，11月27日以后无新增内容。

## 当前交付与入口

- 黑白终稿：main-print.pdf。A无框版式，标题及正斜体与彩色版一致。
- 彩色电子版：main-color.pdf。
- 验收记录：docs/style-A-final-acceptance.md。
- 彩色入口main-color.tex，黑白入口main-print.tex，共同载入main.tex和preamble.tex；编译main.tex默认彩色。

当前只保留一套彩色/黑白PDF及入口。旧版PDF、压缩包、样张和构建临时文件已依用户要求清理。

## 工程结构

```text
main.tex / main-color.tex / main-print.tex
preamble.tex             共享宏包、定理与计数器、语义颜色
fonts.tex                共享中英及数学字体
print-style.tex          A无框打印样式
chapters/                十章正文
figures/                 14幅矢量PDF图及TikZ源码
codes/                   编译及质量检查脚本
docs/                    验收、术语和材料对照记录
TODO.md                  历史待核对原文
build/                   编译时自动建立，可在交付后清理
```

## 字体和版式

ctexbook、XeLaTeX、A4、11pt、双面装订。中文正文Fandol宋体，英文TeX Gyre Pagella，数学TeX Gyre Pagella Math；横截符号由STIX Two Math补充。英文标题及定理标题沿用TeX Gyre Heros。两版共用字体定义，定义与结论类陈述为正体，例子斜体；中文证明及讲解为正体。

彩色版用语义配色。黑白版为A无框排版：定义/结论白底无框，以文字标题、粗体和留白区分；注意为细黑竖线加文字标签，并留出内距；重点加粗；超链接hidelinks。打印版行距和分页可独立调整，对象编号保持一致，两版页数允许不同。

## 编译

需要TeX Live或MiKTeX的XeLaTeX。字体由TeX发行版提供。主要宏包：ctex、fontspec、unicode-math、amsmath、amsthm、thmtools、geometry、graphicx、booktabs、tabularx、enumitem、xcolor、fancyhdr、needspace、tcolorbox、hyperref、bookmark、cleveref；独立矢量图还需要TikZ等相关库。检查脚本需要Python、PyPDF2、Pillow、pdftotext、pdffonts；渲染需要pdftoppm。

从工程根目录运行（Windows示例）：

```powershell
D:\Anaconda\python.exe codes/build.py --edition all --build-root build/release
D:\Anaconda\python.exe codes/check-notes.py build/release --independent-pagination
D:\Anaconda\python.exe codes/audit-project.py build/release
```

build.py每个版本执行XeLaTeX三遍；每遍启用-no-shell-escape。TEMP/TMP指向工程内build目录，避免构建临时文件写入C盘。只编译打印版可使用--edition print；如要运行双版本检查，应先具有同一build-root下的final-color和final-print。

也可在VS Code中打开工程，分别对main-color.tex、main-print.tex执行XeLaTeX三遍。遇到中断产生的辅助文件错误，应使用新的build-root重新编译。章节文件不是独立入口。若字体缺失，应补齐字体安装，不要自行替换数学字体或修改正文以掩盖错误。

## 核对范围与历史TODO

全部章节共用源码；用户已确认现有材料就是全部材料，作业不再作为收尾事项，补充证明保留且不再追问是否考试。原14处TODO保留作来源及历史追溯，不把它们改写成已核实的老师原话。缺失、遮挡或失真材料的来源说明保留。

136页手写材料逐页复看、188个课件页主题对照、原始课堂记录关键语境核查等记录见docs/closure-review.md及对应CSV；不宣称重新逐字核查了全部录音。本轮已清理旧阶段验收及中断记录，当前验收见style-A-final-acceptance.md。

## 打印和文件位置

建议A4、实际大小/100%、双面长边翻转；打印前按自己的打印机做少量试印。工程位于D盘项目；已识别的本对话C盘临时目录均已迁出。迁移清单保留在docs/temp-migration.json；迁入D盘的临时副本本轮也已清理。应用查看器自行生成的缓存位置不由LaTeX工程控制。
