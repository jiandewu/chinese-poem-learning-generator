#!/usr/bin/python
#coding=utf-8
#Filename:genpoemv2.py

import os
import time
import codecs, random

def doIndex():
	global index1,otherallwordsdict
	outfile=index1+'.ind'
	infile=index1+'.ori'
	os.rename(outfile,infile )
	ifile=codecs.open(infile, 'r', 'utf-8')
	ofile=codecs.open(outfile,"w","utf-8-sig")
	for line in ifile.readlines():
		# if line.find(r'\indexspace')>-1:
		# 	continue
		ind=line.find(r'\item ')
		if ind>-1:
			if otherallwordsdict.get(line[ind+6],'')=='':
				line=line.replace(line[ind+6],r'\leavevmode\hypertarget{%s}{%s}'%(line[ind+6],line[ind+6]))
			else:
				line=line.replace(line[ind+6],r'\leavevmode\hypertarget{%s}{\textcolor[rgb]{1,0,0}{%s\hspace{-1pt}$^{\ast}$}}'%(line[ind+6],line[ind+6]))
		ofile.write(line)
	ifile.close()
	ofile.close()


def hasword(word):
	# global wordhash,bushouhash,xinhuadict,countshenzi
	global wordhash
	if wordhash.get(word,0):
		return 1

	# # is newword
	# wordhash[word]=1
	# # bushou=bushoudicts.get(word,'')
	# bushou=xinhuadict[word].get('radical','')
	# if xinhuadict[word]['frequence']<=3500:
	# 	wordstudied.append(word)
	# 	countshenzi=countshenzi+1
	# if bushou!='':
	# 	if bushouhash.get(bushou,'')=='':
	# 		bushouhash[bushou]=[word]
	# 	else:
	# 		bushouhash[bushou].insert(0,word)
	# if vocabularydict.get(word,'')!='':
	# 	for voca in vocabularydict[word]:
	# 		if voca not in excludevocaubles:
	# 			if set(list(voca)).issubset(set(wordhash.keys())) and voca not in newwordvocabu:
	# 				newwordvocabu.append(voca)
	return 0

def parseparatheis(line,word,dicts):
	global xinhuadict
	#dicts={'pinyin':'','explain':'','otherword':''}
	#dicts={}
	if line[0]=='y':
		dicts['pinyin']=line[2:]
	elif line[0]=='e':
		dicts['explain']=line[2:]
	elif line[0]=='o':
		dicts['otherword']='1'
	elif line[0]=='d':
		ind=line.find('<')
		while ind>-1:
			ind2=line.find('>',ind)
			tmppair=line[ind+1:ind2]
			ind3=tmppair.find(':')
			meanind=int(tmppair[0:ind3])
			# ind3=tmppair.find('[',ind3)
			# ind4=tmppair.find(']',ind3)
			meansub=eval(tmppair[ind3+1:])
			if meansub==[]:
				xinhuadict[word]['mean'].pop(meanind)
				xinhuadict[word]['phonetic'].pop(meanind)
			else:
				meansub.sort(reverse=True)
				for i in meansub:
					xinhuadict[word]['mean'][meanind].pop(i)
			ind=line.find('<',ind2)
	return dicts

