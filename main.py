

       
def reserse_text(text):
    re_rext=''

    for i in range(len(text)-1,-1,-1):
        re_rext = re_rext + text[i]
    return re_rext
    
    
print(reserse_text("PROGRAMMING"))


