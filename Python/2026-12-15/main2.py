import copy
class Student:
    def __init__(self, name, scores=[0]):
        self.name = name
        self.scores = copy.copy(scores)

    def add_score(self, score):
        self.scores.append(score)

    def average(self):
        ava = 0
        for x in self.scores:
            ava += x
        if len(self.scores) != 0:
            ava /= len(self.scores)
        return ava

scores = [80, 90]

s1 = Student("Andy", scores)
s2 = Student("Bob", scores)

s1.add_score(100)
scores.append(70)

print(s1.scores)
print(s2.scores)
print(scores)
print(s1.average())

print(s1.scores is s2.scores)
print(s1.scores is scores)

s3 = Student("Tom", [])
print(s3.average())
