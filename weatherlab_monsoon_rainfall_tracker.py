"""Monsoon rainfall tracker (IMD-style departure)."""
def departure(actual_mm, normal_mm):
    if normal_mm==0: raise ValueError("normal must be >0")
    return round((actual_mm-normal_mm)/normal_mm*100,1)

def classification(dep_pct):
    if dep_pct>=60: return "Large excess"
    if dep_pct>=20: return "Excess"
    if dep_pct>=-19: return "Normal"
    if dep_pct>=-59: return "Deficient"
    return "Large deficient"

def track(weekly_actual, weekly_normal):
    rows=[]; ca=cn=0
    for i,(a,n) in enumerate(zip(weekly_actual,weekly_normal),1):
        ca+=a; cn+=n; dep=departure(ca,cn)
        rows.append((i,round(ca,1),round(cn,1),dep,classification(dep)))
    return rows

def rain_needed_to_normal(actual, normal): return round(max(0,normal-actual),1)

if __name__=="__main__":
    actual=[45,80,120,60,95,140,70,55]
    normal=[50,75,110,100,105,120,115,110]
    for wk,ca,cn,dep,cls in track(actual,normal):
        print(f"Week {wk}: cumulative {ca}mm vs normal {cn}mm | departure {dep:+.1f}% | {cls}")
    print(f"Rain needed to reach normal: {rain_needed_to_normal(sum(actual),sum(normal))} mm")
