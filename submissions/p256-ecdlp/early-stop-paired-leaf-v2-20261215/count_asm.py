import re,sys
for path in sys.argv[1:]:
    lines=open(path).read().splitlines()
    ins=[l for l in lines if re.match(r'\s+[a-z][a-z0-9.]*\s',l) and not l.strip().startswith('.')]
    print(path, len(ins))
    from collections import Counter
    print(Counter(l.strip().split()[0] for l in ins).most_common(12))