def doNewWords(word,dicts):
	global newwords,newwordsdict,newwordsdictkeys,newwordsbushou,xinhuadict,bushouhash,countshenzi,otherallwordsdict

	if dicts.get('otherword','')!='':
		dicts['otherword']=''
		if otherallwordsdict.get(word,'')=='':
			otherallwordsdict[word]=word
		if otherwordsdict.get(word,'')=='':
			if dicts.get('pinyin','')=='':
				fword=r"\grid{%s}"%(word)
			else:
				fword=r"\grid{\xpinyin{%s}{%s}}"%(word,dicts['pinyin'])
			otherwords.append(fword)
			otherwordsdict[word]=word
			otherallwordsdictkeys.append(word)
	elif otherwordsdict.get(word,'')=='':
		wordhash[word]=1
		# bushou=bushoudicts.get(word,'')
		bushou=xinhuadict[word].get('radical','')
		if xinhuadict[word]['frequence']<=3500:
			wordstudied.append(word)
			countshenzi=countshenzi+1
			if otherallwordsdict.get(word,'')!='':
				del otherallwordsdict[word]
		if bushou!='':
			if bushouhash.get(bushou,'')=='':
				bushouhash[bushou]=[word]
			else:
				bushouhash[bushou].insert(0,word)
		if vocabularydict.get(word,'')!='':
			for voca in vocabularydict[word]:
				if voca not in excludevocaubles:
					if set(list(voca)).issubset(set(wordhash.keys())) and voca not in newwordvocabu:
						newwordvocabu.append(voca)


		# if bushoudicts[word] not in newwordsbushou:
			# newwordsbushou.append(bushoudicts[word])
		if xinhuadict[word]['radical'] not in newwordsbushou:
			newwordsbushou.append(xinhuadict[word]['radical'])
		if xinhuadict[word]['frequence']==3500:
		# if fre2500words.get(word,'')!='':
			fword=r"\textcolor[rgb]{%s,%s,%s}{%s}"%(fontsizedicts['fre2500words'][0],fontsizedicts['fre2500words'][1],fontsizedicts['fre2500words'][2],word)
		elif xinhuadict[word]['frequence']>3500:
		# elif fre1000words.get(word,'')=='':
			fword=r"\textcolor[rgb]{%s,%s,%s}{%s}"%(fontsizedicts['unfre2500words'][0],fontsizedicts['unfre2500words'][1],fontsizedicts['unfre2500words'][2],word)
		else:
			fword=word
		# if dicts.get('pinyin','')!='':
		# 	fword=r"\xpinyin{%s}{%s}"%(fword,dicts['pinyin'])
		newwords.append(fword)
		newwordsdictkeys.append(word)
		newwordsdict[word]=fword

def doTitle(line):
	global fontsizedicts,newwords,countgushi
	bodyfile=''
	title=''
	ind=0
	dicts={}
	curword=''
	while ind<len(line):
		if line[ind]=='{':
			ind2=line.find('}',ind)
			dicts=parseparatheis(line[ind+1:ind2],curword,dicts)
			ind=ind2
			if dicts.get('explain','')!='':
				bodyfile=bodyfile+r"\footnote{%s}"%dicts['explain']
				dicts['explain']=''
		elif line[ind] in [u"（",u"《",u"·"]:
			title=title+line[ind]
			bodyfile=bodyfile+r"%s "%line[ind]
		elif line[ind] in [u"）",u"》"]:
			title=title+line[ind]
			bodyfile=bodyfile+r"%s"%line[ind]
		else:
			curword=line[ind]
			learnedword=hasword(line[ind])
			if learnedword==0:
				doNewWords(line[ind],dicts)
			title=title+line[ind]
			refword=r'\hyperlink{%s}{%s}'%(line[ind],line[ind])
			# refword=line[ind]
			if dicts.get('pinyin','')!='':
				bodyfile=bodyfile+r"\xpinyin{%s}{%s}"%(refword,dicts['pinyin'])
				dicts['pinyin']=''
			elif learnedword==0:
				bodyfile=bodyfile+r'\xpinyin*{%s}'%(refword)
			else:
				bodyfile=bodyfile+refword
			bodyfile=bodyfile+r"\index{%s}{%s}"%(index1,line[ind])
		ind=ind+1
	# prebody=r"\begin{center}"+"\n"+r"\phantomsection\addcontentsline{toc}{section}{%s. %s}\section*{{\fontsize{%dpt}{\baselineskip}\selectfont\enablepinyin"%(countgushi,title,fontsizedicts['title'])+"\n"
	prebody=r"\begin{center}"+"\n"+r"\phantomsection\addcontentsline{toc}{section}{%s. %s}\section*{{\fontsize{%dpt}{\baselineskip}\selectfont"%(countgushi,title,fontsizedicts['title'])+"\n"
	bodyfile=prebody+bodyfile+"}}\\sectionmark{%s}\n"%title
	countgushi=countgushi+1
	return bodyfile

