def calculate_ats(resume, job): 
    words = job.lower().split() 
    score = sum([2 for w in words if w in resume.lower()]) 
    return min(score,100) 
