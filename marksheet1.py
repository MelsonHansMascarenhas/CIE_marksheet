import sys
if len(sys.argv) >= 6:
    name = (sys.argv[1])
    m1 = (sys.argv[2])
    m2 = (sys.argv[3])
    m3 = (sys.argv[4])
    m4 = (sys.argv[5])
else:
    name = "Prasidh.H"
    m1 = 89
    m2 = 93
    m3 = 95
    m4 = 86
total = m1 + m2 + m3 + m4
avg = (m1 + m2 + m3 + m4) / 4
print("Name:", name)
print("Sub1:", m1)
print("Sub2:", m2)
print("Sub3:", m3)
print("Sub4:", m4)
print("Total:", total)
print("Average:", avg)