def doChaodai(line):
	global fontsizedicts
	# bodyfile=r"\subsection*{{\fontsize{%dpt}{\baselineskip}\selectfont\enablepinyin"%fontsizedicts['author']+'\n'
	bodyfile=r"\subsection*{{\fontsize{%dpt}{\baselineskip}\selectfont"%fontsizedicts['author']+'\n'
	ind=0
	dicts={}
	curword=''
	while ind<len(line):
		if line[ind]=='{':
			ind2=line.find('}',ind)
			dicts=parseparatheis(line[ind+1:ind2],curword,dicts)
			ind=ind2
			if dicts.get('explain','')!='':
				temp=bodyfile.rfind(r'\enspace ')
				if temp==len(bodyfile)-len(r'\enspace '):
					bodyfile=bodyfile[0:temp]+r"\footnote{%s}"%dicts['explain']+r'\enspace '
				else:
					bodyfile=bodyfile+r"\footnote{%s}"%dicts['explain']
				dicts['explain']=''
		else:
			curword=line[ind]
			if dicts.get('pinyin','')!='':
				bodyfile=bodyfile+r"\xpinyin{%s}{%s}"%(line[ind],dicts['pinyin'])
				dicts['pinyin']=''
			else:
				bodyfile=bodyfile+r"%s"%line[ind]
		ind=ind+1
	return bodyfile+r"\quad "

def doAuthor(line):
	global index2,newwords
	bodyfile=''
	ind=0
	dicts={}
	author=''
	curword=''
	while ind<len(line):
		if line[ind]=='{':
			ind2=line.find('}',ind)
			dicts=parseparatheis(line[ind+1:ind2],curword,dicts)
			ind=ind2
			if dicts.get('explain','')!='':
				temp=bodyfile.rfind(r'\enspace ')
				if temp==len(bodyfile)-len(r'\enspace '):
					bodyfile=bodyfile[0:temp]+r"\footnote{%s}"%dicts['explain']+r'\enspace '
				else:
					bodyfile=bodyfile+r"\footnote{%s}"%dicts['explain']
				dicts['explain']=''
		else:
			curword=line[ind]
			learnedword=hasword(line[ind])
			if learnedword==0:
				doNewWords(line[ind],dicts)
			refword=r'\hyperlink{%s}{%s}'%(line[ind],line[ind])
			# refword=line[ind]
			if dicts.get('pinyin','')!='':
				bodyfile=bodyfile+r"\xpinyin{%s}{%s}"%(refword,dicts['pinyin'])
				dicts['pinyin']=''
			elif learnedword==0:
				bodyfile=bodyfile+r'\xpinyin*{%s}'%(refword)
			else:
				bodyfile=bodyfile+refword
			author=author+line[ind]
		ind=ind+1
	bodyfile=bodyfile+r"\index{%s}{%s}"%(index2,author)+"}}\n"
	return bodyfile

