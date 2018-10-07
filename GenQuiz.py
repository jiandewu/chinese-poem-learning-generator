#!/usr/bin/python
#coding=utf-8
#Filename:GenPoem.py

import os
import time
import codecs, random

def genquiz(wordlist):
	prefix=r'''

\documentclass[12pt]{article}
\usepackage[top=0.7in,bottom=0.7in,left=0.5in,right=0.5in]{geometry}
\usepackage{xeCJK}[2011/05/20 v2.4.1]
\setCJKmainfont{KaiTi}
\defaultfontfeatures{Mapping=tex-text}
\usepackage{fancyhdr}
%\pagestyle{fancy}
\fancyfoot[L]{\today}

\begin{document}
\thispagestyle{empty}
{\fontsize{24pt}{\baselineskip}\selectfont
请写出下列汉字的拼音，或者用下列汉字组词（诗）\\[0.25in]}
{\fontsize{36pt}{\baselineskip}\selectfont
\begin{enumerate}\setlength\itemsep{0.7em}
	'''
	afterfix=r'''
\end{enumerate}}
\end{document}
	'''

	prefix=prefix.decode("utf-8")
	afterfix=afterfix.decode("utf-8")

	quizfile='tmpquiz'
	quiztexfile=quizfile+'.tex'
	
	quiztex=codecs.open(quiztexfile,"w","utf-8-sig")
	quiztex.write(prefix)

	worditems=[]
	random.seed()
	for i in random.sample(range(len(wordlist)),10):
		worditems.append(r'  \item[] %s\underline{\hspace{6in}}'%wordlist[i])
	quiztex.write('\n'.join(worditems))

	quiztex.write(afterfix)

	latex_command="xelatex %s" %(quiztexfile)
	if os.system(latex_command)==0:
		pdfname='quiz'+time.strftime('%Y%m%d%H%M%S')+'.pdf'
		print "Successful generate PDF file, Now copy %s..."%pdfname
		os.system("mv -f "+quizfile+".pdf "+pdfname)
		os.system("rm -f "+quizfile+"*")
	else:
		print "First xelatex Failed!!!"

fin = open("wordstudied.uni",'r')
line=fin.read()
fin.close()
wordlist=eval(line)
removelist=[u'橘',u'浩']
wordlist=list(set(wordlist)-set(removelist))

genquiz(wordlist)
