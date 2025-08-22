def fan1zhuan3(sth):
    long=len(sth)-1
    key=''
    while long>=0:
        key+=sth[long]
        long-=1
    return key

def str_insert(string,where,insert):
    string=list(string)
    string.insert(where,insert)
    re=""
    for i in string:
        re+=i
    return re
def montage(lists):
    l=''
    for i in lists:
        l+=i
    return l
def find_S(who,sth,start,end):
    k=0
    try:
        end=int(end)
    except:
        end=1024*1024*1024*4
    for i in who[start:end+1]:
        k+=1
        if i==sth:
            return k
        elif start>=end:
            return 0
def find_last(a,b):

    try:
        f=list(a)
        o=-1
        while f[o]!=b:
            o-=1
        return o
    except:
        return 'null'

def find_start(a,b):
    try:
        f=list(a)
        o=0
        while f[o]!=b:
            o+=1
        return o
    except:
        return 'null'
def index_str(x, y):
    f = 0
    d=''
    for i in x:
        if i!=y:
            d+=i
        else:
            return d
def types_z(sth):
    try:
        if int(sth)==float(sth):
            return int(sth)
        else:
            return float(sth)
    except ValueError:
        return sth
def chenge_sth(sth,chenge,after_chenge):
    if chenge in sth:
        g=list(sth)
        f=''
        while chenge in g:
            g[g.index(chenge)]=after_chenge

        for i in g:
            f+=i
        return f
    else:
        return sth
def find_all(strs,sth,long):
    p=0
    while p<len(strs):
        if strs[p:p+long]==sth:
            return p
        p+=1
if __name__=="__main__":
    g="k:/j"
    print(g[0:find_last(g,'/')])
