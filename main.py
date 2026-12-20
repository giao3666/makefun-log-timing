import re,glob
q,=glob.glob('/input/*')
open(f'/out{q[3:-2]}out','w').write(str(sum(map(int,re.findall('took=(\\d{1,30})ms',open(q).read())))))
