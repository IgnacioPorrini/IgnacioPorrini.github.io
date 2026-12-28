#!/usr/bin/env python3
"""Imágenes de vista previa (og:image, 1200x630) de ignacioporrini.github.io y navegauy.github.io."""
import re,json,html,base64,sys,pathlib,importlib.util
P=pathlib.Path('/home/claude/ignacioporrini.github.io'); N=pathlib.Path('/home/claude/navegauy.github.io'); O=pathlib.Path('/home/claude/og')
F=O/'f/node_modules/@fontsource'
def face(fam,d,w): return f"@font-face{{font-family:'{fam}';font-weight:{w};src:url(file://{F}/{d}/files/{d}-latin-{w}-normal.woff2)}}"
CSS=face('BC','barlow-condensed',700)+face('SS','source-sans-3',400)+face('SS','source-sans-3',600)+face('PM','ibm-plex-mono',500)+'''
*{box-sizing:border-box;margin:0}body{width:1200px;height:630px;overflow:hidden;position:relative;font-family:SS}
.bg,.marco{position:absolute;inset:0}.t{position:absolute;left:84px;top:0;height:630px;width:600px;display:flex;flex-direction:column;justify-content:center}
.k{font:500 23px PM;margin-bottom:18px;letter-spacing:.01em}h1{font:700 100px/.95 BC;letter-spacing:-.005em;text-wrap:balance}
p{font:400 34px/1.28 SS;margin-top:24px;text-wrap:pretty}.u{font:500 21px PM;margin-top:30px}
.il{position:absolute;left:730px;top:115px;width:400px;height:400px}.il img{width:400px;height:400px;border-radius:64px;display:block}
.nav{background:#0E4F73;color:#fff}.nav .k{color:#F5B83D}.nav p{color:#DCEBF2}.nav .u{color:#9FC9DE}
.cla{background:#EEF3F2;color:#10262B}.cla .k{color:#1F7A4D}.cla h1{color:#0E4F73}.cla p{color:#33494f}.cla .u{color:#4D6469}
.pap{background:#F6F1E7;color:#2B2420}.pap .t{width:560px;left:64px}.pap .k{color:#A8481F}.pap p{color:#54483f}.pap .u{color:#7a6a5e}
.pap .foto{position:absolute;right:0;top:0;width:520px;height:630px;background-size:cover}.pap .il{left:730px}
.marca{display:flex;align-items:center;gap:16px;margin-bottom:24px;font:700 50px BC;color:#0E4F73}.marca svg{width:66px;height:66px}.marca b{color:#1F7A4D}
'''
s=(P/'carta-a-bordo.html').read_text(); C=json.loads(re.search(r'const COSTA_E5=(\[\[.*?\]\]);',s,re.S)[1])
import math
def costa(x0=-56.42,esc=1000,y0=-34.62):
    k=math.cos(math.radians(34.9)); d=''
    for r in C: d+='M'+'L'.join(f'{(r[i]/1e5-x0)*esc*k:.0f} {(y0-r[i+1]/1e5)*esc:.0f}' for i in range(0,len(r),2))+'Z'
    return d
D=costa()
def fondo(tierra,linea,op):
    g=''.join(f'<path d="M{x} 0V630"/>' for x in range(137,1200,137))+''.join(f'<path d="M0 {y}H1200"/>' for y in range(83,630,167))
    return f'<svg class="bg" viewBox="0 0 1200 630"><g stroke="{linea}" stroke-opacity="{op}" stroke-width="1.5" fill="none">{g}</g><path d="{D}" fill="{tierra}" stroke="{linea}" stroke-opacity="{op*1.5}" stroke-width="1.5"/></svg>'
