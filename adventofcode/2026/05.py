
def factory(s: str):
    f=lambda x:x*10+int(s)
    if s=="oct":f=lambda x:int(oct(x)[2:])
    elif s=="bksp":f=lambda x:x//10
    elif "->"in s:f=lambda x:int(str(x).replace(*s.split("->")))
    elif s[0]=="*":f=lambda x:x*int(s[1:])
    elif s[0]=="/":f=lambda x:x//int(s[1:])
    return lambda x:y if len(str(y:= f(x)))<=4 else x


O=[factory(s[1:-1])for s in set(input("Enter:\n").strip().split(" "))]
e=lambda s:{o(x)for o in O for x in s}|s
b=lambda s:(r:=e(s))>s and b(r)or sum(s)
print("Q1:", sum(e(e(e({0})))))
print("Q2:", (b({0})))

