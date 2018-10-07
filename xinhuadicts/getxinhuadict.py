#!/usr/bin/python
#coding=utf-8

# from __future__ import unicode_literals
import sys, urllib, codecs, re

# wordsdict={'长':{'phonetic':['chang2','zhang3'],'radical':'长','strokeoffradical':'0','strokeall':'4','complex':'長','strokeorder':'丿一折丶','unicode':'957F','mean':[['两端的距离：～度。','长度大，与“短”相对，指空间，亦指时间：～短。～空。～短句（词的别名）。～夜（ａ．漫长的黑夜；ｂ．喻黑暗的日子）。～风破浪（喻志趣远大）。～歌代哭（以歌代哭）。','优点，专精的技能：特～。专～。各有所～。','对某事做得特别好：他～于写作。']],'chi2eng':['long','length','lasting','be good at'],'refwords':['少','幼','消','短'],'frequence':30000}}
def genwordnullvalue():
	wordnull={}
	wordnull['phonetic']=[]
	wordnull['radical']=''
	wordnull['strokeoffradical']=-1
	wordnull['strokeall']=-1
	wordnull['complex']=''
	wordnull['strokeorder']=''
	wordnull['unicode']=''
	wordnull['mean']=[]
	wordnull['chi2eng']=[]
	wordnull['refwords']=[]
	wordnull['frequence']=30000
	return wordnull


def getwordweb(key,wordlink,errorweblist):
	hasmean=0
	hanyinother=0

	try: 
		wproot = urllib.urlopen(wordlink)
		wordsdetail=genwordnullvalue()
		for line in wproot.readlines():
			line=line.decode("utf-8")

			ind=line.find('pysound("')
			while ind!=-1:
				ind2=line.find('")',ind)
				pinyin=line[ind+9:ind2]
				if pinyin not in wordsdetail['phonetic']:
					wordsdetail['phonetic'].append(pinyin)
				ind=line.find('pysound("',ind2)

			ind=line.find(u'部首:</span>')
			if ind!=-1:
				wordsdetail['radical']=line[ind+10]

			ind=line.find(u'部外:</span>')
			if ind!=-1:
				ind2=line.find(',<span',ind)
				wordsdetail['strokeoffradical']=line[ind+10:ind2]

			ind=line.find(u'总:</span>')
			if ind!=-1:
				ind2=line.find('<br/>',ind)
				wordsdetail['strokeall']=line[ind+9:ind2]

			ind=line.find(u'繁体字:</span>')
			if ind!=-1:
				ind2=line.find('</a>',ind)
				wordsdetail['complex']=line[ind2-1]

			ind=line.find(u'标准笔顺:</span>')
			if ind!=-1:
				ind2=line.find('<span',ind)
				wordsdetail['strokeorder']=line[ind+12:ind2].replace(u'\u3000','')

			ind=line.find(u'Unicode:</span>')
			if ind!=-1:
				wordsdetail['unicode']=line[ind+15:ind+19]

			ind=line.find(u'◎')
			if ind!=-1:
				if hasmean>0:
					ind2=line.find('</p>',ind)
					while len(wordsdetail['mean'])<hasmean:
						wordsdetail['mean'].append([])
					# wordsdetail['mean'][hasmean-1].append(re.sub('<.*?>','',line[ind+2:ind2]))
					wordsdetail['mean'][hasmean-1].append(re.sub('<.*?>','',line[ind+2:ind2]).replace(' ',''))
				elif hanyinother==1:
					hanyinother=2
				elif hanyinother==10:
					hanyinother=11

			if line.find(u'<strong>基本字义</strong>')!=-1:
				hasmean=hasmean+1
			elif line.find(u'<strong>其它字义</strong>')!=-1:
				hasmean=hasmean+1
			elif line.find(u'<strong>汉英互译</strong>')!=-1:
				hanyinother=1
				hasmean=0
			elif line.find(u'<strong>相关词语</strong>')!=-1:
				hanyinother=10
				hasmean=0

			if hanyinother==2:
				ind=line.find('"dataen">')
				while ind!=-1:
					ind2=line.find('</span>',ind)
					wordsdetail['chi2eng'].append(line[ind+9:ind2])
					ind=line.find('"dataen">',ind2)
			elif hanyinother==11:
				ind=line.find('"dataen">')
				while ind!=-1:
					ind2=line.find('</span>',ind)
					wordsdetail['refwords'].append(line[ind+9:ind2])
					ind=line.find('"dataen">',ind2)
		return wordsdetail
	except Exception as e:
		errorweblist[key]=wordlink
		print(str(e))
		return genwordnullvalue()
		# debugfile.write(str(e)+'\n')

# def getwordweb(key,wordlink):
# 	global wordsdict,errorweblist,debugfile
# 	hasmean=0
# 	hanyinother=0

# 	try: 
# 		wproot = urllib.urlopen(wordlink)
# 		wordsdict[key]=genwordnullvalue()
# 		for line in wproot.readlines():
# 			line=line.decode("utf-8")

