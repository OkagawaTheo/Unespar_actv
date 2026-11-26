%% ============================================================
%% Classe LaTeX institucional do Curso de Bacharelado em
%% Ciência da Computação da Universidade Estadual do Paraná campus Apucarana.
%%
%% Baseada na classe abnTeX2
%%
%% Desenvolvida para uso em Trabalhos de Conclusão de Curso
%%
%% ============================================================

%% This work may be distributed and/or modified under the
%% conditions of the LaTeX Project Public License, either
%% version 1.3 of this license or (at your option) any later
%% version.

%% The latest version of this license is available at:
%% http://www.latex-project.org/lppl.txt

%% This work has the LPPL maintenance status `maintained'.

%% Current Maintainer:
%% Marcelo Caetano de Cernev Rosa
%% marcelo.cernev@unespar.edu.br
%% mccernev@yahoo.com.br

%% ============================================================
%% Identificação da classe
%% ============================================================

\NeedsTeXFormat{LaTeX2e}

\ProvidesClass{ccunespar}
[2026/07/23 v1.0 Classe institucional do Curso de Bacharelado em Ciência da Computação da UNESPAR]


%% ============================================================
%% Opções da classe
%% ============================================================

% Trabalho de Conclusão de Curso - versão preliminar
\providecommand{\UNESPARListccpreliminar}{false}

\DeclareOption{tccpreliminar}{
	\renewcommand{\UNESPARListccpreliminar}{true}
}


% Trabalho de Conclusão de Curso
\providecommand{\UNESPARListcc}{false}

\DeclareOption{tcc}{
	\renewcommand{\UNESPARListcc}{true}
}

% Qualificação de Mestrado
\providecommand{\UNESPARLisqualificacaoms}{false}

\DeclareOption{qualificacaoms}{
	\renewcommand{\UNESPARLisqualificacaoms}{true}
}


% Dissertação de Mestrado
\providecommand{\UNESPARLisdissertacao}{false}

\DeclareOption{dissertacao}{
	\renewcommand{\UNESPARLisdissertacao}{true}
}

%% ============================================================
%% Configurações herdadas da classe abntex2
%% ============================================================

% Títulos de capítulos em letras maiúsculas
\PassOptionsToClass{chapter=TITLE}{abntex2}


% Idioma adicional para hifenização e citações
\PassOptionsToPackage{english}{babel}


% Repassa demais parâmetros recebidos para abntex2
\DeclareOption*{%
  \PassOptionsToClass{\CurrentOption}{abntex2}%
}


\ProcessOptions\relax


% Carrega a classe base
\LoadClass{abntex2}


%% ============================================================
%% CUSTOMIZAÇÕES DO CURSO DE CIÊNCIA DA COMPUTAÇÃO - UNESPAR
%% ============================================================

%% ============================================================
%% Membros da banca examinadora
%% ============================================================

\providecommand{\imprimirmembrobancadois}{}
\newcommand{\membrobancadois}[1]{\renewcommand{\imprimirmembrobancadois}{#1}
}

\providecommand{\imprimirmembrobancatres}{}
\newcommand{\membrobancatres}[1]{\renewcommand{\imprimirmembrobancatres}{#1}
}

\providecommand{\imprimirmembrobancaquatro}{}
\newcommand{\membrobancaquatro}[1]{\renewcommand{\imprimirmembrobancaquatro}{#1}
}

%% ============================================================
%% Instituições dos membros da banca examinadora
%% ============================================================

\providecommand{\imprimirinstmembrobancadois}{}
\newcommand{\instmembrobancadois}[1]{\renewcommand{\imprimirinstmembrobancadois}{#1}
}

\providecommand{\imprimirinstmembrobancatres}{}
\newcommand{\instmembrobancatres}[1]{\renewcommand{\imprimirinstmembrobancatres}{#1}
}

\providecommand{\imprimirinstmembrobancaquatro}{}
\newcommand{\instmembrobancaquatro}[1]{\renewcommand{\imprimirinstmembrobancaquatro}{#1}
}

%% ============================================================
%% Informações adicionais do documento
%% ============================================================

\providecommand{\imprimirdiadefesa}{}
\newcommand{\diadefesa}[1]{\renewcommand{\imprimirdiadefesa}{#1}
}

\providecommand{\imprimirnivel}{}
\newcommand{\nivel}[1]{\renewcommand{\imprimirnivel}{#1}
}

\providecommand{\imprimircitacaoautor}{}
\newcommand{\citacaoautor}[1]{\renewcommand{\imprimircitacaoautor}{#1}
}

\providecommand{\imprimirpalavraschave}{}
\newcommand{\palavraschave}[1]{\renewcommand{\imprimirpalavraschave}{#1}
}

\providecommand{\imprimirtituloingles}{}
\newcommand{\tituloingles}[1]{\renewcommand{\imprimirtituloingles}{#1}
}

\providecommand{\imprimirpalavraschaveingles}{}
\newcommand{\palavraschaveingles}[1]{\renewcommand{\imprimirpalavraschaveingles}{#1}
}


% ==========================================================
% PARA CAPA, FOLHA DE ROSTO E FOLHA DE APROVAÇÃO
% ==========================================================

\renewcommand{\imprimircapa}{%
% ----------------------------------------------------------
% Define automaticamente o texto institucional conforme o tipo de 
% trabalho
% ----------------------------------------------------------

  \ifthenelse{\equal{\UNESPARListcc}{true}}
  {
    \preambulo{
    Trabalho de Conclusão de Curso apresentado ao curso de Bacharelado em Ciência
    da Computação da Universidade Estadual do Paraná, para obtenção do título de
    Bacharel em Ciência da Computação.
    }
  }{}

  \ifthenelse{\equal{\UNESPARListccpreliminar}{true}}
  {
    \preambulo{
    Versão Preliminar de Trabalho de Conclusão de Curso apresentado ao curso de
    Bacharelado em Ciência da Computação da Universidade Estadual do Paraná para
    obtenção do título de Bacharel em Ciência da Computação.
    }
  }{}

  \ifthenelse{\equal{\UNESPARLisdissertacao}{true}}
  {
    \preambulo{
    Dissertação apresentada ao Programa de Mestrado em Ciência da Computação da
    Universidade Estadual do Paraná para obtenção do título de Mestre em Ciência
    da Computação.
    }
  }{}

  \ifthenelse{\equal{\UNESPARLisqualificacaoms}{true}}
  {
    \preambulo{
    Qualificação apresentada ao Programa de Mestrado em Ciência da Computação da
    Universidade Estadual do Paraná como requisito parcial para obtenção do título
    de Mestre em Ciência da Computação.
    }
  }{}


  \begin{capa}

    % Marca d'água institucional (opcional)
    % Desativada
    %
    % \tikz[remember picture,overlay]
    % \node[opacity=0.3,inner sep=0pt]
    % at (current page.center)
    % {\includegraphics[height=3cm]{logo-unespar.png}};


    \center

    \includegraphics[width=1\textwidth]{Logo-UNESPAR.png}

    \includegraphics[width=1\textwidth]{faixa.png}


    \vspace{1cm}

    {\large
    \expandafter\MakeUppercase{\imprimirautor}
    }

	% ==========================================================
    % Título centralizado utilizando posicionamento absoluto
    % para manter estabilidade independentemente do tamanho do título
    % ==========================================================

    \tikz[remember picture,overlay]
    \node[
      opacity=1,
      inner sep=0pt,
      align=flush center,
      text width=\textwidth
    ]
    at (current page.center)
    {
      {\ABNTEXchapterfont\bfseries\large
      \expandafter\MakeUppercase{\imprimirtitulo}}
    };

	% ----------------------------------------------------------
    % Espaçamento flexível antes das informações finais
	% ----------------------------------------------------------

    \vspace*{\fill}


    \includegraphics[width=1\textwidth]{faixa.png}


    {\ABNTEXchapterfont\bfseries
    \expandafter\MakeUppercase{\imprimirlocal}
    }

    \par

    {\ABNTEXchapterfont\bfseries
    \imprimirdata
    }


    \vspace*{1cm}


  \end{capa}
}



% ==========================================================
% FOLHA DE ROSTO
% ==========================================================

\renewcommand{\folhaderostocontent}{

\begin{center}

    {\large
    \expandafter\MakeUppercase{\imprimirautor}
    }

    \vspace*{\fill}
    \vspace*{\fill}
    \vspace*{\fill}
    \vspace*{\fill}

    {\ABNTEXchapterfont\bfseries\large
    \expandafter\MakeUppercase{\imprimirtitulo}
    }

    \vspace*{\fill}
    \vspace*{\fill}
    \vspace*{\fill}
    \vspace*{\fill}

    \abntex@ifnotempty{\imprimirpreambulo}
    {
      \hspace{.45\textwidth}
      \begin{minipage}{.5\textwidth}
      \SingleSpacing
      \imprimirpreambulo
      \vspace*{0.4cm}

      {\imprimirorientadorRotulo~
      \imprimirorientador\par}

      \abntex@ifnotempty{\imprimircoorientador}
      {
        {\imprimircoorientadorRotulo~
        \imprimircoorientador}
      }
      \end{minipage}
      \vspace*{\fill}
    }


    \vspace*{\fill}


    {\ABNTEXchapterfont\bfseries
    \expandafter\MakeUppercase{\imprimirlocal}
    }

    \par

    {\ABNTEXchapterfont\bfseries
    \imprimirdata
    }


    \vspace*{1cm}


\end{center}

}



% ==========================================================
% FOLHA DE APROVAÇÃO
% ==========================================================

\newcommand{\imprimirfolhadeaprovacao}{%
\begin{folhadeaprovacao}
\begin{center}
{\large
\expandafter\MakeUppercase{\imprimirautor}
}

\vspace*{\fill}
\vspace*{\fill}

{\ABNTEXchapterfont\bfseries\large
\expandafter\MakeUppercase{\imprimirtitulo}
}

\vspace*{\fill}
\vspace*{\fill}
\hspace{.45\textwidth}
\begin{minipage}{.5\textwidth}
\imprimirpreambulo
\end{minipage}
\vspace{0.8cm}
\begin{center}
\textbf{BANCA EXAMINADORA}
\end{center}

\assinatura{
\imprimirorientador\\
\imprimirinstituicao\\
Orientador
}

\ifthenelse{\not\equal{\imprimirmembrobancadois}{}}
{
\assinatura{
\imprimirmembrobancadois\\
\imprimirinstmembrobancadois
}
}{}

\ifthenelse{\not\equal{\imprimirmembrobancatres}{}}
{
\assinatura{
\imprimirmembrobancatres\\
\imprimirinstmembrobancatres
}
}{}

\ifthenelse{\not\equal{\imprimirmembrobancaquatro}{}}
{
\assinatura{
\imprimirmembrobancaquatro\\
\imprimirinstmembrobancaquatro
}
}{}

\vspace{1.5cm}
\begin{center}
\imprimirlocal,\ \imprimirdiadefesa
\end{center}
\end{center}
\end{folhadeaprovacao}
}


% ----------------------------------------------------------
% Resumo
% ----------------------------------------------------------
\renewenvironment{resumo}[1][\resumoname]{%

    \SingleSpacing
		
	\noindent
	\imprimircitacaoautor. {\bfseries\imprimirtitulo}. \pageref*{LastPage} p. 
	\ifthenelse{\equal{\UNESPARListcc}{true}}{Trabalho de Conclus\~{a}o de Curso (Bacharelado em Ci\^{e}ncia da Computa\c{c}\~{a}o)}{}%
	\ifthenelse{\equal{\UNESPARListccpreliminar}{true}}{Trabalho de Conclus\~{a}o de Curso -- Vers\~{a}o Preliminar (Bacharelado em Ci\^{e}ncia da Computa\c{c}\~{a}o)}{}%
	\ifthenelse{\equal{\UNESPARLisdissertacao}{true}}{Disserta\c{c}\~{a}o de Mestrado (Mestrado em Ci\^{e}ncia da Computa\c{c}\~{a}o)}{}%
	\ifthenelse{\equal{\UNESPARLisqualificacaoms}{true}}{Qualifica\c{c}\~{a}o de Mestrado (Mestrado em Ci\^{e}ncia da Computa\c{c}\~{a}o)}{}%
	~-- \unskip\imprimirinstituicao\unskip, \unskip\imprimirlocal\unskip, \imprimirdata.
	\vspace*{1cm}
	
	\PRIVATEbookmarkthis{#1}
	\renewcommand{\abstractnamefont}{\chaptitlefont}
	\renewcommand{\abstractname}{\ABNTEXchapterupperifneeded{#1}}
	\begin{abstract}
		\SingleSpacing
	}{\end{abstract}
	
	\vspace{\onelineskip}
	
	\noindent
	\textbf{Palavras-chave}: \imprimirpalavraschave
	
	\vspace*{\fill}
	\PRIVATEclearpageifneeded
	
}


% ----------------------------------------------------------
% Abstract 
% ----------------------------------------------------------
\newenvironment{Abstract}[1][Abstract]{%
	
    \SingleSpacing
	
	\noindent
	\imprimircitacaoautor. {\bfseries\imprimirtituloingles}. \pageref*{LastPage} p. 
	\ifthenelse{\equal{\UNESPARListcc}{true}}{Final Project (Bachelor of Science in Computer Science)}{}%
	\ifthenelse{\equal{\UNESPARListccpreliminar}{true}}{Final Project -- Draft Version (Bachelor of Science in Computer Science)}{}%
	\ifthenelse{\equal{\UNESPARLisdissertacao}{true}}{Master's Thesis (Master in Science in Computer Science)}{}%
	\ifthenelse{\equal{\UNESPARLisqualificacaoms}{true}}{Qualification (Master in Science in Computer Science)}{}%
	~-- State University of Paran\'a, \unskip\imprimirlocal\unskip, \imprimirdata.
	\vspace*{1cm}
	
	\PRIVATEbookmarkthis{#1}
	\renewcommand{\abstractnamefont}{\chaptitlefont}
	\renewcommand{\abstractname}{\ABNTEXchapterupperifneeded{#1}}
	\begin{abstract}
		\SingleSpacing
		\begin{otherlanguage*}{english}
		}{
		\end{otherlanguage*}
	\end{abstract}
	
	\vspace{\onelineskip}
	
	\noindent
	\textbf{Keywords}: \imprimirpalavraschaveingles
	
	\vspace*{\fill}
	\PRIVATEclearpageifneeded
	
}



% ==========================================================
% PACOTES, CITAÇÕES, LISTAS E AMBIENTES FLUTUANTES
% ==========================================================


% ==========================================================
% PACOTES FUNDAMENTAIS
% ==========================================================

\RequirePackage[utf8]{inputenc}

\RequirePackage{cmap}
% Mapear caracteres especiais no PDF

\RequirePackage{lmodern}
% Fonte Latin Modern

\RequirePackage{lastpage}
% Usado pela ficha catalográfica

\RequirePackage{indentfirst}
% Indenta o primeiro parágrafo após seções

\RequirePackage{color}
% Controle de cores

\RequirePackage{caption}
% Controle das legendas

\RequirePackage{float}
% Controle de ambientes flutuantes

\RequirePackage{chngcntr}
% Controle de contadores

\RequirePackage{newfloat}
% Criação de novos ambientes flutuantes

\RequirePackage{tikz}

\usetikzlibrary{calc,positioning}

\RequirePackage{graphicx}



% ==========================================================
% CITAÇÕES E REFERÊNCIAS
% ==========================================================
% ----------------------------------------------------------
% Sistema bibliográfico baseado no abnTeX2cite
% ----------------------------------------------------------
%
% A opção "recuo=0.8cm" mantém o formato tradicional ABNT
% das referências bibliográficas com recuo francês.
% Essa configuração é utilizada nos TCCs do curso e evita
% alterações manuais no ambiente thebibliography.
%
% Mantido por compatibilidade com Overleaf e ABNT
% ----------------------------------------------------------


\RequirePackage[num, recuo=0.8cm]{abntex2cite}
\citebrackets[]

% ==========================================================
% LISTA DE FIGURAS
% ==========================================================

\makeatletter


% Remove entrada automática da Lista de Figuras no sumário
% e ignora espaçamentos extras gravados no arquivo .lof

\renewcommand{\listoffigures}{%
  \cleardoublepage
  \phantomsection
  \chapter*{\listfigurename}%
  \begingroup
    \let\ABNTEXaddvspace\addvspace
    \renewcommand{\addvspace}[1]{}%
    \@starttoc{lof}%
  \endgroup
  \cleardoublepage
}


\makeatother



% ==========================================================
% LISTA DE TABELAS
% ==========================================================


\makeatletter


% Remove entrada automática da Lista de Tabelas no sumário
% e elimina espaçamentos verticais extras

\renewcommand{\listoftables}{%
  \cleardoublepage
  \phantomsection
  \chapter*{\listtablename}%
  \begingroup
    \renewcommand{\addvspace}[1]{}%
    \@starttoc{lot}%
  \endgroup
  \cleardoublepage
}


\makeatother



% ==========================================================
% AMBIENTE QUADRO
% ==========================================================

% ----------------------------------------------------------
% Nome do ambiente e da lista
% ----------------------------------------------------------
\newcommand{\quadroname}{Quadro}

\newcommand{\listofquadrosname}{LISTA DE QUADROS}


% ----------------------------------------------------------
% Criação do ambiente flutuante quadro
% ----------------------------------------------------------
\newfloat{quadro}{htbp}{loq}[chapter]

\floatname{quadro}{Quadro}


% ----------------------------------------------------------
% Numeração contínua entre capítulos
% ----------------------------------------------------------
\counterwithout{quadro}{chapter}


% ----------------------------------------------------------
% Centralização do conteúdo
% ----------------------------------------------------------
\setfloatadjustment{quadro}{\centering}


% ----------------------------------------------------------
% Estilo da legenda acima do conteúdo
% ----------------------------------------------------------
\floatstyle{plaintop}

\restylefloat{quadro}




% ==========================================================
% LISTA DE QUADROS
% ==========================================================


\newlistof{listofquadros}{loq}{\listofquadrosname}

\newlistentry{quadro}{loq}{0}

% ----------------------------------------------------------
% Formatação dos itens da lista
% ----------------------------------------------------------
\renewcommand{\cftquadroname}{\quadroname\space}

% Inserção do travessão após a numeração

% Ajuste do espaçamento do travessão na Lista de Quadros
% Valores ajustados para compatibilizar visualmente com
% as listas de figuras e tabelas do template.

\renewcommand{\cftquadroaftersnum}{\hspace{0.7em}--\hspace{0.3em}}

% ----------------------------------------------------------
% Remove espaçamentos verticais extras
% ----------------------------------------------------------
\makeatletter


\renewcommand{\listofquadros}{%
  \cleardoublepage
  \phantomsection
  \chapter*{\listofquadrosname}%
  \begingroup
    \renewcommand{\addvspace}[1]{}%
    \@starttoc{loq}%
  \endgroup
  \cleardoublepage
}


\makeatother



% ==========================================================
% PADRONIZAÇÃO DOS NOMES DAS LISTAS
% ==========================================================


\addto\captionsbrazil{%
  \renewcommand{\listfigurename}{LISTA DE FIGURAS}%
  \renewcommand{\listtablename}{LISTA DE TABELAS}%
}



% ==========================================================
% CONFIGURAÇÕES DE LEGENDAS
% ==========================================================

% ----------------------------------------------------------
% Figuras
% ----------------------------------------------------------
\captionsetup[figure]{
    position=top,
    skip=10mm,
    aboveskip=6mm
}


% ----------------------------------------------------------
% Tabelas
% ----------------------------------------------------------
\captionsetup[table]{
    position=top,
    skip=10mm,
    aboveskip=6mm
}


% ----------------------------------------------------------
% Ajuste global para ambientes criados com newfloat
% Necessário principalmente para o ambiente quadro
% ----------------------------------------------------------
\setlength{\abovecaptionskip}{6mm}

\setlength{\belowcaptionskip}{0pt}




% ==========================================================
% CONFIGURAÇÕES FINAIS E COMANDOS AUXILIARES
% ==========================================================


% ==========================================================
% CONFIGURAÇÕES DE CABEÇALHO
% ==========================================================

\makepagestyle{unespar-header}

\makeevenhead{unespar-header}
    {\thepage}
    {}
    {}

\makeoddhead{unespar-header}
    {}
    {}
    {\thepage}



% ==========================================================
% CONFIGURAÇÕES DO PDF FINAL
% ==========================================================

\RequirePackage{hyperref}

\definecolor{blue}{RGB}{41,5,195}

\makeatletter

\hypersetup{
    pdftitle={\@title},
    pdfauthor={\@author},
    pdfsubject={\imprimirpreambulo},
    pdfcreator={LaTeX with abnTeX2},
    pdfkeywords={abnt, latex, abntex, abntex2, trabalho academico},
    colorlinks=true,
    linkcolor=blue,
    citecolor=blue,
    filecolor=magenta,
    urlcolor=blue,
    bookmarksdepth=4,    
}


\makeatother



% ==========================================================
% ESPAÇAMENTOS DE TEXTO
% ==========================================================

% ----------------------------------------------------------
% Recuo dos parágrafos
% ----------------------------------------------------------
\setlength{\parindent}{1.3cm}


% ----------------------------------------------------------
% Espaçamento entre parágrafos
% ----------------------------------------------------------
\setlength{\parskip}{0cm}



% ==========================================================
% CONSTANTES INSTITUCIONAIS
% ==========================================================


\instituicao{
Universidade Estadual do Paraná
}


\local{
Apucarana
}



% ==========================================================
% FONTES DE FIGURAS, QUADROS E TABELAS
% ==========================================================

% ----------------------------------------------------------
% Comandos padronizados para indicação de fonte
% ----------------------------------------------------------
\newcommand{\fontefigura}[1]{%
    \par
    \vspace{4mm}
    \small Fonte: #1
    \par
}


\newcommand{\fontequadro}[1]{%
    \par
    \vspace{4mm}
    \centering
    \small Fonte: #1
    \par
}


\newcommand{\fontetabela}[1]{%
    \par
    \vspace{4mm}
    \centering
    \small Fonte: #1
    \par
}



% ==========================================================
% COMANDO AUXILIAR PARA CÉLULAS DE TABELAS
% ==========================================================


\newcommand{\specialcell}[2][c]{%
  \begin{tabular}[#1]{@{}c@{}}#2\end{tabular}%
}



% ==========================================================
% DEDICATÓRIA
% ==========================================================

\newcommand{\UNESPARdedicatoria}[1]{%
  \if\relax\detokenize{#1}\relax
  \else
    \clearpage
    \thispagestyle{empty}
    \noindent
    \hfill
    \begin{minipage}{0.6\textwidth}
      \raggedleft
      \vspace*{0.88\textheight}
      \textit{#1}
    \end{minipage}
    \clearpage
  \fi
}


% ==========================================================
% EPÍGRAFE
% ==========================================================

\newcommand{\UNESPARepigrafe}[2]{%
  \if\relax\detokenize{#1}\relax
  \else
    \thispagestyle{empty}
    \noindent
    \begin{minipage}[t][\textheight][t]{\textwidth}
      \vspace*{0.85\textheight}
      \hfill
      \begin{minipage}{0.6\textwidth}
        \SingleSpacing
        %\raggedleft
        \textit{#1}\par
        \vspace{1em}
        %\textnormal{#2}
        \hfill\textnormal{(#2)}
      \end{minipage}
    \end{minipage}
    \cleardoublepage
  \fi
}



% ==========================================================
% REFERÊNCIAS
% ==========================================================


\makeatletter

\renewcommand{\bibname}{REFERÊNCIAS}

\makeatother



% ==========================================================
% AJUSTE DO SUMÁRIO
% ==========================================================

% ----------------------------------------------------------
% Largura reservada para numeração dos capítulos
% ----------------------------------------------------------
\setlength{\cftlastnumwidth}{1.0em}


% ----------------------------------------------------------
% Seções
% ----------------------------------------------------------
\setlength{\cftsectionnumwidth}{2.0em}


% ----------------------------------------------------------
% Subseções
% ----------------------------------------------------------
\setlength{\cftsubsectionnumwidth}{3.0em}


% ----------------------------------------------------------
% Subseções quaternárias
% ----------------------------------------------------------
\setlength{\cftsubsubsectionnumwidth}{4.0em}



% ==========================================================
% FORMATAÇÃO DAS DIVISÕES DO TEXTO
% ==========================================================

% ----------------------------------------------------------
% Capítulos
% ----------------------------------------------------------
\renewcommand{\ABNTEXchapterfont}{\bfseries}

\renewcommand{\ABNTEXchapterfontsize}{\large}


% ----------------------------------------------------------
% Seções
% ----------------------------------------------------------
\setsecheadstyle{\bfseries}

\renewcommand{\ABNTEXsectionfontsize}{\large}


% ----------------------------------------------------------
% Subseções
% ----------------------------------------------------------
\setsubsecheadstyle{\itshape}

\renewcommand{\ABNTEXsubsectionfontsize}{\normalsize}


% ----------------------------------------------------------
% Subsubseções
% ----------------------------------------------------------
\setsubsubsecheadstyle{\normalfont}




% ==========================================================
% AJUSTE DO ESPAÇO ENTRE NÚMERO E TÍTULO DO CAPÍTULO
% ==========================================================


\makeatletter


\renewcommand{\printchapternum}{%
  \tocprintchapter
  \setboolean{abntex@innonumchapter}{false}
  \chapnumfont
  \space
  \thechapter
  \hspace{0.3em}%
}


\makeatother



% ==========================================================
% FORMATAÇÃO DOS ITENS DO SUMÁRIO
% ==========================================================


\renewcommand{\cftchapterfont}{\bfseries}


\renewcommand{\cftsectionfont}{\bfseries}


\renewcommand{\cftsubsectionfont}{\itshape}


\renewcommand{\cftsubsubsectionfont}{\normalfont}




% ==========================================================
% AJUSTE DO ESPAÇAMENTO ENTRE NUMERAÇÃO E TÍTULO
% ==========================================================


\setsecnumformat{\csname the#1\endcsname\space}



% ==========================================================
% FIM DAS CUSTOMIZAÇÕES
% ==========================================================