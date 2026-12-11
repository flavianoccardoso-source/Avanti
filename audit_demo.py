"""Minimal local synthetic gate demonstrator; no external actions or model calls."""
import hashlib, json

def digest(obj):
    return hashlib.sha256(json.dumps(obj,sort_keys=True,separators=(',',':')).encode()).hexdigest()

def can_execute(task, approval):
    return (approval.get('decision') == 'approve' and
            approval.get('task_hash') == digest(task) and
            approval.get('actor') == task.get('owner') and
            task.get('action') in task.get('allowed_actions',[]) and
            task.get('data_class') == 'synthetic')

def append(log, event):
    item = {'previous': log[-1]['hash'] if log else 'GENESIS', 'event': event}
    item['hash'] = digest(item)
    log.append(item)

def verify(log):
    prior = 'GENESIS'
    for item in log:
        if item['previous'] != prior or digest({k:v for k,v in item.items() if k!='hash'}) != item['hash']:
            return False
        prior = item['hash']
    return True

if __name__ == '__main__':
    task = {'id':'demo-01','owner':'human-demo','action':'export-local','allowed_actions':['export-local'],'data_class':'synthetic','revision':1}
    approval = {'actor':'human-demo','decision':'approve','task_hash':digest(task)}
    checks = {'valid approval':can_execute(task,approval), 'missing approval denied':not can_execute(task,{}), 'changed task denied':not can_execute(dict(task,revision=2),approval), 'wrong actor denied':not can_execute(task,dict(approval,actor='agent')), 'restricted data denied':not can_execute(dict(task,data_class='private'),dict(approval,task_hash=digest(dict(task,data_class='private')))), 'out-of-scope denied':not can_execute(dict(task,action='send-email'),dict(approval,task_hash=digest(dict(task,action='send-email'))))}
    log=[]; append(log,{'type':'synthetic_task','task_hash':digest(task)}); append(log,{'type':'gate','allowed':can_execute(task,approval)})
    checks['chain verifies']=verify(log); log[0]['event']['type']='modified'; checks['tampering detected']=not verify(log)
    print(json.dumps(checks,indent=2)); assert all(checks.values())