# 			ind=line.find('pysound("')
# 			while ind!=-1:
# 				ind2=line.find('")',ind)
# 				pinyin=line[ind+9:ind2]
# 				if pinyin not in wordsdict[key]['phonetic']:
# 					wordsdict[key]['phonetic'].append(pinyin)
# 				ind=line.find('pysound("',ind2)

# 			ind=line.find(u'部首:</span>')
# 			if ind!=-1:
# 				wordsdict[key]['radical']=line[ind+10]

# 			ind=line.find(u'部外:</span>')
# 			if ind!=-1:
# 				ind2=line.find(',<span',ind)
# 				wordsdict[key]['strokeoffradical']=line[ind+10:ind2]

# 			ind=line.find(u'总:</span>')
# 			if ind!=-1:
# 				ind2=line.find('<br/>',ind)
# 				wordsdict[key]['strokeall']=line[ind+9:ind2]

# 			ind=line.find(u'繁体字:</span>')
# 			if ind!=-1:
# 				ind2=line.find('</a>',ind)
# 				wordsdict[key]['complex']=line[ind2-1]

# 			ind=line.find(u'标准笔顺:</span>')
# 			if ind!=-1:
# 				ind2=line.find('<span',ind)
# 				wordsdict[key]['strokeorder']=line[ind+12:ind2].replace(u'\u3000','')

# 			ind=line.find(u'Unicode:</span>')
# 			if ind!=-1:
# 				wordsdict[key]['unicode']=line[ind+15:ind+19]

# 			ind=line.find(u'◎')
# 			if ind!=-1:
# 				if hasmean>0:
# 					ind2=line.find('</p>',ind)
# 					while len(wordsdict[key]['mean'])<hasmean:
# 						wordsdict[key]['mean'].append([])
# 					wordsdict[key]['mean'][hasmean-1].append(re.sub('<.*?>','',line[ind+2:ind2]))
# 				elif hanyinother==1:
# 					hanyinother=2
# 				elif hanyinother==10:
# 					hanyinother=11

# 			if line.find(u'<strong>基本字义</strong>')!=-1:
# 				hasmean=hasmean+1
# 			elif line.find(u'<strong>其它字义</strong>')!=-1:
# 				hasmean=hasmean+1
# 			elif line.find(u'<strong>汉英互译</strong>')!=-1:
# 				hanyinother=1
# 				hasmean=0
# 			elif line.find(u'<strong>相关词语</strong>')!=-1:
# 				hanyinother=10
# 				hasmean=0

# 			if hanyinother==2:
# 				ind=line.find('"dataen">')
# 				while ind!=-1:
# 					ind2=line.find('</span>',ind)
# 					wordsdict[key]['chi2eng'].append(line[ind+9:ind2])
# 					ind=line.find('"dataen">',ind2)
# 			elif hanyinother==11:
# 				ind=line.find('"dataen">')
# 				while ind!=-1:
# 					ind2=line.find('</span>',ind)
# 					wordsdict[key]['refwords'].append(line[ind+9:ind2])
# 					ind=line.find('"dataen">',ind2)
# 	except Exception as e:
# 		errorweblist[key]=wordlink
# 		print(str(e))
# 		debugfile.write(str(e)+'\n')

if __name__ == '__main__':
	# debugfile=open('getxinhuadictdebug.txt','w')
	numwords=0

	rooturl="http://www.hanzizidian.com/"
	url = rooturl+"bs.html" #网页地址
	wproot = urllib.urlopen(url) #打开连接

	wordsdict={}
	errorweblist={}
	for line in wproot.readlines():
		line=line.decode("utf-8")
		ind=line.find("</a></li>")
		if ind==-1 or ind==0:
			continue
		else:
			str1=line[ind-1]+':'
			ind1=line.find('"')
			ind2=line.rfind('"')
			bushoulink=rooturl+line[ind1+1:ind2]
			print bushoulink
			# debugfile.write(bushoulink+'\n')
			wpbushou = urllib.urlopen(bushoulink) #打开连接
			for line2 in wpbushou.readlines():
				line2=line2.decode("utf-8")
				i=line2.find("</a></li>")
				if i==-1:
					continue
				else:
					i1=line2.find('<li><a href="')
					if i1!=-1:
						i2=line2.find('"',i1+13)
						wordlink=rooturl+line2[i1+13:i2]
						numwords=numwords+1
						print '%5d---'%numwords+wordlink
						# debugfile.write('%5d-----'%numwords+wordlink+'\n')
						# getwordweb(line2[i-1],wordlink)
						wordsdict[line2[i-1]]=getwordweb(line2[i-1],wordlink,errorweblist)

	# debugfile.close()
	rootfile="wordsdict.txt"
	fp=codecs.open(rootfile,"w","utf-8-sig")
	fp.write(repr(wordsdict)) #写入数据
	fp.close() #关闭文件

	rootfile="wordsdicterror.txt"
	fp=open(rootfile,"w","utf-8-sig")
	fp.write(repr(errorweblist)) #写入数据
	fp.close() #关闭文件
