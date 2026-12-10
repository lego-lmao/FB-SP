import csv,sys,io
import os,json
f=os.environ.get('FBSP_TRACKER','tracker_work.csv')
row=sys.argv[1:7]
raw=open(f,'rb').read().decode('utf-8')
if not raw.endswith('\r\n'): raw+='\r\n'
buf=io.StringIO();w=csv.writer(buf,quoting=csv.QUOTE_ALL,lineterminator='\r\n');w.writerow(row)
open(f,'wb').write((raw+buf.getvalue()).encode('utf-8'))
print(len(open(f,'rb').read().splitlines()))