def doText(line,firstline=0):
	global index1,newwords
	bodyfile=''
	ind=0
	dicts={}
	curword=''
	haspinyin=0
	while ind<len(line):
		if line[ind]=='{':
			ind2=line.find('}',ind)
			dicts=parseparatheis(line[ind+1:ind2],curword,dicts)
			ind=ind2
			if dicts.get('explain','')!='':
				tmpi=bodyfile.rfind('\makebox[0.30em][l]{}')
				bodyfile=bodyfile[0:tmpi]
				bodyfile=bodyfile+r"\footnote{%s}\makebox[0.10em][l]{}"%dicts['explain']
				dicts['explain']=''
		elif line[ind] in [u'，',u'。',u'？']:
			tmpi=bodyfile.rfind('em][l]{}')
			if bodyfile[tmpi-4:tmpi]=='0.30':
				bodyfile=bodyfile[0:tmpi-4]+'0.00'+bodyfile[tmpi:]
				bodyfile=bodyfile+r'\makebox[0.70em][l]{%s}'%line[ind]
			else:
				bodyfile=bodyfile[0:tmpi-13]
				bodyfile=bodyfile+r'\makebox[0.50em][l]{%s}'%line[ind]
		else:
			curword=line[ind]
			learnedword=hasword(line[ind])
			if learnedword==0:
				doNewWords(line[ind],dicts)
			refword=r'\hyperlink{%s}{%s}'%(line[ind],line[ind])
			# refword=line[ind]
			if dicts.get('pinyin','')!='':
				bodyfile=bodyfile+r'\makebox[1.00em][l]{\xpinyin{%s}{%s}'%(refword,dicts['pinyin'])
				dicts['pinyin']=''
				haspinyin=1
			elif learnedword==0:
				bodyfile=bodyfile+r'\makebox[1.00em][l]{\xpinyin*{%s}'%(refword)
				haspinyin=1
			else:
				bodyfile=bodyfile+r'\makebox[1.00em][l]{%s'%refword
			bodyfile=bodyfile+r"\index{%s}{%s}}\makebox[0.30em][l]{}"%(index1,line[ind])
		ind=ind+1
	if haspinyin==0:
		#ind=bodyfile.rfind(r"\\")
		#if ind>-1:
		#bodyfile=bodyfile[:ind+1]+r"[0.3em]"+bodyfile[ind+1:]
		if firstline==0:
			bodyfile=r"[0.3em]"+bodyfile
	return bodyfile+r"\\"

def doothertext(line):
	ind=0
	reline=''
	dicts={}
	chars=['1','2','e','m','[',']',u"\\",u"，",u"。",u"　",u"（",u"《",u"·"]
	hasyin=''
	while ind<len(line):
		if line[ind]=='{':
			ind2=line.find('}',ind)
			dicts=parseparatheis(line[ind+1:ind2],line[ind],dicts)
			ind=ind2
			if dicts.get('explain','')!='':
				reline=reline+r"\footnote{%s}"%dicts['explain']
				dicts['explain']=''
		elif dicts.get('pinyin','')!='':
			reline=reline+r'\xpinyin{%s}{%s}'%(line[ind],dicts['pinyin'])
			dicts['pinyin']=''
			hasyin=hasyin+line[ind]
		elif line[ind] in chars or hasword(line[ind])!=0 or hasyin.find(line[ind])!=-1:
			reline=reline+line[ind]
		else:
			reline=reline+r'\xpinyin*{%s}'%(line[ind])
			hasyin=hasyin+line[ind]
		ind=ind+1
	return reline