def marco(a,b):  # borde graduado, como el de las cartas náuticas
    n=''; w,h=1200,630
    for i in range(20):
        c=a if i%2 else b; x=i*60; n+=f'<rect x="{x}" y="0" width="60" height="14" fill="{c}"/><rect x="{x}" y="{h-14}" width="60" height="14" fill="{c}"/>'
    for i in range(10):
        c=a if i%2 else b; y=14+i*60.2; n+=f'<rect x="0" y="{y}" width="14" height="60.2" fill="{c}"/><rect x="{w-14}" y="{y}" width="14" height="60.2" fill="{c}"/>'
    return f'<svg class="marco" viewBox="0 0 1200 630">{n}<rect x="14" y="14" width="1172" height="602" fill="none" stroke="{b}" stroke-width="2"/></svg>'
W,A,Z,G='#fff','#F5B83D','#9FD0EA','#2FA36B'
mar=lambda c=Z:f'<path d="M20 335q30-22 60 0t60 0 60 0 60 0 60 0 60 0" fill="none" stroke="{c}" stroke-width="9" stroke-linecap="round"/><path d="M80 370q30-22 60 0t60 0 60 0 60 0" fill="none" stroke="{c}" stroke-opacity=".55" stroke-width="9" stroke-linecap="round"/>'
def rosa(a=A,b=W,c=Z):
    r=''.join(f'<path d="M200 {24 if i%9 else 24}V{36 if i%9 else 50}" stroke="{c}" stroke-width="{3 if i%9 else 6}" transform="rotate({i*10} 200 200)"/>' for i in range(36))
    d=''.join(f'<path d="M200 95L214 186L200 200L186 186Z" fill="{c}" transform="rotate({q} 200 200)"/>' for q in (45,135,225,315))
    p=''.join(f'<path d="M200 58L200 200L176 176Z" fill="{a if q==0 else b}" transform="rotate({q} 200 200)"/><path d="M200 58L200 200L224 176Z" fill="{a if q==0 else b}" fill-opacity=".6" transform="rotate({q} 200 200)"/>' for q in (0,90,180,270))
    return f'<circle cx="200" cy="200" r="178" fill="none" stroke="{c}" stroke-width="4"/>{r}{d}{p}'
def velero(b=W,c=Z,a=A,m=Z): return f'<path d="M205 40V265H85Q170 170 205 40Z" fill="{b}"/><path d="M222 70V265H320Q280 160 222 70Z" fill="{c}"/><path d="M60 283H345L305 330H105Z" fill="{a}"/>'+mar(m)
opti=lambda x,y,e,n:f'<g transform="translate({x} {y}) scale({e})"><path d="M40 60L160 10L172 170H40Z" fill="{W}"/><path d="M40 20V195M40 170L160 10" stroke="{A}" stroke-width="7" stroke-linecap="round"/><path d="M5 192H190L172 232H25Z" fill="{Z}"/><text x="104" y="125" font-family="BC" font-weight="700" font-size="38" text-anchor="middle" fill="#0E4F73">{n}</text></g>'
clin=opti(8,60,1.0,'URU')+opti(205,105,.95,'')+mar()
boyas=f'<g transform="translate(0 -6)"><path d="M55 170H165V300H55Z" fill="#2FA36B"/><path d="M85 85H135V170H85Z" fill="none" stroke="#2FA36B" stroke-width="9"/><path d="M88 40H132V84H88Z" fill="#2FA36B"/><path d="M290 130L350 300H230Z" fill="#E2483B"/><path d="M290 150V95" stroke="#E2483B" stroke-width="9"/><path d="M290 36L320 92H260Z" fill="#E2483B"/></g>'+mar()
def gal(x,y,c,d,t): return f'<g transform="translate({x} {y})"><path d="M0 -8V118" stroke="{W}" stroke-width="7" stroke-linecap="round"/><path d="M4 0L150 45L4 90Z" fill="{c}"/>{d}</g>'
galls=gal(30,40,W,'<path d="M4 30L95 45L4 60Z" fill="#E2483B"/>','')+gal(220,75,A,'<circle cx="45" cy="45" r="19" fill="#0E4F73"/>','')+gal(30,200,G,'<path d="M4 0L78 23V67L4 90Z" fill="#fff"/>','')+gal(220,235,Z,'<path d="M30 8V82M4 45H140" stroke="#fff" stroke-width="13"/>','')
def grilla(ns): 
    return ''.join(f'<image href="file://{P}/apps/{n}/icon-512.png" x="{(i%2)*205+2}" y="{(i//2)*205+2}" width="190" height="190" clip-path="inset(0 round 34px)"/>' for i,n in enumerate(ns))
