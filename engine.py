import re, unicodedata
class HashTable:
    def __init__(self): self.buckets=[[] for _ in range(101)]
    def index(self,key):
        h=0
        for c in key: h=(31*h+ord(c))%101
        return h
    def put(self,key,value): self.buckets[self.index(key)].append((key,value))
    def get(self,key):
        for k,v in self.buckets[self.index(key)]:
            if k==key:return v
        return None

def normalize(s):
    s=unicodedata.normalize('NFKC',s).casefold().translate(str.maketrans({'ي':'ی','ك':'ک','ے':'ے','\u200c':' ','\u200d':' '}))
    return ' '.join(''.join(c for c in s if unicodedata.category(c)!='Mn').split())
RULES=[('Prize or reward',20,'won|free prize|cash prize|lottery|انعام|لاٹری|جیت لیا|inaam|inam|jeet liya|jeet gaye'),('Urgency',15,'immediately|urgent|act now|foran|fauran|jaldi|فوراً|فوری|جلدی|ابھی'),('Account threat',25,'account blocked|account will be blocked|account suspended|account band|account block|اکاؤنٹ بند|اکاونٹ بند|اکاؤنٹ بلاک'),('Sensitive information',35,'otp|password|pin code|cnic|شناختی کارڈ|او ٹی پی|پاس ورڈ|شناختی نمبر'),('Request or verification',15,'send|verify|claim|share|bhejein|bhejo|bhejen|batao|tasdeeq|بھیجیں|بھیجو|تصدیق|بتائیں'),('Payment demand',25,'processing fee|advance payment|transfer money|registration fee|paise bhejo|pese bhejo|فیس|رقم بھیجیں|پیسے بھیجیں')]
TABLE=HashTable(); MAX=1
for label,weight,words in RULES:
    for word in words.split('|'):
        key=normalize(word); TABLE.put(key,(label,weight)); MAX=max(MAX,len(key.split()))
def insertion_sort(items):
    for i in range(1,len(items)):
        x=items[i]; j=i-1
        while j>=0 and items[j]['weight']<x['weight']:
            items[j+1]=items[j]; j-=1
        items[j+1]=x
    return items

def analyze(message):
    if not isinstance(message,str) or not message.strip() or len(message)>5000: raise ValueError('Enter a message of 1–5000 characters.')
    tokens=re.findall(r'[^\W_]+',normalize(message)); found={}
    for i in range(len(tokens)):
        for n in range(1,min(MAX,len(tokens)-i)+1):
            phrase=' '.join(tokens[i:i+n]); rule=TABLE.get(phrase)
            if rule:
                label,w=rule
                if label not in found: found[label]={'label':label,'weight':w,'matches':[]}
                if phrase not in found[label]['matches']: found[label]['matches'].append(phrase)
    links=re.findall(r'https?://[^\s<>]+',message,re.I)
    if links: found['Link']={'label':'External link — verify destination','weight':15,'matches':links[:5]}
    hits=insertion_sort(list(found.values())); score=min(100,sum(x['weight'] for x in hits))
    return {'score':score,'level':'High risk' if score>=60 else 'Suspicious' if score>=25 else 'Low risk','hits':hits}

class Node:
    def __init__(self,value,next=None): self.value=value; self.next=next
class History:
    def __init__(self): self.head=None; self.stack=[]
    def add(self,value): self.head=Node(value,self.head); self.stack.append(self.head)
    def undo(self):
        if self.stack: self.stack.pop(); self.head=self.head.next
    def items(self):
        out=[]; node=self.head
        while node: out.append(node.value); node=node.next
        return out