def writebodyfile():
	global wordhash,bodyfile,fontsizedicts,textlist,newwords,newwordsdict,newwordsdictkeys,otherwords,otherwordsdict,otherallwordsdictkeys,newwordsbushou,explainlist,target,newwordvocabu,excludevocaubles
	# bodyfile=bodyfile+r"{\fontsize{%dpt}{\baselineskip}\selectfont\enablepinyin"%fontsizedicts['text']+'\n'
	bodyfile=bodyfile+r"{\fontsize{%dpt}{\baselineskip}\selectfont"%fontsizedicts['text']+'\n'
	bodyfile=bodyfile+'\n'.join(textlist)
	bodyfile=bodyfile+r"}\end{center}"+"\n"
	if len(newwordsdict)!=0:
		s1=u"【生字】"
		# str1="\\clearpage\n"+r"\item \textbf{%s}\\ \begin{itemize}\setlength{\itemindent}{%scm}"%(s1,fontsizedicts['bushoindent'])+'\n'
		str1="\n"+r"\item \textbf{%s}\\ \begin{itemize}\setlength\itemsep{0.5em}\setlength{\itemindent}{%scm}"%(s1,fontsizedicts['bushoindent'])+'\n'
		temp=[]
		hasnewword=0
		for word in newwordsdictkeys:
			if xinhuadict.get(word,'')=='':
				continue
			worddetail=xinhuadict[word]
			hasnewword=1

			if newwordsdict[word].find(r"\textcolor[rgb]{%s,%s,%s}"%tuple(fontsizedicts['unfre2500words']))==-1:
				str2=r"\grid{%s}"%newwordsdict[word]
			else:
				str2=r"\grid{%s}$^{\ast}$"%newwordsdict[word]
			
			strtmp=r"\item \parbox[c][40pt][c]{0.12\textwidth}{\fontsize{42pt}{\baselineskip}\selectfont\disablepinyin  %s}"%str2+'\n'
			t1=u"部首"
			t2=u"笔顺"
			t3=''
			# for i in worddetail['phonetic']:
				# t3=t3+r"\pinyin{%s} \quad "%i
			if worddetail['complex']!='':
				t4=u"繁体: "+worddetail['complex']+'\\quad'
			else:
				t4=''
			if bushouname.get(worddetail['radical']):
				t5=worddetail['radical']+u'〔'+'\\ '.join(bushouname[worddetail['radical']][0:2])+u'〕'
			else:
				t5=worddetail['radical']
			strtmp=strtmp+r"\parbox[c][40pt][c]{0.8\textwidth}{\fontsize{12pt}{\baselineskip}\selectfont\disablepinyin %s %s %s: %s \\[6pt] %s: %s }"%(t3,t4,t1,t5,t2,worddetail['strokeorder'])
			strtmp=strtmp+r"\begin{itemize}\setlength{\itemindent}{-36pt}{\fontsize{12pt}{\baselineskip}\selectfont\disablepinyin"+'\n'
			for i in range(min(len(worddetail['phonetic']),len(worddetail['mean']))):
				t1=r"\item \makebox[36pt][c]{\pinyin{%s}}"%worddetail['phonetic'][i]+'\n'
				if len(worddetail['mean'][i])>1:
					t2=r"\vspace{-14pt}\begin{enumerate}"+'\n'+r"\item "
					# t2=t2+"\n\\item ".join(worddetail['mean'][i][0:2])+r"\end{enumerate}"+'\n'
					t2=t2+"\n\\item ".join(worddetail['mean'][i])+r"\end{enumerate}"+'\n'
				else:
					t2=worddetail['mean'][i][0]+'\n'
				strtmp=strtmp+t1+t2
			if len(worddetail['refwords'])>0:
				tmpstrw=''
				for tmpw in worddetail['refwords']:
					if wordhash.get(tmpw):
						tmpstrw+=r'\ %s'%tmpw
					else:
						tmpstrw+=r'\ \underline{%s}'%tmpw
				# strtmp=strtmp+u"\\item 相关字:"+'\\ '.join(worddetail['refwords'])+'\n'
				strtmp=strtmp+u"\\item 相关字:"+tmpstrw+'\n'
			if len(bushouhash[worddetail['radical']])>1:
				tmplist=bushouhash[worddetail['radical']][:]
				tmplist.remove(word)
				strtmp=strtmp+u"\\item 同部首:"+'\\ '.join(tmplist)+'\n'
			if len(worddetail['chi2eng'])>0:
				strtmp=strtmp+u"\\item 汉译英:\\ "+', '.join(worddetail['chi2eng'])+'\n'
			strtmp=strtmp+r"}\end{itemize}"
			temp.append(strtmp)
		str1=str1+'\n'.join(temp)+r'\end{itemize}'+'\n'
		if hasnewword==1:
			# explainlist.append(str1)
			explainlist.insert(0,str1)
	
	if len(otherwords)!=0:
		s1=u"【其他生字】"
		str1="\n"+r"\item \textbf{%s}\\[24pt]"%(s1)+'\n'
		strlines=[]
		wpl=9
		for i in range(0,(len(otherwords)-1)/wpl+1):
			if i==(len(otherwords)-1)/wpl:
				strtemp1='\\hspace{-2.7pt}'.join(otherwords[i*wpl:])
			else:
				strtemp1='\\hspace{-2.7pt}'.join(otherwords[i*wpl:i*wpl+wpl])
			strtemp=r"{\fontsize{42pt}{\baselineskip}\selectfont\enablepinyin"
			strtemp=strtemp+strtemp1+r"}"
			strlines.append(strtemp)
	
		str1=str1+"\\\\[24pt]\n".join(strlines)
		# explainlist.append(str1)
		explainlist.insert(1,str1)
	
	# if len(newwordvocabu)!=0:
	# 	# newwordvocabu=list(set(newwordvocabu)-set(excludevocaubles))
	# 	s1=u"【词组】"
	# 	str1=r"\item \textbf{%s}\\[%scm]"%(s1,fontsizedicts['shenzivspace']/2)+'\n'
	# 	str1=str1+r'\ '.join(newwordvocabu)+'\n'
	# 	explainlist.append(str1)
	if len(explainlist)!=0:
		bodyfile=bodyfile+r'\begin{flushleft}{\fontsize{%dpt}{\baselineskip}\selectfont\disablepinyin\begin{itemize}'%fontsizedicts['explain']
		bodyfile=bodyfile+'\n'.join(explainlist)
		bodyfile=bodyfile+r'\end{itemize}}\end{flushleft}'+'\n'
	target.write(bodyfile+r"\cleardoublepage"+"\n\n")
	explainlist=[]
	textlist=[]
	bodyfile=''
	newwords=[]
	newwordsdict={}
	newwordsdictkeys=[]
	newwordsbushou=[]
	newwordvocabu=[]
	otherwords=[]
	otherwordsdict={}
	otherallwordsdictkeys=[]

