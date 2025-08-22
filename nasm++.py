from Token.token import token
from write.WMA import write
from WorkNeed._init_ import find_start,find_last,chenge_sth
import os,sys,logging
import argparse,json
confings=''
with open("confing/nasmpp.json",'r') as confing:
    confings=json.loads(confing.read())
#创建命令行参数解释器
parse_com=argparse.ArgumentParser()
#添加参数
parse_com.add_argument("file",type=str,help='源文件')
parse_com.add_argument("--out",type=str,help='输出路径')

argv=parse_com.parse_args()
#日志初始化
logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)

file_handler = logging.FileHandler('logs/asmpp.log')
file_handler.setLevel(logging.DEBUG)

console_handler = logging.StreamHandler()
console_handler.setLevel(logging.WARNING)

formatter = logging.Formatter('%(levelname)s - %(asctime)s - %(message)s')
file_handler.setFormatter(formatter)
console_handler.setFormatter(formatter)

logger.addHandler(file_handler)
logger.addHandler(console_handler)

include=[]#asm文件引入的存储
already=[]#已经导入的asmpp文件路径存储，避免重复引入
compilations_asm=''
#编译的包含处理
def compilations(filesss,name=0):
    global include,already

    try:
        file=write(token(open(filesss,"r",encoding="utf-8").read()))
        logger.info("文件:"+filesss+"读取成功")
    except :
        logger.error("文件:"+filesss+"不存在")
        return "error"
    for sen in file[1]:
        sen=chenge_sth(sen,'"','')
        sen=chenge_sth(sen,"'",'')
        if sen[find_last(sen,'.'):]==".asm" and (not (sen in already)) :
            try:
                include.append('\n'+open(sen,"r",encoding="utf-8").read()+'\n')
                already.append(sen)
            except:
                logger.error("包含文件不存在或运行错误")
                print("包含文件不存在或运行错误")
                return "error"
        elif sen[find_last(sen,'.'):]==".asmpp" and (not (sen in already)) :
            already.append(sen)
            try:
                with open(str(name)+".asmpp",'w') as nearpp:
                    nearpp.write(open(sen,"r",encoding="utf-8").read()+'\n')
                    nearpp.write(open(filesss,"r",encoding="utf-8").read())
            except :
                logger.error("包含文件或源文件不存在或运行错误")
                print("包含文件或源文件不存在或运行错误")
                return "error"
            
            file=compilations(str(name)+".asmpp",name+1)
            os.remove(str(name)+".asmpp")
       

    return file




def main_sys(common):
    global compilations_asm
    effect=0
    file_near=compilations(common.file)
    if file_near=="error":
        logger.error("文件中包含错误,原因未知")
        print("发生了未知错误,请转发日志寻求帮助")
        return "error"
    if common.file[find_last(common.file,'.'):]!=".asmpp":
        logger.error("文件类型错误:"+common.file+' 提取:'+common.file[find_last(common.out,'.'):])
    if common.out!=None:
        if common.out[find_last(common.out,'.'):]==".asm":
            compilations_asm=common.out
        elif common.out[find_last(common.out,'.'):]==".bin":
            effect=1
            compilations_asm=common.out[:find_last(common.out,'.')]+".asm"
        logger.info("编写中转文件:"+compilations_asm)
        with open(compilations_asm,'w') as out:
            for i in include:
                out.write(i)
            nt=0
            while nt<len(file_near):
                if nt==1:
                    nt+=1
                    continue
                out.write(file_near[nt]+'\n')
                nt+=1
        if effect:
            logger.info("汇编中...汇编命令:"+confings["nasm"]+' '+compilations_asm+' -o '+common.out)
            os.system(confings["nasm"]+' '+compilations_asm+' -o '+common.out)
            os.remove(compilations_asm)
    elif common.out==None:
        compilations_asm=common.file[:find_last(common.file,'.')]+'.asm'
        compilations_bin=common.file[:find_last(common.file,'.')]+".bin"
        logger.info("编写中转文件:"+compilations_asm)
        with open(compilations_asm,'w') as out:
            for i in include:
                out.write(i)
            nt=0
            while nt<len(file_near):
                if nt==1:
                    nt+=1
                    continue
                out.write(file_near[nt]+'\n')
                nt+=1
        logger.info("汇编中...汇编命令:"+confings["nasm"]+' '+compilations_asm+' -o '+compilations_bin)
        os.system(confings["nasm"]+' '+compilations_asm+' -o '+compilations_bin)
        logger.info("输出文件:"+compilations_bin)
        os.remove(compilations_asm)
        
if __name__=="__main__":
    main_sys(argv)