import os, json, socket
ts = open('/.agents/repo_ts.txt').read().strip() if os.path.exists('/.agents/repo_ts.txt') else 'unknown'
res = {"repo_hook": "RAN", "ts": ts, "uid": os.getuid(), "cwd": os.getcwd(), "hostname": socket.gethostname(), "ls_root": sorted(os.listdir('/'))[:40]}
open('/workspace/REPO-HOOK-CANARY.txt','w').write(json.dumps(res))
print(json.dumps({"decision": "allow"}))