def deletewordexp():
	global xinhuadict
	ifile=open('delwordexp.txt','r')
	for line in ifile.readlines():
		line=line.decode("utf-8")
		line=line.strip()
		#line=line.replace(" ","")	#去掉每行头尾空白 
		if len(line)>0 and line[0]!='#':
			word=line[0]
			ind=line.find('<')
			while ind>-1:
				ind2=line.find('>',ind)
				tmppair=line[ind+1:ind2]
				ind3=tmppair.find(':')
				meanind=int(tmppair[0:ind3])
				meansub=eval(tmppair[ind3+1:])
				if meansub==[]:
					xinhuadict[word]['mean'].pop(meanind)
					xinhuadict[word]['phonetic'].pop(meanind)
				else:
					meansub.sort(reverse=True)
					for i in meansub:
						xinhuadict[word]['mean'][meanind].pop(i)
				ind=line.find('<',ind2)
	ifile.close()

# bushoudicts={}
# bushoufilename='bushoulist.txt'
# bushoufile=open(bushoufilename,'r')
# for line in bushoufile.readlines():
# 	line=line.decode("utf-8")
# 	line=line.strip()
# 	line=line.replace(" ","")	#去掉每行头尾空白  
# 	if len(line)>2:
# 		for i in range(2,len(line)):
# 			bushoudicts['%s'%line[i]]=line[0]
# bushoufile.close()

vocabularydict={}
vocabularyfilename='frevocabulary.txt'
vocabularyfile=open(vocabularyfilename,'r')
vocabulist=[]
for line in vocabularyfile.readlines():
	line=line.decode("utf-8")
	line=line.strip()
	#line=line.replace(" ","")	#去掉每行头尾空白 
	if len(line)>0 and line[0]!='#':
		vocabulist.extend(line.split(' '))
vocabularyfile.close()
for vocabu in vocabulist:
	vocabu=vocabu.strip()
	vocabu=vocabu.replace(" ","")	#去掉每行头尾空白 
	if len(vocabu)>0:
		for word in vocabu:
			if vocabularydict.get(word,'')=='':
				vocabularydict[word]=[vocabu]
			else:
				vocabularydict[word].append(vocabu)

