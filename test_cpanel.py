import urllib.request
import urllib.parse
import re

url = 'https://iptvtema.com:2083/login/?login_only=1'
data = urllib.parse.urlencode({'user': 'iptvtema', 'pass': 'AtesUmut2023*'}).encode()
req = urllib.request.Request(url, data=data, headers={'User-Agent': 'Mozilla/5.0'})

try:
    with urllib.request.urlopen(req, timeout=10) as resp:
        content = resp.read().decode('utf-8')
        if 'security_token' in content:
            print('Login Successful!')
            token_match = re.search(r'\"security_token\":\"(cpsess\d+)\"', content)
            if token_match:
                token = token_match.group(1)
                
                # Check for Setup Python App capability
                url2 = f'https://iptvtema.com:2083/{token}/execute/LangPython/get_app_config'
                req2 = urllib.request.Request(url2, headers={'User-Agent': 'Mozilla/5.0'})
                try:
                    with urllib.request.urlopen(req2, timeout=10) as resp2:
                        print('Python App Config:', resp2.read().decode('utf-8')[:200])
                except Exception as e2:
                    print('Python App feature check failed:', e2)
        else:
            print('Login Failed')
except Exception as e:
    print('Error:', e)
