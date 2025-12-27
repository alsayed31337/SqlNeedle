#!/usr/bin/env python
import requests
import os
import sys
import Common
import MSSql as MSSqlPayloads
import MySql as MySqlPayloads
import Oracle as OraclePayloads

sys.dont_write_bytecode = True

FilePath = 'History'

def AddSite2History():
	global FilePath
	try:
		with open(FilePath, 'r+') as f:
			file_data = f.read()
			f.seek(0, 0)
			f.write(website.rstrip('\r\n') + '\n' + file_data)
	except:
		Common.print_red("except file")

def History():
	global website
	Common.Clear()
	Common.Logo()
	LineNum = 0
	ws = []
	with open(FilePath) as fp:  
		rl = fp.readline().strip()
		while rl and LineNum < 10:
			LineNum += 1
			ws.append(rl)
			print(str(LineNum) + " : " + rl)
			rl = fp.readline().strip()
		#print "\n".join(ws)
		if LineNum < 1:
			Common.print_red("There are no Websites..")
			return
		bNum = True
		while bNum:
			try:
				Web = int(Common.raw_input_yellow("\nChoose website number (1.."+str(LineNum)+"): "))
				if Web >= 1 and Web <= LineNum:
					website = ws[Web-1]
					#try:
					requests.get(website)
					bNum = False
					DBMS()
					#except:
					#	Common.print_red("Website not found .. plz try again(add http:// | https:// )")
				else:
					Common.print_red("Number not found.")
			except IOError as e:
				Common.print_red("I/O error({0}): {1}".format(e.errno, e.strerror))
			except ValueError:
				Common.print_red("Could not convert data to an integer.")
			except:
				#Common.print_red(sys.exc_info()[0])
				#raise
				Common.print_red("Choose website number..")
		


def ListWebsites():
	Filename = raw_input("Filename websites: ")



def DBMS():
	bVal_DBMS = False
	while bVal_DBMS == False:
		Common.Clear()
		Common.Logo()
		Common.print_cyan("1 My Sql\n2 MS Sql\n3 Oracle\n")

		DBMS = Common.raw_input_yellow("Choose: ")
		if DBMS != "":
			if DBMS == "1" or DBMS.lower() == "mysql" or DBMS.lower() == "my sql":
				bVal_DBMS = True
				MySqlPayloads.MySql(website)
			elif DBMS == "2" or DBMS.lower() == "mssql" or DBMS.lower() == "ms sql":
				bVal_DBMS = True
				MSSqlPayloads.MSSql(website)
			elif DBMS == "3" or DBMS.lower() == "oracle":
				bVal_DBMS = True
				OraclePayloads.Oracle(website)
			else:
				Common.print_red("Please Choose..")


def website():
	global website
	bVal_Website = False
	while bVal_Website == False:
		Common.Clear()
		Common.Logo()
		website = raw_input("website: ")
		if website.strip() != "":
			#try:
			requests.get(website)
			bVal_Website = True
			AddSite2History()
			DBMS()
			#except:
			#	Common.print_red("Website not found .. plz try again(add http:// | https:// )")
		else: #Temp. commands
			website = "http://localhost/news.php?id=3"
			bVal_Website = True
			AddSite2History()
			DBMS()


def WSOperations():
	bVal_Lists = False
	while bVal_Lists == False:
		Common.Clear()
		Common.Logo()
		Common.print_red("Website")
		Common.print_cyan("1 Single\n2 Menu\n3 List\n")
		Lst = raw_input(":")
		
		if Lst == "1" or Lst == "Single".lower():
			website()
			bVal_Lists = True
		elif Lst == "2" or Lst == "Menu".lower():
			History()
			bVal_Lists = True
		elif Lst == "3" or Lst == "List".lower():
			bVal_Lists = True
		

def main():	
	Common.Clear()
	Common.Logo()
	WSOperations()

		
if __name__ == '__main__':
	try:
		main()
	except KeyboardInterrupt:
		print("\nExiting..")
		exit()
