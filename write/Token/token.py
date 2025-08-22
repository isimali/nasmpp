ast="""
include[]
loading[@地址@]
codepackage[@name@]{@code_segment@};
usecodepackage[@name@];
set[@name@] @data@;
if[@name@](@expression@){@code_segment@};
else[@name@]{@code_segment@};
while(@expression@){@code_segment@};
compilation[@code_segment@];
find[@location@]
print[@data@]"""
from WorkNeed._init_ import find_start,find_last
def segmentation(content,char):
    o=0

    analysis=[]
    sentence=''
    state=False
    for bety in content:

        try:
            lingshi=content[o+1]
        except:
            lingshi='over'
        if bety=='''"''' or bety=="""'""":
            state=not state
        if bety==char and not state and lingshi!='#':
            analysis.append(sentence)
            sentence=''
        elif not state and bety!='\n' and bety!=' ' and bety!='\t' and bety!='#':
            sentence+=bety
        elif state:
            sentence+=bety
        o+=1
    return analysis
def token(file_read):
    fixed_characters=['if','set','while','codepackage','usecodepackage','compilation','else',"calculation"]
    var_dis={}
    content=file_read
    analysis=segmentation(content,';')
    word=''
    compass=[]
    name=''
    for sentence in analysis:
        sentence_analysis=[]
        if find_start(sentence,"(")!='null':
            expression=eval(sentence[find_start(sentence,"(")+1:find_start(sentence,"{")-1])

        elif find_start(sentence,"[")!='null':

            expression=sentence[find_start(sentence,"[")+1:find_start(sentence,"]")]
        if find_start(sentence,"[")!='null':
            name=sentence[find_start(sentence,"[")+1:find_start(sentence,"]")]
        else:
            expression=True
        code_segment=""
        if find_start(sentence,"{")!='null':
            code_segment=sentence[find_start(sentence,"{")+1:find_last(sentence,"}")]
            code_segment_over=token(code_segment)
        else:
            code_segment_over=[]

        for char in sentence:
            if char!="(" and char!="{" and char!=" " and char!='[':
                word+=char
            elif word=="calculation":

                compass.append({"key":word,"expression":expression,"code_segment":code_segment,"name":name})
                exec(expression)
                word=''
                name=''
                break
            elif word=='find':
                code_segment=sentence[find_start(sentence,"]")+1:]
                compass.append({"key":word,"expression":expression,"code_segment":code_segment,"name":name})
                word=''
                name=''
                break
            elif word=='set_str':
                code_segment=sentence[find_start(sentence,"]")+1:]
                compass.append({"key":word,"expression":expression,"code_segment":code_segment,"name":name})
                globals()[expression]=code_segment
                var_dis[expression]=code_segment
                word=''
                name=''
                break
            elif 'set_number_' in word:
                code_segment=sentence[find_start(sentence,"]")+1:]
                compass.append({"key":word,"expression":expression,"code_segment":code_segment,"name":name})
                globals()[expression]=int(code_segment)
                var_dis[expression]=int(code_segment)
                word=''
                name=''
                break
            elif word=="while":
                name=sentence[find_start(sentence,"(")+1:find_start(sentence,"{")-1]
                compass.append({"key":word,"expression":expression,"code_segment":code_segment_over,"name":name})
                word=''
                name=''
                break
            else:
                compass.append({"key":word,"expression":expression,"code_segment":code_segment_over,"name":name})
                word=''
                name=''
                break
    syntax=[]
    return compass

