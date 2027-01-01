"""Build an offline Apple silicon app from the published 1.3.0 curriculum."""
from pathlib import Path
import hashlib, os, shutil, subprocess, plistlib, json

def run(*argv):
    subprocess.run(argv, check=True)

def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()

def fetch(name, url, sha):
    print("Fetching", name)
    run("curl", "-fsSL", "--retry", "4", "--output", name, url)
    if digest(name) != sha:
        raise ValueError("Unexpected checksum: " + name)

def patch(file, pairs):
    s = file.read_text()
    for before, after in pairs:
        if s.count(before) != 1:
            raise ValueError("Unexpected source: " + before)
        s = s.replace(before, after)
    file.write_text(s)

def adapt(res):
    src = res / "app"
    patch(src / "main.js", [
        ('const packed = app.isPackaged;', 'const packed = true; // This entry point only runs inside the Mac bundle.'),
        ("'python', 'python.exe'", "'python', 'bin', 'python3.13'"),
        ("['-I', '-u'", "['-I', '-B', '-u'"),
        ("Menu.setApplicationMenu(null);", """Menu.setApplicationMenu(Menu.buildFromTemplate([
      {role:'appMenu'}, {role:'editMenu'},
      {label:'显示', submenu:[{role:'togglefullscreen'},{role:'resetZoom'},{role:'zoomIn'},{role:'zoomOut'}]},
      {role:'windowMenu'}
    ]));"""),
        ("width: 1480, height: 920, minWidth: 1080", "width: 1400, height: 860, minWidth: 1024"),
    ])
    patch(src / 'ui/index.html', [('F5 运行。F11 全屏。', '⌘ Enter 运行。⌃ ⌘ F 全屏。')])
    patch(src / 'ui/bundle.js', [
        ('const q = `"${r.py}"`;', '''const quote = s => "'" + s.replaceAll("'", "'\\\\" + "''") + "'";
  const q = "cd " + quote(r.dir) + " && " + quote(r.py) + " -B";'''),
        ("PowerShell", "macOS 终端"),
        ('`& ${q} check.py`', '`${q} check.py`'),
        ('"python gpt2.py"', '`${q} gpt2.py`'),
        ('"pip install torch regex"', '"python3 -m pip install torch regex"'),
        ('"python check.py"', '"python3 check.py"'),
    ])

def build():
    fetch("desktop.exe", "https://github.com/ruyiandray-collab/gpt2-workshop/releases/download/v1.3.0/GPT2-Workshop-Setup.exe",
          "94edd0f4c78e6fc0156d1a32ac8cb1775ebdecdd0c541f8a867055629f17de54")
    # Unpack data only; no Windows executables are run or copied into the app.
    tool = shutil.which('7zz') or shutil.which('7z')
    if not tool:
        run("brew", "install", "sevenzip")
        tool = "7zz"
    run(tool, 'x', '-y', '-oextracted', 'desktop.exe')
    original = next(p.parent.parent for p in Path('extracted').rglob('gpt2_weights.bin') if p.parent.name=='engine')
    assert digest(original/'engine/gpt2_weights.bin') == 'b546b0bc6224a6bc60ee3bcd54afba63301cc230422c1c1d9e5cbe0151b05498'
    fetch("electron.zip", "https://github.com/electron/electron/releases/download/v45.8.3/electron-v45.8.3-darwin-arm64.zip",
          "84f1ec67f762bcdefc201c230cbbf289259e9e095ff7327094f6a3c9776a9cb2")
    run("ditto", "-x", "-k", "electron.zip", "shell")
    root = Path("image").resolve()
    root.mkdir()
    app = root / "手写 GPT-2.app"
    Path("shell/Electron.app").rename(app)
    c = app / "Contents"
    res = c / "Resources"
    (res / 'default_app.asar').unlink(missing_ok=True)
    for folder in ['app','engine']:
        shutil.copytree(original/folder, res/folder)
    assert json.loads((res/'app/package.json').read_text())['version']=='1.3.0'
    for name in ['LICENSE-NamiGPT.txt','LICENSE-transformer-explainer.txt']:
        shutil.copy2(original.parent/name, res/name)
    for name in ['LICENSE','LICENSES.chromium.html']:
        shutil.copy2(Path('shell')/name, res/name)
    shutil.copy2(Path(os.environ['GITHUB_WORKSPACE'])/'THIRD-PARTY.txt', res/'THIRD-PARTY.txt')
    adapt(res)
    run('node','--check',res/'app/main.js')
    run('node','--check',res/'app/ui/bundle.js')
    info = c / "Info.plist"
    meta = plistlib.loads(info.read_bytes())
    (c/'MacOS/Electron').rename(c/'MacOS/GPT2-Workshop')
    meta.update(CFBundleExecutable='GPT2-Workshop', CFBundleIdentifier='io.github.ruyiandray-collab.gpt2workshop', CFBundleName='手写 GPT-2',
                CFBundleDisplayName='手写 GPT-2', CFBundleShortVersionString='1.3.0', CFBundleVersion='1.3.0',
                CFBundleIconFile='workshop.icns', LSMinimumSystemVersion='14.0')
    info.write_bytes(plistlib.dumps(meta))
    iconset=Path('workshop.iconset')
    iconset.mkdir()
    for n in (16,32,128,256,512):
        for scale,suffix in ((1,''),(2,'@2x')):
            run('sips','-Z',str(n*scale),res/'app/ui/icon.png','--out',iconset/f'icon_{n}x{n}{suffix}.png')
    run('iconutil','-c','icns',iconset,'-o',res/'workshop.icns')
    fetch("python.tgz","https://github.com/astral-sh/python-build-standalone/releases/download/20261215/cpython-3.13.18%2B20261215-aarch64-apple-darwin-install_only.tar.gz",
          "181427362c2020b901e316118aecf7f1c8960a5cba34981c597e2dde35b01793")
    run('tar','-xzf','python.tgz','-C',res)
    py = res/'python/bin/python3.13'
    run(py, '-I','-B','-m','pip','install','--only-binary=:all:','--no-compile','--no-cache-dir','--disable-pip-version-check','torch==2.16.0','regex==2026.12.32')
    # Generated command wrappers embed the CI path; the app uses python -m only.
    for f in (res/'python/bin').iterdir():
        if f.is_file() and not f.is_symlink() and f.read_bytes()[:2]==b'#!':
            f.unlink()
    print("Checking Mach-O files and applying ad hoc signatures")
    for f in (res/'python').rglob('*'):
        if f.is_symlink():
            if not f.exists():
                print('Remove dangling build link', f)
                f.unlink()
                continue
            if not f.resolve().is_relative_to((res/'python').resolve()):
                raise ValueError(f)
        elif f.is_file() and (f.suffix in ('.so','.dylib') or f==py):
            run('codesign','--force','--sign','-','--timestamp=none',f)
    for f in app.rglob('*'):
        if f.is_symlink() and not f.exists():
            raise OSError('Missing link target: ' + str(f))
    run(py,'-I','-B','-c','import torch,regex;print(torch.__version__,torch.tensor([42]))')
    run('codesign','--force','--deep','--sign','-','--timestamp=none',app)
    run('codesign','--verify','--deep','--strict','--verbose=4',app)
    (root/'Applications').symlink_to('/Applications')
    run('hdiutil','create','-volname','GPT2 Workshop','-fs','HFS+','-format','UDZO','-srcfolder',root,'GPT2-Workshop-arm64.dmg')

if __name__=='__main__':
    build()
