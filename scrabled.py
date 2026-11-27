key = (int(input()))
msg = input()
messages = []

def ScrambleIt(key,val):
    c = val[-key:]
    out = c+val[:len(val)-key]
    return out

while msg != '':
    scram = ScrambleIt(key,msg)
    messages.append(scram)
    msg = input()

for string in messages:
    print(string)
    



