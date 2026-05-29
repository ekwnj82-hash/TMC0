def parse_line(line):
    parts= line.split()
    paesed=[]
    for part in parts:
        if part.startswith("<") and part.endswith(">"):
            paesed.append(("INDENTIFIER", part[1:-1]))
        else:
            paesed.append(("COMMAND",part))
    return paesed
# 태스트
program = "MOV RTP <p1> ADD <10>"
for token in parse_line(program):
    print(token)