a=3
b=4
print(a%2,b**2,a*b)

x=set('abcd')
y=set('ghij')
print(x,y)
print('b' in x,'m' in y)
print(x-y,x|y,x&y,x^y,x>y,x<y)    #difference,union,intersection,xor,superset,subset
print(x.intersection(y))
print(y.add('b'),y)
print(y.update(set(['s','o'])),y)
print(y.remove('s'),y)

for item in set('abc'):print(item*5)
s= set([2,4,7])
print(s.issubset(range(-1,9)))

x1= {1,2,3,4,5}
print(x1.add(6),x1)

print({'a','b'}|{'c'})

print({x*10 for x in [1,2,3]})
print({a*3 for a in 'qot'})
X= {b*4 for b in 'jin'}
print(X | {'iiii','jjjj'})
print(X & {'iiii','jjjj'})