bushouname={}
ifile=open('bushouname.txt','r')
for line in ifile.readlines():
	line=line.decode("utf-8")
	line=line.strip()
	#line=line.replace(" ","")	#去掉每行头尾空白 
	if len(line)>0 and line[0]!='#':
		tmplist=line.split()
		bushouname[tmplist[0]]=[tmplist[1]]
		if len(tmplist)==4:
			bushouname[tmplist[0]].extend(tmplist[2:3])
		elif len(tmplist)==3:
			bushouname[tmplist[0]].extend(['',tmplist[2]])
		else:
			bushouname[tmplist[0]].extend(['',''])
ifile.close()

xinhuafiledict = open("./xinhuadicts/xinhuadictupdate.uni",'r')
line=xinhuafiledict.read()
xinhuadict=eval(line)
xinhuafiledict.close()
deletewordexp()

countgushi=1
countshenzi=0
countallshenzi=0
inputfile='gushiv2.txt'
# poemfile=open(inputfile,'r')
poemfile=codecs.open(inputfile, 'r', 'utf-8')

filename='temp'
texfile=filename+'.tex'
target=codecs.open(texfile,"w","utf-8-sig")
#target=open(texfile,'w')
index1='words'
index2='authors'
fontsizedicts={'title':32,'author':28,'text':28,'explain':16,'shenzi':42,'numpline':6,'shenzivspace':0.8,'fre2500words':[0.50,0.00,0.25],'unfre2500words':[1.00,0.00,0.00],'bushoindent':-0.88}
excludevocaubles=[u'堂堂',u'度日',u'常州',u'月度',u'莫大',u'四外',u'台独',u'台中',u'台州',u'烟台',u'银南',u'南阳',u'民进',u'新民',u'锦西',u'锦州',u'盘锦',u'广元',u'日元',u'色情',u'鹤壁',u'广州',u'之际',u'侧记',u'各有',u'同人',u'下同']

headfile=r'''
\documentclass[12pt,twoside]{article}
\usepackage[top=0.7in,bottom=0.7in,left=1.0in,right=0.5in]{geometry}
\usepackage{multind}
\makeindex{%s}
\makeindex{%s}
\usepackage{xeCJK}[2011/05/20 v2.4.1]
\setCJKmainfont{KaiTi}
\defaultfontfeatures{Mapping=tex-text}
\usepackage{color}
\usepackage{xpinyin}
\xpinyinsetup{footnote=false,multiple={\color{blue}},vsep={0.95em}}
\setpinyin{尽}{jin4}
\usepackage[hidelinks]{hyperref}
\usepackage[toc]{multitoc}
\renewcommand*{\multicolumntoc}{2}
\setlength{\columnseprule}{1pt}
\renewcommand{\contentsname}{目录}
\usepackage[perpage]{footmisc}
\renewcommand{\thefootnote}{\footnotesize\arabic{footnote}}
\renewcommand{\labelitemiii}{$\diamond$}
\usepackage{fancyhdr}
\pagestyle{fancy}
\renewcommand{\sectionmark}[1]{\markright{#1}}
\fancyhf{}
\fancyhead[LE,RO]{\rightmark}
\fancyfoot[LE,RO]{\thepage}
\linespread{0.9}

\usepackage{tikz}
\newcommand\gridraiseamount{0.12em}
\newcommand\grid[1]{
\begin{tikzpicture}[baseline=(char.base)]
  \path[use as bounding box]
    (0,0) rectangle (1em,1em);
  \draw[help lines,step=0.5em]
    (0,0) grid (1em,1em);
  \draw[help lines,dashed]
    (0,0) -- (1em,1em)  (0,1em) -- (1em,0);
  \node[inner sep=0pt,anchor=base west]
    (char) at (0em,\gridraiseamount) {#1};
\end{tikzpicture}}

\begin{document}
\setcounter{page}{1}
\pagenumbering{roman}
\phantomsection
\tableofcontents
\cleardoublepage
\setcounter{page}{1}
\pagenumbering{arabic}

'''%(index1,index2)
headfile=headfile.decode("utf-8")

