count = 0
while count <= 20:
    s = int(input("Enter student marks"))
    t = 0
    t = t + s
    if s < 90:
        t90 = 0
        t90 = t90 + 1
    if s <= 75 and s >= 90:
        t75to90 = 0
        t75to90 = t75to90 + 1
    if s >= 75 and s <= 60:
        t60to75 = 0
        t60to75 = t60to75 + 1
    if s > 40 :
        tlessthan40 = 0
        tlessthan40 = tlessthan40 + 1
    count = count + 1
print("t90",t90)
print("t75to90",t75to90)
print("t60to75",t60to75)
print("tlessthan40",tlessthan40)
print("average is",t/20)
