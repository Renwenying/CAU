\NeedsTeXFormat{LaTeX2e}
\ProvidesClass{course-notes}[2026/12/01 Shared mathematics course notes]
\newif\ifNotesChinese
\DeclareOption{chinese}{\NotesChinesetrue}
\ProcessOptions\relax
\ifcsname ifprintmode\endcsname\else
  \expandafter\newif\csname ifprintmode\endcsname
\fi
\LoadClass[UTF8,a4paper,11pt,twoside,openany,fontset=fandol]{ctexbook}

\newcommand{\NotesName}[2]{\ifNotesChinese#1\else#2\fi}
\newcommand{\NotesTitle}{}
\newcommand{\NotesCourseName}{}
\newcommand{\NotesTerm}{}
\newcommand{\NotesTeacher}{}

\usepackage[inner=27mm,outer=23mm,top=23mm,bottom=25mm,bindingoffset=5mm,headheight=15pt]{geometry}
\usepackage{fontspec}
\setmainfont{TeX Gyre Pagella}
\setsansfont{TeX Gyre Heros}
\usepackage{amsmath,amsthm}
\usepackage{unicode-math}
\setmathfont{TeX Gyre Pagella Math}
\usepackage{graphicx,float}
\graphicspath{{figures/}}
\usepackage{booktabs,tabularx,array}
\usepackage{enumitem}
\usepackage{xcolor}
\usepackage{fancyhdr,emptypage,needspace}
\usepackage[most]{tcolorbox}
\usepackage{hyperref}
\usepackage{bookmark}
\usepackage{thmtools}
\usepackage[nameinlink,noabbrev]{cleveref}

% Keep cross-references numeric independent of ctex's heading captions.
\let\p@chapter\@empty
\let\p@section\@empty
\let\p@subsection\@empty
\let\p@subsubsection\@empty

% Keep the document compatible with the standalone XeLaTeX figure PDFs.
\AtBeginDocument{\special{pdf:minorversion 7}}

\definecolor{BookBlue}{HTML}{244A5F}
\definecolor{DefinitionGreen}{HTML}{38624D}
\definecolor{DefinitionWash}{HTML}{F1F7F2}
\definecolor{ResultBlue}{HTML}{2F5B78}
\definecolor{ResultWash}{HTML}{F0F6FA}
\definecolor{ExamplePurple}{HTML}{654C78}
\definecolor{ExampleWash}{HTML}{F6F2F8}
\definecolor{AttentionOrange}{HTML}{87501F}
\definecolor{AttentionWash}{HTML}{FCF4E9}
\definecolor{FocusRed}{HTML}{8E4144}
\definecolor{FocusWash}{HTML}{FBF0EF}
\definecolor{SourceGray}{HTML}{565F66}

\ifprintmode
  \colorlet{NoteAccent}{black}
  \colorlet{NoteSecondary}{black}
  \colorlet{NoteMuted}{black!82}
  \colorlet{NoteDefinition}{black}
  \colorlet{NoteResult}{black}
  \colorlet{NoteExample}{black!78}
  \colorlet{NoteAttention}{black}
  \colorlet{NoteFocus}{black}
  \colorlet{NoteDefinitionBack}{white}
  \colorlet{NoteResultBack}{white}
  \colorlet{NoteExampleBack}{white}
  \colorlet{NoteAttentionBack}{white}
  \colorlet{NoteFocusBack}{white}
  \hypersetup{hidelinks}
\else
  \colorlet{NoteAccent}{BookBlue}
  \colorlet{NoteSecondary}{BookBlue}
  \colorlet{NoteMuted}{SourceGray}
  \colorlet{NoteDefinition}{DefinitionGreen}
  \colorlet{NoteResult}{ResultBlue}
  \colorlet{NoteExample}{ExamplePurple}
  \colorlet{NoteAttention}{AttentionOrange}
  \colorlet{NoteFocus}{FocusRed}
  \colorlet{NoteDefinitionBack}{DefinitionWash}
  \colorlet{NoteResultBack}{ResultWash}
  \colorlet{NoteExampleBack}{ExampleWash}
  \colorlet{NoteAttentionBack}{AttentionWash}
  \colorlet{NoteFocusBack}{FocusWash}
  \hypersetup{colorlinks=true,linkcolor=NoteAccent,urlcolor=NoteDefinition}
\fi
\hypersetup{bookmarksnumbered=true}
\AtBeginDocument{%
  \ifprintmode
    \hypersetup{pdftitle={\NotesTitle},pdfsubject={\NotesCourseName, print edition}}%
  \else
    \hypersetup{pdftitle={\NotesTitle},pdfsubject={\NotesCourseName, color edition}}%
  \fi
}

\ctexset{
  chapter = {name={,},number=\arabic{chapter},aftername=\quad,
    format=\raggedright\sffamily\bfseries\huge\color{NoteAccent},
    beforeskip=0pt,afterskip=17pt},
  section = {format=\raggedright\sffamily\bfseries\Large\color{NoteAccent},
    beforeskip=2.5ex plus .4ex minus .2ex,afterskip=1ex},
  subsection = {format=\raggedright\sffamily\bfseries\large\color{NoteSecondary},
    beforeskip=1.7ex plus .3ex minus .1ex,afterskip=.7ex}
}
\setcounter{tocdepth}{1}
\setlength{\parindent}{2em}
\setlength{\parskip}{3pt plus 1pt minus 1pt}
\setlist{nosep,leftmargin=*,topsep=4pt}
\setlength{\emergencystretch}{2em}
\linespread{1.11}
\raggedbottom
\widowpenalty=10000
\clubpenalty=10000
\displaywidowpenalty=5000

\pagestyle{fancy}
\fancyhf{}
\fancyhead[LE,RO]{\sffamily\small\color{NoteMuted}\NotesCourseName}
\fancyhead[LO,RE]{\sffamily\small\color{NoteMuted}\nouppercase{\leftmark}}
\fancyfoot[LE,RO]{\sffamily\thepage}
\renewcommand{\headrulewidth}{0.35pt}
\fancypagestyle{plain}{
  \fancyhf{}
  \fancyfoot[LE,RO]{\sffamily\thepage}
  \renewcommand{\headrulewidth}{0pt}}
\renewcommand{\chaptermark}[1]{\markboth{\thechapter\enspace #1}{}}
\renewcommand{\proofname}{\NotesName{证明}{Proof}}
\renewcommand{\figurename}{\NotesName{图}{Figure}}

% Different counters may display identical numbers. Their names and link targets
% remain distinct, and amsthm's shared result sequence keeps the result type.
\theoremstyle{definition}
\declaretheoremstyle[
  spaceabove=4pt,spacebelow=4pt,headfont=\sffamily\bfseries\color{NoteDefinition},
  bodyfont=\normalfont,headpunct={.},postheadspace=.6em]{notesdefinition}
\declaretheoremstyle[
  spaceabove=4pt,spacebelow=4pt,headfont=\sffamily\bfseries\color{NoteResult},
  bodyfont=\normalfont,headpunct={.},postheadspace=.6em]{notesresult}
\declaretheoremstyle[
  spaceabove=4pt,spacebelow=4pt,headfont=\sffamily\bfseries\color{NoteExample},
  bodyfont=\normalfont\itshape,headpunct={.},postheadspace=.6em]{notesexample}
\declaretheoremstyle[
  spaceabove=5pt,spacebelow=5pt,headfont=\sffamily\bfseries,
  bodyfont=\normalfont,headpunct={.},postheadspace=.6em]{notesordinary}

\declaretheorem[style=notesdefinition,numberwithin=section,name={\NotesName{定义}{Definition}}]{definition}
\declaretheorem[style=notesresult,numberwithin=section,name={\NotesName{定理}{Theorem}}]{theorem}
\declaretheorem[style=notesresult,sibling=theorem,name={\NotesName{引理}{Lemma}}]{lemma}
\declaretheorem[style=notesresult,sibling=theorem,name={\NotesName{命题}{Proposition}}]{proposition}
\declaretheorem[style=notesresult,sibling=theorem,name={\NotesName{推论}{Corollary}}]{corollary}
\declaretheorem[style=notesexample,numberwithin=section,name={\NotesName{例}{Example}}]{example}
\declaretheorem[style=notesordinary,numberwithin=section,name={\NotesName{注}{Remark}}]{remark}
\declaretheorem[style=notesordinary,numberwithin=section,name={\NotesName{问题}{Problem}}]{problem}
\declaretheorem[style=notesordinary,numberwithin=section,name={\NotesName{练习}{Exercise}}]{exercise}

\numberwithin{equation}{section}
\counterwithin{figure}{chapter}
\counterwithin{table}{chapter}
% Include the section in PDF destinations, even when a counter restarts.
\renewcommand*{\theHdefinition}{\theHsection.\arabic{definition}}
\renewcommand*{\theHtheorem}{\theHsection.\arabic{theorem}}
\renewcommand*{\theHlemma}{\theHtheorem}
\renewcommand*{\theHproposition}{\theHtheorem}
\renewcommand*{\theHcorollary}{\theHtheorem}
\renewcommand*{\theHexample}{\theHsection.\arabic{example}}
\renewcommand*{\theHremark}{\theHsection.\arabic{remark}}
\renewcommand*{\theHproblem}{\theHsection.\arabic{problem}}
\renewcommand*{\theHexercise}{\theHsection.\arabic{exercise}}
\renewcommand*{\theHequation}{\theHsection.\arabic{equation}}
\ifNotesChinese
\crefname{definition}{定义}{定义}
\crefname{theorem}{定理}{定理}
\crefname{lemma}{引理}{引理}
\crefname{proposition}{命题}{命题}
\crefname{corollary}{推论}{推论}
\crefname{example}{例}{例}
\crefname{remark}{注}{注}
\crefname{problem}{问题}{问题}
\crefname{exercise}{练习}{练习}
\crefname{equation}{式}{式}
\crefname{figure}{图}{图}
\crefname{table}{表}{表}
\crefname{section}{节}{节}
\crefname{subsection}{小节}{小节}
\crefname{chapter}{章}{章}
\crefformat{chapter}{第#2#1#3章}
\crefformat{section}{第#2#1#3节}
\crefformat{subsection}{第#2#1#3小节}
\crefformat{equation}{式（#2#1#3）}
\def\crefpairconjunction{和}
\def\crefmiddleconjunction{、}
\def\creflastconjunction{和}
\else
\crefname{definition}{Definition}{Definitions}
\crefname{theorem}{Theorem}{Theorems}
\crefname{lemma}{Lemma}{Lemmas}
\crefname{proposition}{Proposition}{Propositions}
\crefname{corollary}{Corollary}{Corollaries}
\crefname{example}{Example}{Examples}
\crefname{remark}{Remark}{Remarks}
\crefname{problem}{Problem}{Problems}
\crefname{exercise}{Exercise}{Exercises}
\crefname{equation}{Equation}{Equations}
\crefname{figure}{Figure}{Figures}
\crefname{table}{Table}{Tables}
\crefname{section}{Section}{Sections}
\crefname{subsection}{Section}{Sections}
\crefname{chapter}{Chapter}{Chapters}
\fi

\tcbset{
  notebox/.style={enhanced,breakable,sharp corners,
    boxrule=0pt,frame hidden,colback=#1,
    left=8pt,right=8pt,top=3pt,bottom=3pt,before skip=7pt,after skip=7pt}
}
\ifprintmode
  \tcbset{
    mathstatement/.style={borderline={.35pt}{0pt}{black}},
    attentionmarker/.style={borderline west={.7pt}{0pt}{black}}
  }
\else
  \tcbset{mathstatement/.style={},attentionmarker/.style={}}
\fi
\tcolorboxenvironment{definition}{notebox=NoteDefinitionBack,mathstatement}
\tcolorboxenvironment{theorem}{notebox=NoteResultBack,mathstatement}
\tcolorboxenvironment{lemma}{notebox=NoteResultBack,mathstatement}
\tcolorboxenvironment{proposition}{notebox=NoteResultBack,mathstatement}
\tcolorboxenvironment{corollary}{notebox=NoteResultBack,mathstatement}
\tcolorboxenvironment{example}{notebox=NoteExampleBack}
\newtcolorbox{keyidea}[1]{notebox=NoteFocusBack,
  before upper={\noindent\bfseries\color{NoteFocus}#1\par\smallskip\normalfont\color{black}}}
\newtcolorbox{noteattention}{notebox=NoteAttentionBack,attentionmarker,
  before upper={\noindent\bfseries\color{NoteAttention}注意\par\smallskip\normalfont\color{black}}}

\newcommand{\sourcehint}[1]{\par\noindent{\small\color{NoteMuted}#1}\par}
\newcommand{\todo}[1]{\par\noindent{\small\color{NoteFocus}\textbf{TODO}\quad #1}\par}
\newcommand{\R}{\mathbb{R}}

\newcommand{\NotesFrontMatter}[1]{%
  \frontmatter
  \thispagestyle{plain}
  {\noindent\sffamily\bfseries\color{NoteAccent}\large\MakeUppercase{\NotesCourseName}\par}
  \vspace{0.4em}
  {\noindent\bfseries\fontsize{32}{42}\selectfont\NotesTitle\par}
  \vspace{0.5em}
  {\noindent\color{NoteMuted}\NotesTerm\hfill 授课教师\quad\NotesTeacher\par}
  \vspace{0.6em}
  {\noindent\color{NoteAccent}\rule{\linewidth}{0.8pt}\par}
  \vspace{0.9em}

  #1\par
  \begingroup
  \section*{\NotesName{目录}{Contents}}
  \pdfbookmark[0]{\NotesName{目录}{Contents}}{contents}
  \@starttoc{toc}
  \endgroup

  \mainmatter
}
