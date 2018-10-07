#!/usr/bin/python
#coding=utf-8

# from __future__ import unicode_literals
import codecs, getxinhuadict

if __name__ == '__main__':
	fin = open("wordsdict.uni",'r')
	# fin=codecs.open("wordsdict.txt", 'r', 'utf-8')
	line=fin.read()
	fin.close()
	diction=eval(line)

	# wordsweb = open("getxinhuadicterrors.txt",'r')
	# line=wordsweb.read()
	# weblistdict=eval(line)
	# wordsweb.close()
	# errorweblist={}
	# numofwords=0
	# for key in weblistdict.keys():
	# 	wordlink=weblistdict[key]
	# 	numofwords=numofwords+1
	# 	print '%5d---'%numofwords+wordlink
	# 	diction[key]=getxinhuadict.getwordweb(key,wordlink,errorweblist)
	# if errorweblist!={}:
	# 	rootfile="getxinhuadictupdateerrors.txt"
	# 	fp=open(rootfile,"w","utf-8-sig")
	# 	fp.write(repr(errorweblist)) #写入数据
	# 	fp.close() #关闭文件

	diction[u'岭']['mean'][1].pop()
	diction[u'吟']['mean'][0][2]=diction[u'吟']['mean'][0][2][1:]
	diction[u'雀']['mean'][1].pop()
	diction[u'雀']['mean'][2][0]=diction[u'雀']['mean'][2][0].replace(u' pysound("que4"); ','')
	diction[u'行']['phonetic'].append('hang2')
	diction[u'行']['mean'].append([u'行列：字里～间。罗列成～。',u'兄弟姐妹的次弟；排行：我～二，你～几？',u'步行的阵列。',u'量词。用于成行的东西：泪下两～。',u'某些营业所：银～。花～。商行。',u'行业：同～。各～各业。',u'用长的针脚成行地连缀：～棉袄。～几针。'])
	diction[u'行']['chi2eng'].extend(['line','trade'])
	diction[u'长']['phonetic'].append('zhang3')
	diction[u'长']['mean'].append([u'生长，成长：～疮。',u'增加：～知识。',u'排行第一的：～子。～兄。～孙。',u'辈分高或年纪大：～辈。～者。家～。',u'领导人；负责人：部～。校～。'])
	diction[u'长']['chi2eng'].extend(['older','elder','eldest','oldest'])
	diction[u'蜓']['mean'][0][0]=u'〔蜻（qīng）～〕见“蜻”。'
	diction[u'蒌']['mean'][0][0]=u'〔～蒿〕多年生草本植物，多生于水滨。亦称“白蒿”。'
	diction[u'朱']['mean'][1][0]=u'〔～提（shí）〕古地名。汉武帝时置县，治所在今云南省昭通县境。后立为郡。'
	diction[u'台']['mean'][1].pop()
	diction[u'绿']['phonetic'][0]=u'lǜ'
	diction[u'女']['phonetic'][0]=u'nǚ'
	diction[u'侯']['mean'][1].pop()
	diction[u'六']['mean'][0][0]=u'数名，五加一。'

	# only for dict generate by v1 
	for key in diction.keys():
		diction[key]['frequence']=30000
		for i in range(len(diction[key]['mean'])):
			for j in range(len(diction[key]['mean'][i])):
				diction[key]['mean'][i][j]=diction[key]['mean'][i][j].replace(' ','')

	
	frewordslistfilename='wordsfrelist.txt'
	frewordslistfile=open(frewordslistfilename,'r')
	for line in frewordslistfile.readlines():
		line=line.decode("utf-8")
		line=line.strip()
		line=line.replace(" ","")	#去掉每行头尾空白  
		if len(line):				#判断是否是空行
			if line[0]=='#':
				if line[1]=='?':	# 3500 words
					for word in line[2:]:
						if diction[word]['frequence']>3500: diction[word]['frequence']=3500
				elif line[1]=='!':	# 1000 words
					for word in line[2:]:
						if diction[word]['frequence']>1000: diction[word]['frequence']=1000
	frewordslistfile.close()

	rootfile="xinhuadictupdate.uni"
	fp=codecs.open(rootfile,"w","utf-8-sig")
	fp.write(repr(diction)) #写入数据
	fp.close() #关闭文件
