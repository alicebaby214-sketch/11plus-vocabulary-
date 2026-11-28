import json
from pathlib import Path
from nltk.corpus import wordnet as wn
words=Path('words.txt').read_text().split()
assert len(words)==len(set(words))==1000
aliases={'analyse':'analyze','organise':'organize','recognise':'recognize','realise':'realize','scrutinise':'scrutinize','utilise':'utilize','fulfil':'fulfill','honour':'honor','labour':'labor','favour':'favor','humour':'humor','sceptical':'skeptical','skilful':'skillful'}
out=[]
for i,w in enumerate(words):
    senses=wn.synsets(w) or wn.synsets(aliases.get(w,w.replace('ise','ize')))
    if not senses:
        raise ValueError('Missing dictionary entry: '+w)
    s=senses[0]
    synonyms=list(dict.fromkeys(l.name().replace('_',' ') for l in s.lemmas() if l.name().lower()!=w and l.name().lower()!=aliases.get(w,w)))
    antonyms=list(dict.fromkeys(a.name().replace('_',' ') for l in s.lemmas() for a in l.antonyms()))
    out.append(dict(word=w,pos={'n':'noun','v':'verb','a':'adjective','s':'adjective','r':'adverb'}[s.pos()],meaning=s.definition(),syn=synonyms,ant=antonyms,example=next(iter(s.examples()),''),level='Foundation' if i<500 else 'Intermediate' if i<800 else 'Advanced'))
Path('words.json').write_text(json.dumps(sorted(out,key=lambda x:x['word']),ensure_ascii=False))
