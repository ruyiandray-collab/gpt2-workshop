"""Validate the application with the relocated Python runtime, offline."""
from pathlib import Path
import json, subprocess, sys

res=Path(sys.argv[1])
exe=res/'python/bin/python3.13'
steps=json.loads((res/'engine/steps.json').read_text())
assert len(steps)==32
p=subprocess.Popen([exe,'-I','-B','-u','-X','utf8',res/'engine/engine.py'],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True,encoding="utf8")

def read():
    msg=p.stdout.readline()
    if not msg: raise RuntimeError('no engine output')
    return json.loads(msg)

def send(**event):
    p.stdin.write(json.dumps(event)+'\n')
    p.stdin.flush()

try:
    assert read()['ev']=='ready'
    send(cmd='help',id=1,fn='next',text='The capital of France is',k=5)
    result=read()
    assert result.get('data',{}).get('list'),result
    print('Real model candidates',result['data']['list'][:2])
    send(cmd='run',step='hello',code='print("Mac Python")\n')
    messages=[]
    while True:
        m=read()
        if m['ev']=='done':
            assert m['ok'],m
            break
        messages.append(m.get('text',''))
    assert 'Mac Python' in ''.join(messages)
    src=''
    for i,step in enumerate(steps,1):
        src+=step['src']
        send(cmd='run',step=step['id'],code=src)
        turns=0
        while True:
            m=read()
            if m['ev']=='input':
                assert i==32 and turns<2
                send(cmd='answer',text='hello' if not turns else 'bye')
                turns+=1
            if m['ev']=='done':
                assert m['ok'],m
                break
        print('step',i,step['id'],'ok')
    assert turns==2
finally:
    p.stdin.close()
    p.wait(timeout=10)
