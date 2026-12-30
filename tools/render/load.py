import json,base64,numpy as np
s=open('/home/claude/alternativ/body3d.js').read();D=json.loads(s[s.index('{'):s.rindex('}')+1])
dec=lambda b,t:np.frombuffer(base64.b64decode(b),t)
def mesh(k):
    return dec(D[k]['p'],'<i2').reshape(-1,3)/D['q'],dec(D[k]['i'],'<u2').reshape(-1,3)
