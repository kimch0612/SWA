def dic_fn(**para) :
     for k in para.keys() :
         print("%s --> %d 명입니다." % (k, para[k]))
         
dic_fn(트와이스=9, 소녀시대=7, 걸스데이=4, 블랙핑크=4)