#m=[".#..#", ".....", ".....",".#..#", "....."]
#m=["#...#", ".....", ".....",".....", "#...#"]
#m=[".....", ".....", ".##..",".##..", "....."]
#m=["#.###",".##.#","##.##",".#.#.", ".##.#"]
#m=["#..#",".##.",".##.","#..#"]
#m=["#.#.#",".....","#.#.#",".....", "#.#.#"]
#m=["#####","#####","#####","#####", "#####"]
m=[]
with open('3.in') as f:
    for l in f:
    	l=l.strip()
    	m.append(l)
print(m)

t=[]
for i in range(0,len(m)):
	for j in range(0,len(m)):
		if m[i][j]=="#":
			#print("trobat a ", i,j)
			t.append([i,j])
			
print(m)
print(t)
for e in range(0,len(t)):
	for p in range(e+1,len(t)):
		if t[e][0]==t[p][0]:
			dist=abs(t[e][1]-t[p][1])		
			print(e, p , dist, len(t))
			print([t[e][0]+dist, t[e][1]] )
			if [t[e][0]+dist, t[e][1]] in t:
				print("nice!")
				print([t[p][0]+dist, t[p][1]])
				if [t[p][0]+dist, t[p][1]] in t:
					print("un!")
		print("----")
	print("#####")
