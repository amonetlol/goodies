import colorsys, re, html
env={}
for l in open('/home/pio/.config/themes/palettes/nord.env'):
    m=re.match(r"^([A-Z0-9_]+)=['\"]?([^'\"\n]*)",l)
    if m: env[m[1]]=m[2]
def hx(c): c=c.lstrip('#'); return tuple(int(c[i:i+2],16)/255 for i in (0,2,4))
def tohex(t): return '#'+''.join(f'{round(max(0,min(1,x))*255):02x}' for x in t)
def light(c,d):
    h,l,s=colorsys.rgb_to_hls(*hx(c)); return tohex(colorsys.hls_to_rgb(h,min(1,l+d),s))
def lum(c):
    f=lambda x: x/12.92 if x<=0.03928 else ((x+0.055)/1.055)**2.4
    r,g,b=map(f,hx(c)); return 0.2126*r+0.7152*g+0.0722*b
def cr(a,b): A,B=sorted([lum(a),lum(b)],reverse=True); return (A+0.05)/(B+0.05)
FAM=['BG','MANTLE','CRUST','SURFACE0','SURFACE1','INSENS','TC_SELBG','TC0']
def var(nome,d):
    v=dict(env); v['NOME']=nome
    for k in FAM: v[k]=light(env[k],d)
    v['TC_BG']=v['BG']; return v
V=[var('Nord (atual)',0),var('Nord +1 (um pouco mais claro)',0.06),var('Nord +2',0.12),var('Nord +3',0.18)]
snow=dict(env); snow.update(NOME='Nord Snow (claro, paleta oficial Snow Storm)',BG='#eceff4',MANTLE='#e5e9f0',CRUST='#d8dee9',SURFACE0='#d8dee9',
  SURFACE1='#c5ccd9',FG='#2e3440',SUBTEXT='#3b4252',DIM='#4c566a',ACCENT='#5e81ac',TC_BG='#eceff4',TC_FG='#2e3440',TC_SELBG='#d8dee9',
  TC_SELFG='#2e3440',TC_CURTXT='#eceff4',TC8='#4c566a',TC9='#a54e57',TC10='#3f7a2c',TC11='#8a6810',TC12='#4c6f9c',TC13='#874f82',TC14='#2f7f8c',TC15='#3b4252',TC0='#3b4252',TC1='#bf616a',TC2='#4f8a3a',TC3='#a07a1e',TC4='#5e81ac',TC5='#9a5e94',TC6='#3f8f9c',TC7='#4c566a')
V.append(snow)
W,RH=1400,300; out=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{RH*len(V)+20}" font-family="JetBrainsMono Nerd Font" font-size="15">',f'<rect width="100%" height="100%" fill="#16181d"/>']
for i,v in enumerate(V):
    y0=10+i*RH; T=lambda x,y,s,c,w='normal',sz=15: out.append(f'<text x="{x}" y="{y}" fill="{c}" font-weight="{w}" font-size="{sz}">{html.escape(s)}</text>')
    R=lambda x,y,w,h,c,r=0,st='': out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{c}" {st}/>')
    R(10,y0,W-20,RH-10,v['CRUST'],10)
    T(26,y0+26,f"{v['NOME']}",'#ffffff' if lum(v['CRUST'])<0.4 else '#111','bold',17)
    T(560,y0+26,f"fundo {v['BG']}  ·  contraste texto/fundo {cr(v['FG'],v['BG']):.1f}:1  ·  destaque/fundo {cr(v['ACCENT'],v['BG']):.1f}:1",v['SUBTEXT'] if lum(v['CRUST'])<0.4 else '#333',sz=13)
    # waybar (pílulas)
    by=y0+40; R(26,by,300,30,v['BG'],15); R(32,by+4,26,22,v['ACCENT'],11); T(40,by+20,'1',v['TC_CURTXT'] if 'TC_CURTXT' in v else '#000','bold')
    for j,t in enumerate('234'): T(72+j*24,by+20,t,v['ACCENT'],'bold')
    T(150,by+20,'kitty',v['ACCENT'],'bold'); R(560,by,280,30,v['BG'],15); T(590,by+20,'qua 02 dez  10:42',v['ACCENT'],'bold')
    R(1090,by,284,30,v['BG'],15); T(1110,by+20,'CPU 4%  RAM 31%  VOL 60%',v['ACCENT'],'bold')
    # terminal
    tx,ty,tw,th=26,y0+84,640,196; R(tx,ty,tw,th,v['TC_BG'],8,f'stroke="{v["ACCENT"]}" stroke-width="2"')
    L=[[('pio',v['TC2']),('@',v['FG']),('void',v['TC4']),(' ~/ORCA $ ',v['FG']),('ls',v['FG'])],
       [('Cachy/  ',v['TC4']),('Mult_PC/  ',v['TC4']),('build.sh  ',v['TC2']),('notas.md  ',v['FG']),('erro.log',v['TC1'])],
       [('# comentário em cor apagada',v['DIM'])],
       [('aviso: ',v['TC3']),('texto normal de terminal, lido o dia todo',v['FG'])]]
    for k,line in enumerate(L):
        x=tx+14
        for s,c in line: T(x,ty+26+k*22,s,c); x+=len(s)*9.05
    R(tx+14,ty+108,tw-28,22,v['TC_SELBG'],3); T(tx+20,ty+124,'linha selecionada',v['TC_SELFG'])
    for k in range(16):
        R(tx+14+k*38,ty+146,34,34,v[f'TC{k}'],4)
    # janela GTK
    gx,gy,gw,gh=690,y0+84,684,196; R(gx,gy,gw,gh,v['BG'],8); R(gx,gy,gw,36,v['MANTLE'],8); R(gx,gy+28,gw,8,v['MANTLE'])
    T(gx+gw/2-50,gy+24,'Arquivos',v['FG'],'bold'); R(gx,gy+36,170,gh-36,v['MANTLE']); 
    for k,s in enumerate(['Pasta pessoal','Documentos','Downloads','Imagens']):
        if k==0: R(gx+8,gy+44,154,26,v['ACCENT'],6)
        T(gx+18,gy+62+k*30,s,v['TC_CURTXT'] if k==0 else v['FG'])
    for k,(s,c) in enumerate([('Cachy','FG'),('ORCA','FG'),('rice-final.txt','FG'),('oculto','INSENS')]):
        R(gx+190,gy+48+k*34,24,24,v['SURFACE1'] if k<3 else v['SURFACE0'],4); T(gx+224,gy+66+k*34,s,v[c] if c!='INSENS' else v['DIM'])
    R(gx+gw-170,gy+gh-46,150,32,v['SURFACE0'],6); T(gx+gw-140,gy+gh-25,'Botão',v['FG'])
    R(gx+gw-330,gy+gh-46,150,32,v['ACCENT'],6); T(gx+gw-306,gy+gh-25,'Destacado',v['TC_CURTXT'],'bold')
out.append('</svg>'); open('nord.svg','w').write('\n'.join(out))
for v in V: print(f"{v['NOME']:<46} BG {v['BG']} MANTLE {v['MANTLE']} CRUST {v['CRUST']} SURFACE0 {v['SURFACE0']} contraste {cr(v['FG'],v['BG']):.1f}")