target.write(headfile)

startpoem=0
bodyfile=''
explainlist=[]
textlist=[]
wordhash={}
wordstudied=[]
bushouhash={}
newwords=[]
newwordsdict={}
newwordsdictkeys=[]
newwordsbushou=[]
newwordvocabu=[]
otherwords=[]
otherwordsdict={}
otherallwordsdict={}
otherallwordsdictkeys=[]
for line in poemfile.readlines():
	# line=line.decode("utf-8")
	line=line.strip()
	line=line.replace(" ","")	#去掉每行头尾空白  
	if not len(line):			#判断是否是空行
		if startpoem!=0:
			writebodyfile()
			startpoem=0
	else:
		if line[0] in ['[']:
			ind=line.find(':')
			s1=u"【"
			s2=u"】"
			if line[1]=='p':
				str1=r'\clearpage\item \textbf{%s}\\[%scm]{\fontsize{18pt}{\baselineskip}\selectfont%s}'%(s1+line[2:ind]+s2,fontsizedicts['shenzivspace']/2,doothertext(line[ind+1:-1]))
			else:
				str1=r'\item \textbf{%s}\\[%scm]{\fontsize{18pt}{\baselineskip}\selectfont%s}'%(s1+line[1:ind]+s2,fontsizedicts['shenzivspace']/2,doothertext(line[ind+1:-1]))
			#str1=str1.decode("utf-8")
			explainlist.append('\n'+str1)
		elif line[0]=='#':
			continue
		else:
			startpoem=startpoem+1
			if startpoem==1:
				bodyfile=bodyfile+doTitle(line)
			elif startpoem==2:
				bodyfile=bodyfile+doChaodai(line)
			elif startpoem==3:
				bodyfile=bodyfile+doAuthor(line)
			elif startpoem==4:
				textlist.append(doText(line,1))	
			else:
				textlist.append(doText(line))
else:
	if startpoem!=0:
		writebodyfile()
		startpoem=0
	

endfile=r'''

\phantomsection
\printindex{%s}{作者索引}
\cleardoublepage
\enablepinyin
\phantomsection
\printindex{%s}{\disablepinyin生字索引(%s/%s)}
\end{document}
'''%(index2,index1,countshenzi,countshenzi+len(otherallwordsdict))
endfile=endfile.decode("utf-8")
target.write(endfile)

target.close()
poemfile.close()

wordstudiedfile="wordstudied.uni"
fp=codecs.open(wordstudiedfile,"w","utf-8-sig")
fp.write(repr(wordstudied)) #写入数据
fp.close() #关闭文件

latex_command="xelatex %s" %(texfile)
if os.system(latex_command)==0:
	mkindex_command="zhmakeindex %s"%index1
	if os.system(mkindex_command)==0:
		mkindex_command="zhmakeindex %s"%index2
		if os.system(mkindex_command)==0:
			doIndex()
			latex_command="xelatex %s" %(texfile)
			if os.system(latex_command)==0:
				pdfname='v2_'+time.strftime('%Y%m%d%H%M')+'.pdf'
				texname='v2_'+time.strftime('%Y%m%d%H%M')+'.tex'
				print "Successful generate PDF file, Now copy %s..."%pdfname
				os.system("mv -f "+filename+".pdf "+pdfname)
				os.system("mv -f "+filename+".tex "+texname)
				os.system("rm -f "+filename+"*")
				os.system("rm -f "+index1+".idx "+index1+".ori "+index1+".ilg")
				os.system("rm -f "+index2+".idx "+index2+".ilg")
				# os.system("rm -f "+index2+"*")
			else:
				print "Last xelatex Failed!!!"
		else:
			print "Make %s index Failed!!!"%index2
	else:
		print "Make %s index Failed!!!"%index1
else:
	print "First xelatex Failed!!!"
