import re,glob
p,=glob.glob('/input/*')
open(f'/out{p[3:-2]}out','w').write(str(sum(map(int,re.findall('took=(\\d{1,30})ms',open(p).read())))))
