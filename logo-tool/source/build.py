# Builds make_your_logo.html: python3 build.py <font v4 .mcm> <firmware source tree> <folder with tricky.ttf> <out.html>
import base64,subprocess,sys,os
font,tree,ttf,out=sys.argv[1:]; here=os.path.dirname(os.path.abspath(__file__))
subprocess.run(['clang-18','--target=wasm32','-Oz','-nostdlib','-ffreestanding','-I'+here+'/inc','-I'+tree+'/src/main','-Wl,--no-entry','-Wl,--strip-all']
 +['-Wl,--export='+f for f in('fontAt','cellsAt','readFont','isDysney','frame')]+[here+'/w.c',tree+'/src/main/osd/osd_logo_anim.c',tree+'/src/main/osd/osd_ouch.c','-o','/tmp/anim.wasm'],check=True)
src=open(font,newline='').read(); nl='\r\n' if '\r\n' in src else '\n'; L=src.split(); assert L[0]=='MAX7456' and len(L)==1+256*64
L=L[1:]; F=[bytes(int(x,2) for x in L[c*64:c*64+54]) for c in range(256)]
for a,b in((168,18),(169,119),(174,120),(238,121)): F[b]=F[a]; F[a]=b'\x55'*54
b=lambda x:base64.b64encode(x).decode(); rd=lambda p:open(p,'rb').read()
h=open(here+'/template.html').read()
for k,v in {'FONT':b(b''.join(F)),'WASM':b(rd('/tmp/anim.wasm')),'TTF':b(rd(ttf+'/tricky.ttf')),'TTFT':b(rd(ttf+'/trickytitle.ttf')),'INTERB':b(rd(here+'/inter-Bold.woff')),'INTER':b(rd(here+'/inter-Regular.woff')),'TITLEH':str(int.from_bytes(rd(here+'/title.png')[20:24],'big')),'TITLE':b(rd(here+'/title.png')),'NL':nl.replace('\r','\\r').replace('\n','\\n'),'END':(nl if src.endswith('\n') else '').replace('\r','\\r').replace('\n','\\n')}.items(): h=h.replace('@@'+k+'@@',v)
assert '@@' not in h; open(out,'w').write(h); print(len(h),'wasm',os.path.getsize('/tmp/anim.wasm'))
