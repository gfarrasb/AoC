tdist=0
program="rvbgrogovrbrgobrgbgrbvvgrovrogrggrrgbvrboborbgggbggrrgroggggobbrvorrborgrrvbgorrgbvggbbggrvvgroorgbbbvbgrrvbgvgrorgggvoggrrobgggbvggrggbvrbgorgrorgrgrrbbrborggrgbogbrgorvogrvobbgbggggbrbrrvbgggggrbovgvgobooovorvgovgrgrroovgrbgvgoovbgvgrrrorboogobgrvrvborrgrbgbvbovvbobvbggbggorbbrrbgbvbbrgooggrvgoobvgbvvgvvrvroobgbgrggvvorbrrogbrorogbgboggbgggrvgggovvbgbvoggvogrrorvbgggrrobrbvbvgrbgggvrrorrgggrrgobgrvrogvrrggrrgrgrbrbvrbbobooogbvbgggvbbggggrroovrbbvgbrgborgrggbrrvggvgbbrbgogbogvgovgrbbrvggogoggrrbgbggbgvvgoorbggbgvgogrbbrgbbbrgobvvbbbbbgrgbgoorobvogvbrrbbrbbrggbrovrvborrbrbroogrrgrgggvggvbgbvovgbbbrbgbrogggbvvrggvrvggbggvbggrbrggbroorbrbgrbrvbgvvggrobgvbrbvggrvgrbbbbgogbgrvoggobrrrgggvvrbbbrbbggrbrboobbbgogbbvrvvbbbrggvgbbbbggbggvvvgroggbvoggbgobrvbrvbgvgrrrgbgobrbgoggrrogvobggogggbrrbrogvoggbrgrvbgororgorrbbogggobggogobgbbggbvgrbgrrrgvbgborbggvrbvbrvrggbgrgobbrbborgbgggggrvbbrbrbggbbgrbobvgrrgrrbbgogvgrbbbobgbvrgvboobrorgvobgbboooggggrgrgr"
#contem
abc="roygbv"
#program="roygbvroygbvroygbv"
n=[]
for i in abc:
	n.append(program.count(i))
print(n)

print(sum(n))	
pos=0
while sum(n)>0:
	if n[(pos+6)%6]>0:
		tdist=tdist+6
		n[(pos+6)%6]=n[(pos+6)%6]-1
		pos=(pos+6)%6
	elif n[(pos+5)%6]>0:
		tdist=tdist+5
		n[(pos+5)%6]=n[(pos+5)%6]-1
		pos=(pos+5)%6
	elif n[(pos+4)%6]>0:
		tdist=tdist+4
		n[(pos+4)%6]=n[(pos+4)%6]-1
		pos=(pos+4)%6
	elif n[(pos+3)%6]>0:
		tdist=tdist+3
		n[(pos+3)%6]=n[(pos+3)%6]-1
		pos=(pos+3)%6
	elif n[(pos+2)%6]>0:
		tdist=tdist+2
		n[(pos+2)%6]=n[(pos+2)%6]-1
		pos=(pos+2)%6
	elif n[(pos+1)%6]>0:
		tdist=tdist+1
		n[(pos+1)%6]=n[(pos+1)%6]-1
		pos=(pos+1)%6
	else:
		print("error")
	print(n)
	print(tdist)	
	
	
#for i in range(0, len(program)):
	

print(tdist)	



