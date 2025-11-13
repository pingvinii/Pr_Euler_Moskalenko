low_ten=len("onetwothreefourfivesixseveneightnine")
ten_to_twenty=len("teneleventwelvethirteenfourteenfifteensixteenseventeeneighteennineteen")
twenty_ninety=((len("twenty")+len("thirty")+len("forty")+len("fifty")+len("sixty")+len("seventy")+len("eighty")+len("ninety"))*10+low_ten*8)
hundreds=len("hundred")*900+len("and")*(900-9)+low_ten*100
thousand=len("onethousand")
print((low_ten+ten_to_twenty+twenty_ninety)*10+hundreds+thousand)