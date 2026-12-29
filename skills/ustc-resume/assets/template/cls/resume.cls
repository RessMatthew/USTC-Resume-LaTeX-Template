\NeedsTeXFormat{LaTeX2e}[2020/10/01]
\ProvidesClass{cls/resume}[2026/12/29 USTC resume]
\RequirePackage{iftex}
\ifXeTeX\else
  \ClassError{resume}{Please compile with XeLaTeX}{This template uses xeCJK. Choose XeLaTeX in your editor.}
  \expandafter\endinput
\fi
\LoadClass[11pt]{article}
\RequirePackage{sty/ustc-fonts}
\RequirePackage{graphicx}
\RequirePackage[dvipsnames]{xcolor}
\RequirePackage{etoolbox}
\RequirePackage[a4paper,left=0.7in,right=0.7in,top=0.5in,bottom=0.5in,nohead]{geometry}
\RequirePackage{titlesec}
\RequirePackage{enumitem}

\setlength{\parindent}{0pt}
\pagestyle{empty}
\definecolor{mysectioncolor}{HTML}{204D9B}
\setlist{noitemsep}
\setlist[itemize,enumerate]{topsep=0.25em,leftmargin=1.5pc}

\titleformat{\section}
  {\color{mysectioncolor}\Large\sffamily\raggedright}
  {}{0em}{}[\titlerule]
\titlespacing*{\section}{0cm}{*1}{*1}
\titleformat{\subsection}
  {\large\raggedright}
  {}{0em}{}
\titlespacing*{\subsection}{0cm}{*1}{*0.5}

\newcommand{\datedsection}[2]{\section{#1 \hfill #2}}
\newcommand{\datedsubsection}[2]{\subsection{#1 \hfill #2}}
\newcommand{\datedline}[2]{{\par #1 \hfill #2\par}}
\newcommand{\role}[2]{{\par\textit{#1} ~ #2\par}\vspace{0.5ex}}

% The tallest column determines where the first section starts. An empty
% image argument releases that column's width for longer contact details.
\newlength{\resumeContactWidth}
\NewDocumentCommand{\resumeHeader}{O{image/logo.png} O{} +m}{%
  \par\begingroup
  \setlength{\resumeContactWidth}{\linewidth}%
  \ifblank{#1}{}{\addtolength{\resumeContactWidth}{-0.33\linewidth}}%
  \ifblank{#2}{}{\addtolength{\resumeContactWidth}{-0.15\linewidth}}%
  \noindent
  \ifblank{#1}{}{%
    \begin{minipage}[c]{0.33\linewidth}
      \includegraphics[width=0.95\linewidth,height=2.7cm,keepaspectratio]{#1}%
    \end{minipage}%
  }%
  \begin{minipage}[c]{\resumeContactWidth}
    \centering #3\par
  \end{minipage}%
  \ifblank{#2}{}{%
    \begin{minipage}[c]{0.15\linewidth}
      \raggedleft
      \includegraphics[width=0.9\linewidth,height=2.85cm,keepaspectratio]{#2}%
    \end{minipage}%
  }%
  \par\endgroup
}

\newcommand{\name}[1]{%
  {\centering\Huge\sffamily #1\par}\vspace{1ex}%
}
\newcommand{\contactField}[1]{%
  \ifblank{#1}{}{\contactSep #1\def\contactSep{\enspace\textperiodcentered\enspace}}%
}
\newcommand{\contactInfo}[4]{%
  {\centering\sffamily\large
   \def\contactSep{}%
   \contactField{#1}\contactField{#2}\contactField{#3}\contactField{#4}\par}%
}
