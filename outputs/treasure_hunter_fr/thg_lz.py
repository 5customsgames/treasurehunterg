"""Native THG LZ stream: literal1..127, copy3..130 distance1..256, zero end."""
def decompress(data,offset=0,limit=32768):
 start=offset;out=bytearray()
 while True:
  if offset>=len(data):raise ValueError('Truncated command')
  command=data[offset];offset+=1
  if not command:return bytes(out),offset-start
  if command<128:
   if offset+command>len(data):raise ValueError('Truncated literal')
   out.extend(data[offset:offset+command]);offset+=command
  else:
   if offset>=len(data):raise ValueError('Truncated copy')
   distance=data[offset]+1;offset+=1
   if distance>len(out):raise ValueError('Invalid backward distance')
   for _ in range((command&127)+3):out.append(out[-distance])
  if len(out)>limit:raise ValueError('Output limit exceeded')
def compress(data):
 result=bytearray();literal=bytearray();i=0
 def flush():
  if literal:result.append(len(literal));result.extend(literal);literal.clear()
 while i<len(data):
  best=0;distance=0
  for d in range(1,min(256,i)+1):
   if data[i]!=data[i-d]:continue
   n=1
   while n<min(130,len(data)-i) and data[i+n]==data[i+n-d]:n+=1
   if n>best:best=n;distance=d
  if best>=3:
   flush();result.extend([128+best-3,distance-1]);i+=best
  else:
   literal.append(data[i]);i+=1
   if len(literal)==127:flush()
 flush();result.append(0);return bytes(result)

def compress_optimal(data):
 """Shortest valid stream, including literal packet costs and overlapping copies."""
 data=bytes(data);size=len(data);cost=[0]*(size+1);choice=[None]*size;cost[size]=1
 for i in range(size-1,-1,-1):
  best=10**9;pick=None
  for length in range(1,min(127,size-i)+1):
   value=1+length+cost[i+length]
   if value<best:best=value;pick=(length,0)
  maximum=0;distance=0;cap=min(130,size-i)
  if cap>=3:
   for d in range(1,min(256,i)+1):
    if data[i:i+3]!=data[i-d:i-d+3]:continue
    length=3
    while length<cap and data[i+length]==data[i+length-d]:length+=1
    if length>maximum:maximum=length;distance=d
    if maximum==cap:break
   for length in range(3,maximum+1):
    value=2+cost[i+length]
    if value<best:best=value;pick=(length,distance)
  cost[i]=best;choice[i]=pick
 out=bytearray();i=0
 while i<size:
  length,distance=choice[i]
  if distance:out.extend((128+length-3,distance-1))
  else:out.append(length);out.extend(data[i:i+length])
  i+=length
 out.append(0);assert len(out)==cost[0];return bytes(out)