hoja=f'<g transform="rotate(-7 200 200)"><rect x="105" y="45" width="220" height="300" rx="8" fill="{Z}"/></g><g transform="rotate(4 200 200)"><rect x="80" y="50" width="225" height="305" rx="8" fill="{W}"/><g transform="translate(118 68) scale(.37)">{rosa("#E2483B","#0E4F73","#5C8AA3")}</g><path d="M108 245H278M108 275H278M108 305H220" stroke="#5C8AA3" stroke-width="9" stroke-linecap="round"/></g>'
salvav='<g transform="translate(200 200)"><circle r="128" fill="none" stroke="#fff" stroke-width="66"/>'+''.join(f'<path d="M-36 -156A160 160 0 0 1 36 -156L21 -93A95 95 0 0 0 -21 -93Z" fill="#E2483B" transform="rotate({q})"/>' for q in (45,135,225,315))+'</g>'
tripu=f'<g><circle cx="120" cy="225" r="21" fill="{W}"/><circle cx="255" cy="225" r="21" fill="{A}"/><path d="M90 290q0-42 30-42t30 42M225 290q0-42 30-42t30 42" fill="{W}"/><path d="M188 30V285" stroke="{W}" stroke-width="8"/><path d="M178 45V190H70Q150 130 178 45Z" fill="{Z}"/><path d="M200 60V190H300Q250 140 200 60Z" fill="{W}"/><path d="M45 283H360L320 328H95Z" fill="{G}"/></g>'+mar()
calen=lambda a,b,c,d:f'<rect x="50" y="70" width="300" height="280" rx="22" fill="{b}"/><path d="M50 145V92Q50 70 72 70H328Q350 70 350 92V145Z" fill="{a}"/><path d="M120 45V95M280 45V95" stroke="{d}" stroke-width="16" stroke-linecap="round"/>'+''.join(f'<rect x="{82+(i%4)*64}" y="{172+(i//4)*56}" width="44" height="38" rx="7" fill="{c if i!=6 else "#1F7A4D"}"/>' for i in range(12))
# Navegauy, sobre fondo claro
S,V='#0E4F73','#1F7A4D'
NI={'index':velero(S,'#6FA9C6',V,'#6FA9C6'),'aprender':velero(S,'#6FA9C6',V,'#6FA9C6'),'agenda':calen(S,'#fff','#C9DBE2','#10262B'),
'competir':f'<g transform="translate(-55 40) scale(.8)"><path d="M205 40V265H85Q170 170 205 40Z" fill="{S}"/><path d="M222 70V265H320Q280 160 222 70Z" fill="#6FA9C6"/><path d="M60 283H345L305 330H105Z" fill="{V}"/></g><path d="M330 175L382 300H278Z" fill="#E2703A"/><path d="M330 175V105" stroke="#10262B" stroke-width="7"/><path d="M333 105L395 124L333 146Z" fill="{S}"/>'+mar('#6FA9C6'),
'salir-al-agua':f'<path d="M20 270Q200 335 380 270Q200 215 20 270Z" fill="{V}"/><ellipse cx="200" cy="262" rx="46" ry="13" fill="#10262B"/><circle cx="200" cy="140" r="27" fill="{S}"/><path d="M165 262Q165 180 200 180T235 262Z" fill="{S}"/><path d="M80 130L320 235" stroke="#B45309" stroke-width="10" stroke-linecap="round"/><ellipse cx="72" cy="126" rx="38" ry="15" transform="rotate(24 72 126)" fill="#B45309"/><ellipse cx="328" cy="239" rx="38" ry="15" transform="rotate(24 328 239)" fill="#B45309"/>'+mar('#6FA9C6'),
'clubes':galls.replace(f'stroke="{W}" stroke-width="7"','stroke="#10262B" stroke-width="7"').replace(f'L4 90Z" fill="{W}"',f'L4 90Z" fill="{S}"').replace('#E2483B','#fff'),
'tiendas':salvav.replace('#fff',S).replace('#E2483B',A),
'para-profes':f'<rect x="35" y="55" width="330" height="225" rx="14" fill="{S}"/><path d="M120 280L85 360M280 280L315 360" stroke="#10262B" stroke-width="13" stroke-linecap="round"/><g fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"><path d="M80 235L140 150L215 215L290 115" stroke-dasharray="1 17"/><path d="M200 82V122M187 109L200 124L213 109"/></g><path d="M290 90L318 135H262Z" fill="{A}"/><path d="M62 246L98 246L80 222Z" fill="#fff"/>',
'sup':f'<path d="M30 300Q200 335 375 290Q360 318 200 326T30 300Z" fill="{V}"/><circle cx="185" cy="80" r="27" fill="{S}"/><path d="M160 120H212L222 205L205 300H183L186 220L165 300H143L155 205Z" fill="{S}"/><path d="M165 135L262 150" stroke="{S}" stroke-width="17" stroke-linecap="round"/><path d="M262 70V300" stroke="#B45309" stroke-width="9" stroke-linecap="round"/><ellipse cx="262" cy="315" rx="16" ry="38" fill="#B45309"/>'+mar('#6FA9C6')}
LOGO='<svg viewBox="0 0 56 56"><circle cx="28" cy="28" r="27" fill="#0E4F73"/><path d="M29 10V38H42Z" fill="#fff"/><path d="M27 15V38H16Z" fill="#fff" opacity=".75"/><path d="M12 41Q20 46 28 41T44 41" stroke="#fff" stroke-width="2.5" fill="none" stroke-linecap="round"/></svg>'
# Talleres
B1,B2,B3='#A8481F','#2F5D50','#E0A53A'
tejido='<g stroke-width="34" stroke-linecap="round">'+''.join(f'<path d="M{60+i*70} 40V360" stroke="{[B1,B3][i%2]}"/>' for i in range(5))+''.join(f'<path d="M{(40 if (i+j)%2==0 else 40)+j*70-12} {60+i*70}h{64}" stroke="{B2}"/>' if (i+j)%2==0 else '' for i in range(5) for j in range(5))+'</g>'
pent='<g stroke="#54483f" stroke-width="4">'+''.join(f'<path d="M0 {130+i*36}H400"/>' for i in range(5))+'</g>'
nota=lambda x,y,c:f'<ellipse cx="{x}" cy="{y}" rx="25" ry="18" transform="rotate(-20 {x} {y})" fill="{c}"/><path d="M{x+22} {y-6}V{y-118}" stroke="{c}" stroke-width="8"/>'
musica=pent+nota(60,256,B1)+nota(150,220,B2)+nota(240,184,B1)+nota(330,238,B3)+'<path d="M172 102L262 66" stroke="#2F5D50" stroke-width="18"/>'
tema=pent+nota(45,256,B1)+nota(120,238,B1)+nota(195,202,B2)+nota(270,220,B2)+nota(345,184,B3)+f'<path d="M67 138L142 120" stroke="{B1}" stroke-width="18"/><path d="M217 84L292 102" stroke="{B2}" stroke-width="18"/>'
uke=f'<g transform="rotate(28 200 200)"><path d="M183 20H217V190H183Z" fill="#54483f"/><path d="M174 -10H226V40H174Z" fill="{B1}"/><path d="M200 165C262 165 262 225 246 245C292 270 280 390 200 390S108 270 154 245C138 225 138 165 200 165Z" fill="{B3}"/><circle cx="200" cy="248" r="27" fill="#54483f"/><path d="M170 335H230" stroke="#54483f" stroke-width="12" stroke-linecap="round"/><path d="M190 20V335M197 20V335M204 20V335M211 20V335" stroke="#F6F1E7" stroke-width="2"/></g>'
web=f'<rect x="20" y="60" width="360" height="270" rx="18" fill="{W}"/><path d="M20 112V78Q20 60 38 60H362Q380 60 380 78V112Z" fill="{Z}"/><circle cx="48" cy="86" r="8" fill="#0E4F73"/><circle cx="74" cy="86" r="8" fill="#0E4F73"/><circle cx="100" cy="86" r="8" fill="#0E4F73"/><rect x="50" y="142" width="170" height="30" rx="6" fill="#0E4F73"/><path d="M58 200H205M58 228H205" stroke="#8FB2C4" stroke-width="11" stroke-linecap="round"/><rect x="50" y="258" width="110" height="40" rx="20" fill="{G}"/><rect x="245" y="142" width="105" height="156" rx="10" fill="{A}"/>'
luna=f'<path d="M250 50A150 150 0 1 0 350 270A125 125 0 0 1 250 50Z" fill="{A}"/>'+''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{W}"/>' for x,y,r in((330,90,9),(290,160,6),(370,170,7),(60,70,7)))
venta=f'<rect x="60" y="55" width="260" height="180" rx="14" fill="{Z}"/><rect x="100" y="110" width="260" height="200" rx="14" fill="{W}"/><path d="M100 150V124Q100 110 114 110H346Q360 110 360 124V150Z" fill="{G}"/><path d="M130 185H300M130 220H330M130 255H260" stroke="#8FB2C4" stroke-width="12" stroke-linecap="round"/>'
foco=f'<circle cx="200" cy="200" r="150" fill="none" stroke="{Z}" stroke-width="16"/><circle cx="200" cy="200" r="88" fill="none" stroke="{W}" stroke-width="16"/><circle cx="200" cy="200" r="32" fill="{A}"/>'
svg=lambda c:f'<svg viewBox="0 0 400 400" width="400" height="400" style="overflow:visible">{c}</svg>'
app=lambda n:f'<img src="file://{P}/apps/{n}/icon-512.png">'
VE='Escuela Itinerante · Montevideo'; AP='App gratis para el celular'
NAU={ # archivo: (línea chica, título, bajada, ilustración)
'index':('Montevideo, Uruguay','Ignacio Porrini','Instructor de vela y desarrollador web.',svg(velero())),
'nautica':('Ignacio Porrini, instructor de vela','Náutica','Cursos de Brevet, cartas náuticas, meteorología y apps para navegar.',svg(rosa())),
'cv-nautico':('Instructor de vela','Ignacio Porrini','Currículum náutico.',svg(velero())),
'curso-brevet':('Montevideo o en línea','Curso de Brevet B, C y D','Reglas, luces, balizamiento, cartas náuticas, meteorología y seguridad.',svg(boyas)),
'clinicas':('Para escuelas de vela','Clínicas de verano','Puesta a punto, largadas, reglas, meteorología y seguridad.',svg(clin)),
'clubes':('Ignacio Porrini y Navegauy','Para clubes y escuelas de vela','Kit gratis: agenda, calendario para socios y apps.',svg(galls)),
'imprimibles':('Para la clase','Imprimibles','Hojas A4 de náutica y de expresión.',svg(hoja)),
'apps/index':('Gratis, sin registrarse','Apps náuticas','Brevet, cartas, meteorología, táctica y seguridad, en el celular.',svg(grilla(['brevet','carta','meteorologia','tactica']))),
'privacidad-apps':('Ignacio Porrini','Privacidad de las apps náuticas','No recogen datos personales.',svg(grilla(['brevet','seguridad','meteorologia','tactica']))),
'cuestionario-brevet':(AP,'Cuestionario Brevet','Las 100 preguntas de Prefectura, con tarjetas y simulacro.',app('brevet')),
'carta-a-bordo':(AP,'Carta a bordo','Rumbos, distancias y posiciones sobre la carta, para el Brevet B.',app('carta')),
'meteorologia-a-bordo':(AP,'Meteorología a bordo','Pampero, sudestada, olas y mareas del Río de la Plata.',app('meteorologia')),
'tactica-a-bordo':(AP,'Táctica a bordo','Quiz y juegos de reglas, táctica y estrategia de regata.',app('tactica')),
'revision-seguridad':(AP,'Revisión de seguridad','La lista para revisar el velero antes de salir.',app('seguridad')),
'entrenamiento-a-bordo':(AP,'Entrenamiento a bordo','Puesta a punto, ejercicios, largada y bitácora.',app('entrenamiento')),
'entrenamiento-regata':(AP,'Plan semanal de regata','Sesiones cortas para la regata de larga distancia.',app('regata')),
'navegacion-astronomica-a-bordo':(AP,'Navegación astronómica','Sol, estrellas y rectas de altura, para el Brevet A.',app('astronomica')),
'estadistica-a-bordo':('Introducción a la Estadística','Estadística a bordo','Práctica con datos de viento, olas, lluvia y mar.',app('estadistica')),
'sailmatch/index':('Salidas a vela','Embarcate','Patrones con lugar a bordo y gente con ganas de navegar.',svg(tripu)),
'web-en-una-semana':('Ignacio Porrini, desarrollo web','Su web en una semana','Para pymes, escuelas y clubes, pensada para el celular.',svg(web)),
'diario-de-suenos':('Ignacio Porrini','Diario de Sueños','Para registrar los sueños cada mañana.',svg(luna)),
'callOps-downloads':('Ignacio Porrini, desarrollo web','callOps','Herramientas gratis para soporte y call center.',svg(venta)),
'monitor-focus':('Ignacio Porrini, desarrollo web','Monitor Focus','Oscurece los monitores que no está usando.',svg(foco)),
}
def foto(f,pos='center'): return f'<div class="foto" style="background-image:url(\'file://{P}/img/{f}\');background-position:{pos}"></div>'
il=lambda c:f'<div class="il">{svg(c)}</div>'
G0='Ignacio Porrini · Talleres'
PAPEL={
'casa-ginkgo':('Buceo, Montevideo','Casa Ginkgo','Expresión plástica y musical. La primera clase es gratis.',foto('casa-ginkgo/portada.jpg','50% 40%')),
'taller-plastica':(G0,'Taller de Expresión Plástica','Dibujo, color, texturas y collage.',foto('casa-ginkgo/plastica.jpg','60% 60%')),
'taller-plastica-herramientas':(G0,'Herramientas de plástica','Para dibujar y pintar desde el celular.',foto('casa-ginkgo/ginkgo-taller.jpg','50% 45%')),
'taller-plastica-papel':(G0,'Papel y plegado','Medidas y plantillas para cajas, cubos y conos.',foto('origami/san-antonios.jpg')),
'origami':(G0,'Origami','Papel que toma forma, para todas las edades.',foto('origami/grulla-en-caja.jpg')),
'origami-diagramas':('Para plegar en casa','Origami: bases y diagramas','Cómo leer un diagrama y qué plegar primero.',foto('origami/dragon-blanco.jpg')),
'libros':('Montevideo','Nacho Porrini Libros','Libros usados a la venta y biblioteca de préstamo.',foto('origami/gato.jpg','50% 40%')),
'taller-musica-clase-0':(G0,'Taller de Expresión Musical','Guía de la clase 0, con tarjetas de ritmo.',il(musica)),
'taller-musica-crear-un-tema':(G0,'Crear un tema en grupo','Taller de Expresión Musical.',il(tema)),
'taller-musica-ukelele-ocarina':(G0,'Ukelele y ocarina','Taller de Expresión Musical.',il(uke)),
'tejidos-que-nos-unen':('Ignacio Porrini','Tejidos que nos unen','El crochet como punto de encuentro.',il(tejido)),
}
def aj(t,m=560): # tamaño del título según largo
    L=max(len(w) for w in t.split()); n=len(t); z=112 if n<16 else 100 if n<26 else 88
    return min(z,int(m/(L*.43)))
