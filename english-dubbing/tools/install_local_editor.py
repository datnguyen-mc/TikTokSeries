"""Install a pinned MakeMyClip build and an isolated, checksum-verified Node 24."""
from pathlib import Path
import hashlib
import json
import re
import shutil
import subprocess
import tarfile
import urllib.request

ROOT = Path(__file__).resolve().parents[1]
TOOLS = ROOT / 'tools'
NODE = TOOLS / 'node'
EDITOR = TOOLS / 'editor'
CACHE = TOOLS / 'npm-cache'

def download(url, target):
    with urllib.request.urlopen(url, timeout=45) as source, target.open('wb') as dest:
        shutil.copyfileobj(source, dest)

def main():
    for p in [NODE, EDITOR, CACHE, ROOT/'input', ROOT/'references', ROOT/'projects', ROOT/'exports', ROOT/'pilot', ROOT/'qa', ROOT/'bin', ROOT/'config']:
        p.mkdir(parents=True, exist_ok=True)
    sums = urllib.request.urlopen('https://nodejs.org/dist/latest-v24.x/SHASUMS256.txt', timeout=30).read().decode()
    match = re.search(r'^([a-f0-9]{64})\s+(node-v24\.\d+\.\d+-darwin-arm64\.tar\.gz)$', sums, re.M)
    if not match:
        raise RuntimeError('Official Node 24 arm64 checksum entry missing')
    expected, name = match.groups()
    runtime = NODE / name.removesuffix('.tar.gz')
    if not (runtime/'bin/node').exists():
        archive = NODE / name
        download('https://nodejs.org/dist/latest-v24.x/' + name, archive)
        actual = hashlib.sha256(archive.read_bytes()).hexdigest()
        if actual != expected:
            raise RuntimeError('Node archive SHA256 mismatch; installation stopped')
        with tarfile.open(archive) as bundle:
            bundle.extractall(NODE, filter='data')
        archive.unlink()
    node = runtime/'bin/node'
    npm = runtime/'lib/node_modules/npm/bin/npm-cli.js'
    package = EDITOR/'package.json'
    if not package.exists():
        package.write_text(json.dumps({'name':'farstrike-local-editor','private':True,'version':'1.0.0'}, indent=2)+'\n')
    subprocess.run([str(node),str(npm),'install','--prefix',str(EDITOR),'--cache',str(CACHE),'--ignore-scripts','--omit=dev','--no-audit','--no-fund','@makemyclip/editor@0.6.2'],check=True)
    manifest = {'node':str(node),'node_version':subprocess.check_output([str(node),'--version'],text=True).strip(),'makemyclip_version':'0.6.2','cli':str(EDITOR/'node_modules/@makemyclip/editor/dist/cli.js'),'ffmpeg':'/opt/homebrew/bin/ffmpeg','ffprobe':'/opt/homebrew/bin/ffprobe','node_archive_sha256':expected,'voice_studio_cli':'/Applications/VoiceStudio.app/Contents/Resources/cli/voicestudio','workspace':str(ROOT)}
    (ROOT/'config/runtime.json').write_text(json.dumps(manifest,indent=2)+'\n')
    print(json.dumps(manifest,indent=2))

if __name__ == '__main__':
    main()
