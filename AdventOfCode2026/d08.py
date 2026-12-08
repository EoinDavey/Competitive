j,p=int,open(0).read().split(),
k,d=len(S:=p[1]),j(p[4])
x=lambda i:S[i-1] if i<=k else x(k-i+(b:=j((1+(8*(i-k)-7)**.5)/2))*(b+3)//2)
for c in 'AB':print(f'Part {c}: {"".join(map(x,range(d,d+j(p[-1]))))}');d+=10**14
