
from abc import ABC, abstractmethod

class Candidate(ABC):
    def __init__(self, name, qualification, experience, skills):
        self.name = name
        self.qualification = qualification
        self.experience = experience
        self.skills = skills

    @abstractmethod
    def screen(self, job_skills):
        pass

class Fresher(Candidate):
    def screen(self, job_skills):
        return "Shortlisted" if len(set(self.skills) & set(job_skills)) >= 2 else "Rejected"

class Experienced(Candidate):
    def screen(self, job_skills):
        return "Shortlisted" if len(set(self.skills) & set(job_skills)) >= 3 and self.experience >= 2 else "Rejected"

job_skills = ["Python","SQL","OOPS"]

candidates = [
    Fresher("Suriya","B.Sc CS", 0,["Python","OOPS"]),
    Experienced("Dhoni","MCA",1,["Python"]),
    Experienced("Messi","B.Tech",3,["Python","SQL","OOPS"])
]

for c in candidates:
    print("Name:",c.name)
    print("Qualification:",c.qualification)
    print("Experience:",c.experience, "Years")
    print("Status:",c.screen(job_skills))
    print()


