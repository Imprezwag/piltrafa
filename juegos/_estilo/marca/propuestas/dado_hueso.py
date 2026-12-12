import math, random
T,P="#1F1A17","#F3ECDF"
def blob(cx,cy,r,seed,n=18,var=.07):
    rnd=random.Random(seed); pts=[]
    for k in range(n):
        a=2*math.pi*k/n; rr=r*(1+rnd.uniform(-var,var))
        pts.append((cx+rr*math.cos(a),cy+rr*math.sin(a)))
    # smooth closed path via midpoints quadratic
    d=""
    for i in range(n):
        p0=pts[i-1]; p1=pts[i]; p2=pts[(i+1)%n]
        m0=((p0[0]+p1[0])/2,(p0[1]+p1[1])/2); m1=((p1[0]+p2[0])/2,(p1[1]+p2[1])/2)
        if i==0: d+=f"M{m0[0]:.2f},{m0[1]:.2f}"
        d+=f" Q{p1[0]:.2f},{p1[1]:.2f} {m1[0]:.2f},{m1[1]:.2f}"
    return d+"Z"
def dado(t=T,p=P):
    pips=blob(21.7,20.7,1.95,3)+blob(26,25,2.0,7,var=.1)+blob(30.3,29.3,1.95,11)
    rnd=random.Random(5); specks=""
    for _ in range(26):
        x=rnd.uniform(18.6,33.4); y=rnd.uniform(17.6,32.4)
        if min(math.hypot(x-a,y-b) for a,b in ((21.7,20.7),(26,25),(30.3,29.3)))<2.8: continue
        specks+=f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{rnd.uniform(.16,.32):.2f}" fill="{t}"/>'
    curt=""
    for _ in range(70):
        u=rnd.random()
        if u<.55: x=rnd.uniform(18.5,33.6); y=33.4-abs(rnd.gauss(0,1.0))
        else: x=33.4-abs(rnd.gauss(0,1.0)); y=rnd.uniform(18.5,33.4)
        curt+=f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{rnd.uniform(.14,.34):.2f}" fill="{t}"/>'
    return (f'<g transform="rotate(9 26 25)"><rect x="17" y="16" width="18" height="18" rx="4.5" fill="{p}" stroke="{p}" stroke-width="4.6"/>'
            f'<rect x="17" y="16" width="18" height="18" rx="4.5" fill="{p}" stroke="{t}" stroke-width="2.3"/>'
            f'{curt}<path d="{pips}" fill="{t}"/>{specks}</g>')
