#!/usr/bin/env python3
"""Independent static verification of the Alpha45 event/dialogue pointer roots."""
from pathlib import Path
import argparse, hashlib, json, zipfile

EN_SHA = "aa330a620d0091b82cccd22c2ac7580c8b78edae85a2f7076fafa918e697eb3b"
JP_SHA = "683f5755fdce9c073561d5907f9182884eb203d4e52f84488440dd8dd8223005"
ROOTS = {
 0x061AB6: ("1f5a59f11cf6d015fe", 0xFE, [(0x01C457,"0480b59a41c883",0x8C,0x9AB5,0x83C841)]),
 0x1A53BA: ("f70fff", 0xFF, [(0x10438D,"0480b9d341c883",0xB4,0xD3B9,0x83C841)]),
 0x1B538C: ("020201018ff7e6faf8ff", 0xFF, [(0x102ACF,"03808bd3a1c883",0xB6,0xD38B,0x83C8A1)]),
 0x2DB3C7: ("003f81f71b06003e30eee0fe", 0xFE, [
  (0x1032A3,"0100c6b36dc883",0xDB,0xB3C6,0x83C86D),
  (0x1032AA,"0180c6b36dc883",0xDB,0xB3C6,0x83C86D),
  (0x1032B1,"0100c7b36dc883",0xDB,0xB3C7,0x83C86D),
  (0x1032B8,"0180c7b36dc883",0xDB,0xB3C7,0x83C86D)])
}
def read_rom(path):
 p=Path(path)
 if p.suffix.lower()==".zip":
  with zipfile.ZipFile(p) as z:
   names=[n for n in z.namelist() if n.lower().endswith((".sfc",".smc"))]
   if len(names)!=1: raise ValueError(f"{p}: expected one ROM")
   return z.read(names[0])
 return p.read_bytes()
def cpu_to_pc(cpu):
 bank,addr=cpu>>16,cpu&0xffff
 if addr<0x8000 or bank in (0x7e,0x7f): raise ValueError(f"invalid LoROM address {cpu:06X}")
 return (bank&0x7f)*0x8000+(addr&0x7fff)
def descriptor_ok(rom,pos):
 b=rom[pos:pos+7]
 if len(b)!=7 or not 1<=b[0]<=0x20 or b[1] not in (0,0x80): return False
 asset=int.from_bytes(b[4:7],"little")
 try: pc=cpu_to_pc(asset)
 except ValueError: return False
 return asset>>16==0x83 and (asset&0xffff)>=0x8000 and 0x18000<=pc<0x20000
def main():
 ap=argparse.ArgumentParser()
 ap.add_argument("english_rom"); ap.add_argument("japanese_rom"); ap.add_argument("--output")
 a=ap.parse_args(); en=read_rom(a.english_rom); jp=read_rom(a.japanese_rom)
 eh=hashlib.sha256(en).hexdigest(); jh=hashlib.sha256(jp).hexdigest()
 assert eh==EN_SHA and jh==JP_SHA
 assert len(en)==0x400000 and len(jp)==0x300000
 entries=[]; targets=set()
 for p in range(0x2e1c8,0x2e786-13):
  if en[p:p+2]==b"\\xAD\\x90":
   ptr=int.from_bytes(en[p+2:p+5],"little")
   entries.append(ptr)
   if ptr: targets.add(cpu_to_pc(ptr))
 arrays=[]
 for start in sorted(targets):
  pos=start; count=0
  while pos+7<=len(en) and descriptor_ok(en,pos): count+=1; pos+=7
  if count: arrays.append((start,count))
 pos=0x1c307; extra=0
 while pos+7<=len(en) and descriptor_ok(en,pos): extra+=1; pos+=7
 assert len(entries)==102 and sum(bool(x) for x in entries)==86
 assert len(targets)==53 and len(arrays)==42 and sum(n for _,n in arrays)==490
 assert extra==97
 roots={}
 for root,(raw_hex,term,refs) in ROOTS.items():
  marker=root-1; raw=en[root:root+len(bytes.fromhex(raw_hex))]
  assert en[marker]==0x0f and raw.hex()==raw_hex and raw[-1]==term
  found=[]
  for record,record_hex,bank,ptr,sprite in refs:
   b=en[record:record+7]
   assert b.hex()==record_hex and int.from_bytes(b[2:4],"little")==ptr
   assert int.from_bytes(b[4:7],"little")==sprite
   target=cpu_to_pc((bank<<16)|ptr)
   assert target in (marker,root)
   found.append({"record":f"{record:06X}","descriptor_hex":b.hex(),
    "text_target":f"{target:06X}","sprite_pointer":f"{sprite:06X}"})
  roots[f"D{root:06X}"]={"marker":f"{marker:06X}","raw_hex":raw.hex(),
    "terminator":f"{term:02X}","references":found}
 result={"passed":True,"english_sha256":eh,"japanese_sha256":jh,
  "map_table":{"entries":len(entries),"nonzero_pointers":sum(bool(x) for x in entries),
   "unique_targets":len(targets),"arrays":len(arrays),"descriptors":sum(n for _,n in arrays)},
  "additional_array":{"offset":"01C307","descriptors":extra},
  "totals_including_additional_array":{"arrays":len(arrays)+1,"descriptors":sum(n for _,n in arrays)+extra},
  "verified_roots":roots,
  "runtime_emulation":"NOT RUN: no Mesen/Mesen-agent executable or Mesen savestate available."}
 out=json.dumps(result,ensure_ascii=False,indent=2)+"\\n"
 if a.output: Path(a.output).write_text(out,encoding="utf-8")
 print(out,end="")
if __name__=="__main__": main()
