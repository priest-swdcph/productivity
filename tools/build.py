#!/usr/bin/env python3
"""สร้าง docs/index.html (GitHub Pages) จาก app/Index.html (Apps Script)"""
import pathlib, re
root = pathlib.Path(__file__).resolve().parent.parent
src = (root / 'app/Index.html').read_text(encoding='utf-8')
fetch_call = """async function call(name,...args){
  if(!window.WARD_API_URL)throw new Error('ยังไม่ได้กำหนด URL ฐานข้อมูล');
  const response=await fetch(window.WARD_API_URL,{method:'POST',headers:{'Content-Type':'text/plain;charset=utf-8'},body:JSON.stringify({method:name,args}),redirect:'follow'});
  if(!response.ok)throw new Error('เชื่อมต่อฐานข้อมูลไม่สำเร็จ');
  const payload=await response.json();
  if(!payload.ok)throw new Error(payload.error||'ดำเนินการไม่สำเร็จ');
  return payload.result;
}"""
out, n = re.subn(r'/\* call:start \*/.*?/\* call:end \*/', lambda m: fetch_call, src, flags=re.S)
assert n == 1
out = re.sub(r'<link rel="icon"[^>]*>', '<link rel="icon" type="image/svg+xml" href="./favicon.svg">', out)
out = out.replace('<script>\nconst $=', '<script src="./config.js"></script>\n<script>\nconst $=')
(root / 'docs/index.html').write_text(out, encoding='utf-8')
