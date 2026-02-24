import urllib.request
import urllib.parse
import re
import json
import ssl

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

url = 'https://iptvtema.com:2083/login/?login_only=1'
data = urllib.parse.urlencode({'user': 'iptvtema', 'pass': 'AtesUmut2023*'}).encode()
req = urllib.request.Request(url, data=data, headers={'User-Agent': 'Mozilla/5.0'})

try:
    with urllib.request.urlopen(req, context=ctx, timeout=10) as resp:
        content = resp.read().decode('utf-8')
        token_match = re.search(r'\"security_token\":\"(cpsess\d+)\"', content)
        if token_match:
            token = token_match.group(1)
            
            url_features = f'https://iptvtema.com:2083/{token}/json-api/cpanel?cpanel_jsonapi_user=iptvtema&cpanel_jsonapi_apiversion=2&cpanel_jsonapi_module=Features&cpanel_jsonapi_func=listfeatures'
            req_feat = urllib.request.Request(url_features, headers={'User-Agent': 'Mozilla/5.0'})
            try:
                with urllib.request.urlopen(req_feat, context=ctx) as rfeat:
                    feat_data = json.loads(rfeat.read().decode())
                    features = feat_data.get('cpanelresult', {}).get('data', [])
                    python_feats = [f for f in features if 'python' in str(f).lower() or 'passenger' in str(f).lower() or 'litespeed' in str(f).lower()]
                    node_feats = [f for f in features if 'node' in str(f).lower()]
                    print('Python/Passenger Features:', python_feats)
                    print('Node/Other Features:', node_feats)
                    print('SSH Access:', [f for f in features if 'ssh' in str(f).lower()])
                    print('Terminal:', [f for f in features if 'terminal' in str(f).lower()])
            except Exception as ef:
                print('Feature listing failed', ef)
        else:
            print("Token not found. Login failed.")
except Exception as e:
    print('Login Error:', e)
