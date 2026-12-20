class BbScore:
    def __init__(self):
        self.result=0

    def add(self,num):
        self.result += num
        return self.result

score_gsw = BbScore()
score_lal = BbScore()

print("GSW score:", score_gsw.add(3))
print("GSW score:", score_gsw.add(3))
print("LAL score:", score_lal.add(2))
print("LAL score:", score_lal.add(1))