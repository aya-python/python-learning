def 洗成词(内容):
    空盒子 = []
    for x in 内容.lower().split():
        空盒子.append(x.strip(" !?,.:"))
    return 空盒子