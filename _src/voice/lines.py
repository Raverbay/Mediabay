import re,json,html
B=open('/home/claude/mediabay/_src/build.py').read(); T=open('/home/claude/mediabay/site/talk.js').read()
un=lambda s:s.replace("\\'","'")
L=[]  # room, it, en
W={'accoglienza':'hall'}
for m in re.finditer(r'\{stop\(\d,"(\w+)",\("[^"]*","[^"]*"\),\("([^"]*)","([^"]*)"\),\("([^"]*)","([^"]*)"\),\("([^"]*)","([^"]*)"\)',B): 
    r=W.get(m[1],m[1]); L+=[(r,m[4],m[5]),(r,m[6],m[7])]
sec=T[T.index('const HELLO'):T.index('// [id, words')]
for m in re.finditer(r"(\w+): \['((?:[^'\\]|\\.)*)', '((?:[^'\\]|\\.)*)'\]",sec): L.append((m[1],un(m[2]),un(m[3])))
g=T[T.index('const G = ['):T.index('const R = {')]; rr=T[T.index('const R = {'):T.index('const FIRST')]
item=r"\['\w+', '(?:[^'\\]|\\.)*', '(?:[^'\\]|\\.)*', '((?:[^'\\]|\\.)*)', '(?:[^'\\]|\\.)*', '((?:[^'\\]|\\.)*)'\]"
G=[(un(m[1]),un(m[2])) for m in re.finditer(item,g)]
for b in re.split(r'\n    (?=\w+: \[)',rr)[1:]:
    r=b.split(':')[0].strip(); L+=[(r,un(m[1]),un(m[2])) for m in re.finditer(item,b)]
X=[(un(m[1]),un(m[2])) for m in re.finditer(r"L\('((?:[^'\\]|\\.)*)', '((?:[^'\\]|\\.)*)'\)",T) if 'Compila questa' in m[1] or 'Su questo pref' in m[1]]
ROOMS=['hall','ristorante','bar','negozio','bottega','studio','laboratorio','casa']
