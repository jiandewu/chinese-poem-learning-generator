#!/usr/bin/python
#coding=utf-8
#Filename:PoemGen.py

import os
import time
import codecs, random

class Uword:
	pinyin=''
	means=[]

class Word(object):
	word=''
	bushou=[]
	uword=[]
	def __init__(self, word):
		self.word=word
		
class Line(object):
	def __init__(self,NofWords):
		self.nOfWords=NofWords
		self.punctuation=''
		
class Couplet(object):
	def __init__(self,NofLines):
		self.nOfLines=NofLines

class Chaodai:
	startyear=None
	endyear=None
	name=None
	description=[]
	
	def __init__(self,name):
		self.name=name
	
	def SetStartYear(self,start):
		self.startyear=start
	
	def SetEndYear(self,end):
		self.endyear=end
		
	def AddDescription(self,desc):
		self.description.append(desc)
		
	def GetStartYear(self):
		return self.startyear
		
	def GetEndYear(self):
		return self.endyear
		
	def GetName(self):
		return self.name
	
class Author:
	startyear=None
	endyear=None
	name=None
	chaodai=None
	description=[]
	
	def __init__(self,name):
		self.name=name
	
	def SetStartYear(self,start):
		self.startyear=start
	
	def SetEndYear(self,end):
		self.endyear=end
		
	def SetChaodai(self,chaodai):
		self.chaodai=chaodai
		
	def AddDescription(self,desc):
		self.description.append(desc)
		
	def GetStartYear(self):
		return self.startyear
		
	def GetEndYear(self):
		return self.endyear
		
	def GetName(self):
		return self.name

class Poem(object):
	title=''
	author=''
	couplets=''
	def __init__(self,NofCouplets):
		self.nOfLines=NofCouplest
		
def ImportXinHuaDict():
	xinhuafiledict = open("../xinhuadicts/xinhuadictupdate.uni",'r')
	line=xinhuafiledict.read()
	xinhuadict=eval(line)
	xinhuafiledict.close()
	#delete word explation
	ifile=open('../delwordexp.txt','r')
	for line in ifile.readlines():
		line=line.decode("utf-8")
		line=line.strip()	#去掉每行头尾空白 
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
	return xinhuadict
	
def GenLine(line):
	
	
def ImportChaodaiInfo():
	DictChaodais={}
	ifile=open('chaodais.txt','r')
	temp=None
	for line in ifile.readlines():
		line=line.decode("utf-8")
		line=line.strip()	#去掉每行头尾空白 
		if len(line)==0:
			if temp!=None:
				DictChaodais[temp.GetName()]=temp
				temp=None
		elif line[0]!='#':
			if temp==None:
				temp=Chaodai(line)
			elif temp.GetStartYear()==None:
				temp.SetStartYear(line)
			elif temp.GetEndYear()==None:
				temp.SetEndYear(line)
			else:
				temp.AddDescription(line)
	ifile.close()
	if temp!=None:
		DictChaodais[temp.GetName()]=temp
		temp=None
	return DictChaodais
	
def ImportAuthorInfo():
	ifile=open('authors.txt','r')
	ifile.close()


DictChaodais=ImportChaodaiInfo()
print DictChaodais[u'北宋'].GetEndYear()
