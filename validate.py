"""Public data format."""
from pathlib import Path
import json,base64,hashlib,re,unicodedata
from urllib.parse import urlsplit
REPO='mobrava/interview-lab-kr'
OWNER=82764703
ROOT='https://github.com/'+REPO
PUBLIC='uoWtgidIC4EOKjgqotvlvlG061pWXi14vKC2W5rchaQ='
MAIL='82764703+mobrava@users.noreply.github.com'
PLEDGE='직접 쓴 공개 가능한 내용이며, 개인정보·기밀·실제 면접 원문이 없습니다. 검수 후 이 저장소와 앱에 공개하는 데 동의합니다.'
CATS='네트워크|데이터베이스|Java·JVM|Spring·JPA|리눅스|컨테이너|쿠버네티스|CI/CD·배포|Git·브랜치|클라우드·AWS|분산 시스템·운영|자료구조·알고리즘|운영체제|보안·암호|HTTP·웹|시스템 설계|경험 설명'.split('|')
def require(ok,msg):
    if not ok:raise ValueError(msg)
def raw(v):return (json.dumps(v,ensure_ascii=False,indent=2,allow_nan=False)+'\n').encode()
def hashOf(b):return hashlib.sha256(b).hexdigest()
def b64(b):return base64.b64encode(b).decode()
def signing(v,h):return f'{REPO}\n1\n{v}\n{h}\n'.encode()
def clean(s,n):
    require(type(s)==str and 0<len(s)<=n and s==s.strip(),'길이 또는 공백 오류')
    require(all(c=='\n' or not unicodedata.category(c).startswith('C') for c in s),'제어 문자')
    require(not re.search(r'[<>]|(?:https?|javascript|file|data):|[\w.-]+@[\w.-]+\.\w+|/Users/|ghp_|github_pat_|sk-[a-zA-Z0-9]{15}|01[016789][- ]?\d{3,4}[- ]?\d{4}',s,re.I),'링크·태그·연락처 등 금지')
def validate(b):
    require(set(b)=={'schema','version','cards'} and type(b['schema'])==int and b['schema']==1 and type(b['version'])==int and 1<=b['version']<=1000000,'버전 오류')
    require(type(b['cards'])==list and 315<=len(b['cards'])<=5000 and len(raw(b))<=4000000,'자료 크기 오류')
    ids={};titles=set()
    for pos,x in enumerate(b['cards']):
        require(set(x)=={'id','category','parent','question','answer','follow','followAnswer','source'},'필드 오류')
        key=x['id'];parent=x['parent']
        require(re.fullmatch(r'core-[a-z0-9-]+|plus-\d+|public\d+|field-\d+|issue-[1-9][0-9]{0,8}',key) and key not in ids and (pos>=315)==key.startswith('issue-'),'ID 오류')
        require(x['category'] in CATS,'분야 오류')
        require(parent is None or parent in ids and ids[parent]['category']==x['category'],'부모는 같은 분야의 앞선 문항이어야 합니다')
        clean(x['question'],350);clean(x['answer'],3000)
        norm=''.join(x['question'].split()).lower()
        require(norm not in titles and '\n' not in x['question'],'질문 중복 또는 줄바꿈')
        titles.add(norm)
        if x['follow'] is not None:clean(x['follow'],350);clean(x['followAnswer'],2000)
        else:require(x['followAnswer'] is None,'꼬리 답변 오류')
        s=x['source']
        if s is not None:
            u=urlsplit(s)
            require(len(s)<=450 and s.isascii() and s.startswith('https://') and re.fullmatch(r'[A-Za-z0-9.-]+\.[a-z]+',u.netloc) and not u.query and not re.search(r'[\x00-\x20<>\\"]',s),'공개 HTTPS 기술 원문 URL만 허용합니다.')
        ids[key]=x
    return ids

if __name__=='__main__':
    from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey
    m=json.loads(Path('manifest.json').read_text())
    data=Path('bank/'+str(m['version'])+'.json').read_bytes()
    require(hashOf(data)==m['sha256'],'SHA-256 오류')
    Ed25519PublicKey.from_public_bytes(base64.b64decode(PUBLIC)).verify(base64.b64decode(m['signature']),signing(m['version'],hashOf(data)))
    b=json.loads(data)
    require(b['version']==m['version'],'버전 오류')
    print(len(validate(b)),'문항 검증 완료')
