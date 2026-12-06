"""Notation Station in real Safari: on the Mac, or Mobile Safari in the iOS Simulator (iPhone / iPad).
Usage: check.py mac|iphone|ipad OUTDIR. Loads the live site, checks it starts and draws the sheet, plays (the
playhead moves), opens the File menu and the editor, keeps a song title over a reload (saved in the browser),
and has what Add to Home Screen needs. Writes OUTDIR/<kind>.json and screenshots."""
import json, os, sys, time, traceback
from selenium import webdriver
from selenium.webdriver.common.by import By

KIND, OUT = sys.argv[1], sys.argv[2]
URL = os.environ.get('NS_URL', 'https://notationstation.ca/')
os.makedirs(OUT, exist_ok=True)
r = {'kind': KIND, 'url': URL}

def make():
    o = webdriver.SafariOptions()
    if KIND != 'mac':
        o.set_capability('platformName', 'iOS')
        o.set_capability('safari:useSimulator', True)
        o.set_capability('safari:deviceType', 'iPhone' if KIND == 'iphone' else 'iPad')
        if os.environ.get('SIM_UDID'): o.set_capability('safari:deviceUDID', os.environ['SIM_UDID'])
    return webdriver.Safari(options=o)

def js(d, s): return d.execute_script(s)
def shot(d, n): d.save_screenshot(os.path.join(OUT, f'{KIND}_{n}.png'))

d = None
try:
    d = make()
    if KIND == 'mac': d.set_window_size(1440, 900)
    d.get(URL); time.sleep(8)
    js(d, "window.__errs=[];addEventListener('error',e=>__errs.push(String(e.message)));addEventListener('unhandledrejection',e=>__errs.push(String(e.reason)))")
    r['userAgent'] = js(d, 'return navigator.userAgent')
    r['version'] = js(d, "return document.getElementById('brandVer')?.textContent||''")
    r['viewport'] = js(d, 'return [innerWidth, innerHeight]')
    r['noteheads'] = js(d, "return document.querySelectorAll('#score .vf-notehead').length")
    r['webAudio'] = js(d, 'return !!(window.AudioContext||window.webkitAudioContext)')
    r['indexedDB'] = js(d, 'return !!window.indexedDB')
    r['serviceWorker'] = js(d, "return 'serviceWorker' in navigator && !!navigator.serviceWorker.controller")
    r['homeScreen'] = js(d, "return {manifest:!!document.querySelector('link[rel=manifest]'),appleIcon:!!document.querySelector('link[rel=apple-touch-icon]'),capable:!!document.querySelector('meta[name=apple-mobile-web-app-capable],meta[name=mobile-web-app-capable]')}")
    shot(d, '1_open')
    d.find_element(By.ID, 'play').click(); time.sleep(4)
    pos = lambda: js(d, "const l=document.querySelector('.tline');return l&&getComputedStyle(l).display!=='none'?Math.round(l.getBoundingClientRect().left):-1")
    a = pos(); time.sleep(1.2); b = pos()
    r['playhead'] = {'shown': a >= 0, 'moved': a >= 0 and b != a, 'x': [a, b]}
    r['notesLit'] = js(d, "return document.querySelectorAll('#score .vf-hl').length")
    shot(d, '2_playing')
    d.find_element(By.ID, 'play').click(); time.sleep(0.6)
    d.find_element(By.ID, 'fileBtn').click(); time.sleep(0.8)
    r['fileMenu'] = js(d, "return !document.getElementById('filePop').hidden")
    shot(d, '3_file_menu')
    d.find_element(By.ID, 'fileBtn').click(); time.sleep(0.4)
    r['editorHeight'] = js(d, "const e=document.querySelector('.editor');return e?Math.round(e.getBoundingClientRect().height):0")
    # saved in the browser: rename, reload, still there
    t = d.find_element(By.ID, 'title'); t.clear(); t.send_keys('Apple check song'); js(d, "document.getElementById('title').blur()"); time.sleep(2)
    d.refresh(); time.sleep(8)
    r['savedOverReload'] = js(d, "return document.getElementById('title').value") == 'Apple check song'
    r['serviceWorkerAfterReload'] = js(d, "return 'serviceWorker' in navigator && !!navigator.serviceWorker.controller")
    r['errors'] = js(d, 'return window.__errs')
    shot(d, '4_after_reload')
    r['ok'] = bool(r['noteheads'] and r['playhead']['moved'] and r['fileMenu'] and r['savedOverReload'] and not r['errors'])
except Exception:
    r['failed'] = traceback.format_exc()[-1500:]; r['ok'] = False
finally:
    if d:
        try: d.quit()
        except Exception: pass
json.dump(r, open(os.path.join(OUT, f'{KIND}.json'), 'w'), indent=1)
print(json.dumps(r, indent=1))
