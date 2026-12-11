import zipfile, sys, os, re
src, dst = sys.argv[1], sys.argv[2]
os.makedirs(dst, exist_ok=True)
z = zipfile.ZipFile(src); n = 0
for i in z.infolist():
    m = re.match(r'^(\d\d-[A-E]\d)\.mp4$', os.path.basename(i.filename))
    if not m: continue
    tmp = os.path.join(dst, '.tmp_' + m.group(1) + '.mp4')
    with z.open(i) as f, open(tmp, 'wb') as g: g.write(f.read())
    os.rename(tmp, os.path.join(dst, m.group(1) + '.mp4')); n += 1
print('extracted', n, 'bad', z.testzip())
