import math
def correct(kw,pf1,pf2,volts=415):
    q1=kw*math.tan(math.acos(pf1)); q2=kw*math.tan(math.acos(pf2)); needed=q1-q2
    steps=[5,10,15,20,25,30,40,50]
    bank=sum(s for s in steps if needed>=s-2.5) if needed>0 else 0
    # greedy standard steps
    bank=0; rem=needed
    for s in sorted(steps,reverse=True):
        while rem>=s-1: bank+=s; rem-=s
    i1=kw*1000/(math.sqrt(3)*volts*pf1); i2=kw*1000/(math.sqrt(3)*volts*pf2)
    return q1,q2,needed,bank,i1,i2
def main():
    for kw,pf1 in [(50,0.72),(120,0.80),(250,0.68)]:
        q1,q2,need,bank,i1,i2=correct(kw,pf1,0.98)
        print(f"{kw} kW PF {pf1}->0.98: reactive {q1:.1f}->{q2:.1f} kVAR, capacitor needed {need:.1f} kVAR (bank ~{bank} kVAR), current {i1:.0f}A->{i2:.0f}A, loss cut {(1-(i2/i1)**2)*100:.0f}%")
if __name__=="__main__": main()
