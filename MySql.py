import os
import Common

from Payloads_MySql import Version
from Payloads_MySql import Databases
from Payloads_MySql import Login 

def MySql(w):
	#print w
	Common.LogsResult("=" * 80, w)
	Common.LogsResult(w, w)
	Common.LogsResult(Common.GetDateTime(), w)
	Common.LogsResult("=" * 80, w)
	
	bVal_PayloadType = False
	while bVal_PayloadType == False:
		Common.Clear()
		Common.Logo()
		Common.print_cyan("0 All\n1 Version\n2 Databases\n3 Login\n")

		PayloadType = Common.raw_input_yellow("Choose: ")
		if PayloadType != "":
			if PayloadType == "0" or PayloadType.lower() == "All".lower():
				bVal_PayloadType = True
				Version.MySql(w)
				Databases.MySql(w)
				Login.MySql(w)
			if PayloadType == "1" or PayloadType.lower() == "Version".lower():
				bVal_PayloadType = True
				Version.VersionInj(w)
			elif PayloadType == "2" or PayloadType.lower() == "Databases".lower():
				bVal_PayloadType = True
				Databases.DatabasesInj(w)
			elif PayloadType == "3" or PayloadType.lower() == "Login".lower():
				bVal_PayloadType = True
				Login.MySql(w)
			else:
				Common.print_red("Please Choose..")

#;%00