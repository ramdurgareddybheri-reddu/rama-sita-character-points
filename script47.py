choose=input("choose a charcter")
rama_sita= {
    "rama": "1000",
    "sita":"0",
    "lakshmana":"800",
    "hanuma":"700",
    "bharatha":"600",
    "sekthragayna":"500"


}
if choose in rama_sita:
    print(f" the chracter found{rama_sita[choose]}")
else:
    print(f" the chracter not found{choose}")
for ch, points in rama_sita.items():
    print(ch, ":", points)