def doc(cl,bg,mk,k,t,p,u,ilu,pre='',m=590): return f'<!doctype html><meta charset="utf-8"><style>{CSS}</style><body class="{cl}">{bg}{ilu}<div class="t">{pre}{f"<div class=k>{k}</div>" if k else ""}<h1 style="font-size:{aj(t,m)}px">{html.escape(t)}</h1>{f"<p>{p}</p>" if p else ""}<div class="u">{u}</div></div>{mk}'
out={}
bgN,mkN=fondo('#1A6187','#9FD0EA',.22),marco('#0E4F73','#F6E7BF')
for f,(k,t,p,i) in NAU.items():
    n=f.replace('/index','').replace('/','-'); web_=f in('web-en-una-semana','diario-de-suenos','callOps-downloads','monitor-focus'); out[f'ip/{n}']=(doc('nav','' if web_ else bgN,'' if web_ else mkN,k,t,p,'ignacioporrini.github.io',f'<div class="il">{i}</div>'),f)
for f,(k,t,p,i) in PAPEL.items(): out[f'ip/{f}']=(doc('pap','','',k,t,p,'ignacioporrini.github.io',i,m=520),f)
src=(N/'scripts/paginas.py').read_text(); ns={}; exec(src[src.index('IDIOMAS'):src.index('LOGO =')],ns)
bgC,mkC=fondo('#DCE7E2','#0E4F73',.13),marco('#EEF3F2','#0E4F73')
SU={'es':('SUP en el Río de la Plata','Primera salida, viento de ahora y tarjetas de repaso.'),'en':('SUP on the Río de la Plata','First outing, current wind and review cards.'),'fr':('Le SUP sur le Río de la Plata','Première sortie, vent du moment et cartes de révision.'),'it':('Il SUP sul Río de la Plata','Prima uscita, vento del momento e schede di ripasso.')}
IX={'es':'Toda la vela de Uruguay','en':'All of Uruguay’s sailing','fr':'Toute la voile de l’Uruguay','it':'Tutta la vela dell’Uruguay'}
IP={'es':'Dónde aprender, cuándo competir y cómo salir al agua.','en':'Where to learn, when to race and how to get on the water.','fr':'Où apprendre, quand régater et comment aller sur l’eau.','it':'Dove imparare, quando regatare e come andare in acqua.'}
for l in ('es','en','fr','it'):
    L=[('index',IX[l],IP[l])]+[(a,t,b) for a,_,t,b,*_ in ns['PAG'][l]]+[('sup',)+SU[l]]
    for a,t,p in L:
        if a=='aprender' and l!='es': p={'en':'Sailing, windsurf, kitesurf and SUP schools, and summer camps.','fr':'Écoles de voile, planche à voile, kitesurf et SUP, et stages d’été.','it':'Scuole di vela, windsurf, kitesurf e SUP, e campi estivi.'}[l]
        out[f'nv/{l}-{a}']=(doc('cla',bgC,mkC,'',t,p,'navegauy.github.io'+('' if l=='es' else '/'+l),f'<div class="il">{svg(NI[a])}</div>',f'<div class="marca">{LOGO}<span>Navega<b>uy</b></span></div>'),a)
(O/'h').mkdir(exist_ok=True)
for k,(h,_) in out.items(): (O/'h'/(k.replace('/','_')+'.html')).write_text(h)
json.dump({k:v[1] for k,v in out.items()},open(O/'mapa.json','w'))
