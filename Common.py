import os
import datetime
from termcolor import colored, cprint #https://pypi.org/project/termcolor/

NumberKeyboard = ['0','1','2','3','4','5','6','7','8','9']
loweralphabetKeyboard = ['a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z']
upperalphabetKeyboard = ['A','B','C','D','E','F','G','H','I','J','K','L','M','N','O','P','Q','R','S','T','U','V','W','X','Y','Z']
symbolsKeyboard = ['.','_','-','+','*','/','\\']
DotKeyboard = '.'
UnderScoreKeyboard = '_'

def Logo():
	print("\n")
	print(" $$$$$$\   $$$$$$\  $$\             $$\   $$\                           $$\ $$\           ")
	print("$$  __$$\ $$  __$$\ $$ |            $$$\  $$ |                          $$ |$$ |          ")
	print("$$ /  \__|$$ /  $$ |$$ |            $$$$\ $$ | $$$$$$\   $$$$$$\   $$$$$$$ |$$ | $$$$$$\  ")
	print("\$$$$$$\  $$ |  $$ |$$ |            $$ $$\$$ |$$  __$$\ $$  __$$\ $$  __$$ |$$ |$$  __$$\ ")
	print(" \____$$\ $$ |  $$ |$$ |            $$ \$$$$ |$$$$$$$$ |$$$$$$$$ |$$ /  $$ |$$ |$$$$$$$$ |")
	print("$$\   $$ |$$ $$\$$ |$$ |            $$ |\$$$ |$$   ____|$$   ____|$$ |  $$ |$$ |$$   ____|")
	print("\$$$$$$  |\$$$$$$ / $$$$$$$$\       $$ | \$$ |\$$$$$$$\ \$$$$$$$\ \$$$$$$$ |$$ |\$$$$$$$\ ")
	print(" \______/  \___$$$\ \________|      \__|  \__| \_______| \_______| \_______|\__| \_______|")
	print("               \___|                                                                      ")
	print("\n")

def Clear():
	os.system('cls' if os.name.lower() == 'nt' else 'clear')


def print_cyan(s):
	print(colored(s,'cyan'))

def print_red(s):
	print(colored(s,'red'))

def print_yellow(s):
	print(colored(s,'yellow'))

def raw_input_yellow(s):
	i = raw_input(colored(s,'yellow'))
	return i

def color_red(s):
	str = colored(s,'red')
	return str

def Logs(s):
	f = open("Logs/Logs","a")
	f.write(s.rstrip('\r\n') + "\n")
	f.close() 

def LogsResult(s,url):
	domain = GetDomain(url)
	path = os.path.dirname(os.path.abspath(__file__))
	f = open(path + "/Logs/" + domain,"a+")
	f.write(s.rstrip('\r\n') + "\n")
	f.close() 

def GetDomain(url):
	domain = url.split("://")[1].split("/")[0]
	return domain

def GetDateTime():
	return datetime.datetime.today().strftime('%c')

def GetTime():
	return datetime.datetime.today().strftime('%X')

def GetDate():
	return datetime.datetime.today().strftime('%x')