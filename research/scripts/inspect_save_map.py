exec(open('work/inspect_save_words.py',encoding='utf-8-sig').read().split('for text in')[0])
for base in range(0x1800,0x1950,32):
 words=struct.unpack_from('<16H',v,base)
 print(hex(base),' '.join('%04X'%x for x in words))
