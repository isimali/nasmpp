from Token.token import token
from WorkNeed._init_ import find_start,find_last
ast="""
tag[@name@];
include[]
loading[@地址@];
set_str[@name@] @data@;
set_number_@数量@[@name@] @data@;
find[@寄存器@] 地址;
codepackage[@name@]{@code_segment@};
usecodepackage[@name@];
compilation[@code_segment@];
if[@name@](@expression@){@code_segment@};
else[@name@]{@code_segment@};
calculation["@表达式@"]
while(@expression@){@code_segment@};
"""
def boke(strs):
    p=''
    for i in strs:
        if i!='''"''' and i!="""'""":
            p+=i
    return p
def choose(strs):
    if strs[10:13]=='_8':
        return " db "
    elif strs[10:13]=='_16':
        return " dw "
    elif strs[10:13]=='_32':
        return " dd "
    elif strs[10:13]=='_64':
        return " dq "
def write(token):
    codepackages={}
    if_and_else=[]
    include_list=[]
    file_line=["","","","","","","",""]
    before_c=""
    var_dis={}
    line_falg=1
    for sentence in token:
        line_falg+=1
        try:
            if sentence["expression"]!=False or sentence["key"]=="if" or sentence["key"]=="include":
                if sentence["key"]=='loading':
                    file_line[0]="org "+sentence['expression']
                elif sentence["key"]=='include':
                    include_list.append(sentence["expression"])
                elif sentence["key"]=='tag':
                    
                    file_line.append("call "+sentence["expression"])
                    file_line.append(sentence["expression"]+":")
                    before_c="    "
                elif sentence["key"]=='calculation':
                    zhongzhuan=eval(sentence["expression"][find_start(sentence["expression"],"=")+1:-1])
                    globals()[sentence["expression"][1:find_start(sentence["expression"],"=")]]=zhongzhuan
                    file_line.append(before_c+"mov "+sentence["expression"][1:find_start(sentence["expression"],"=")]+" "+str(zhongzhuan))
                elif sentence["key"]=='set_str':
                    if not sentence["expression"] in globals():
                        globals()[sentence["expression"]]=sentence["code_segment"]
                    var_dis[sentence['expression']]=sentence["code_segment"]
                    file_line.append(before_c+sentence['expression']+" db "+sentence["code_segment"]+", 0")
                elif 'set_number' in sentence["key"]:
                    if not sentence["expression"] in globals():
                        globals()[sentence["expression"]]=int(sentence["code_segment"])
                    var_dis[sentence['expression']]=int(sentence["code_segment"])
                    file_line.append(before_c+sentence['expression']+choose(sentence['key'])+hex(int(sentence["code_segment"]))[2:]+"h")
                elif sentence["key"]=='find':
                    file_line.append(before_c+"mov "+sentence['expression']+","+sentence["code_segment"])
                elif sentence["key"]=="compilation":
                    file_line.append(before_c+boke(sentence['expression']))
                elif sentence["key"]=="codepackage":
                    codepackages[sentence["expression"]]=write(sentence["code_segment"])
                elif sentence["key"]=="usecodepackage":
                    for codes in codepackages[sentence["expression"]]:
                        file_line.append(codes)
                elif sentence["key"]=="if" and sentence["expression"]==False:
                    if_and_else.append(sentence["name"])
                elif sentence["key"]=="if" and sentence["expression"]:
                    for codes in write(sentence["code_segment"]):
                        file_line.append(codes)
                elif sentence["key"]=="else" and sentence["name"] in if_and_else:
                    for codes in write(sentence["code_segment"]):
                        file_line.append(codes)
                elif sentence["key"]=="while":
                    while sentence["expression"]:
                        for codes in write(sentence["code_segment"]):
                            file_line.append(codes)
                        sentence["expression"]=eval(sentence["name"])
        except:
            print(f"第{line_falg}行出现错误")
            sys.exit()
    # if file_line[0]!="":
    # file_line[3]="call main"
    # file_line[4]="main:"
    # file_line[5]="    xor ax,ax"
    # file_line[6]="    mov ds,ax"
    # file_line[7]="    mov es,ax"
    # else:
    #     for i in range(0,5):
    #         file_line.pop(3)


    file_line[1]=include_list
    return file_line

