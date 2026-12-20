score_gsw = 0
score_lal = 0

def add_gsw(num):
    global score_gsw
    score_gsw += num
    return score_gsw

def add_lal(num):
    global score_lal
    score_lal += num
    return score_lal

print("GSW score:", add_gsw(3))
print("GSW score:", add_gsw(3))
print("LAL score:", add_lal(2))
print("LAL score:", add_lal(1))
