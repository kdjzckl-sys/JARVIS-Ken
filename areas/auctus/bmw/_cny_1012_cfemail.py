import sys, re, urllib.request

UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36'


def decode(h):
    k = int(h[:2], 16)
    return ''.join(chr(int(h[i:i + 2], 16) ^ k) for i in range(2, len(h), 2))


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
    for url in sys.argv[1:]:
        req = urllib.request.Request(url, headers={'User-Agent': UA})
        body = urllib.request.urlopen(req, timeout=25).read().decode('utf-8', 'replace')
        found = set(re.findall(r'data-cfemail="([0-9a-fA-F]+)"', body)) | set(re.findall(r'email-protection#([0-9a-fA-F]+)', body))
        print(url)
        for h in sorted(found):
            print('  ', decode(h))
        for t in sorted(set(re.findall(r'tel:[^"\']+', body)))[:10]:
            print('  ', t)
