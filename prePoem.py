#!/usr/bin/python
#coding=utf-8
#Filename:genpoemv2.py

class word:
	"store word metadata"
	data=''
	pinyin=''
	def __init__(self):
		pass

class sentence:
	data
	famous=0

class chaodai:
	data
	startYear
	endYear
	def __init__(self,chaodai=None):
		data=chaodai

class author:
	data=[]
	real=1
	dai=chaodai()
	startYear
	endYear

class poem:
	data=[]
	title=[]
	author=author()
	dai=chaodai()