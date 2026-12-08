s40 = 0
s57 = 0
s785 = 0
s85 = 0
t = 0
for count in range(10):
    s = int(input("Enter grades:"))
    if s < 40:
        s40 = s40 + 1
    elif s > 50 and s < 70 :
        s57 = s57 + 1
    elif s > 70 and s < 85 :
        s785 = s785 + 1
    elif s > 85:
        s85 = s85 + 1
    t = s + t
print(s40,"40less")
print(s57,"50to70")
print(s785,"75to85")
print(s85,"85up")
print(t/10,"average")
