import json,re,sys
spec=json.load(open(sys.argv[1])); src=open(sys.argv[2],encoding="utf-8").read(); out=sys.argv[3]
head=src.split("\\\\\\---/// Sketch information")[0]
tail=src[src.index("///---\\\\\\"):]
S={"Obra en curso":(170,180),"Infraestructura edilicia":(420,180),"Equipos en camino":(720,180),"Equipos":(980,180),"Laboratoristas":(1440,280),
"Personal comercial":(250,660),"Médicos derivantes":(720,720),"Obras sociales":(720,960),
"Pacientes potenciales":(1300,720),"Prácticas ofrecidas":(300,1200),"Prestigio":(1000,1200),"Caja":(1500,1200)}
# flow: (valve x,y, cloud x,y or None if both ends stocks)
FL={"Decisión de construir para ampliar":((80,180),(20,180)),"Construcción":((295,180),None),"Pedido de equipos":((610,180),(540,180)),"Compra de equipos":((850,180),None),"Retiro de equipos":((1090,180),(1180,180)),
"Contratación de laboratoristas":((1340,280),(1250,280)),"Egreso de laboratoristas":((1540,280),(1630,280)),
"Contratación comercial":((140,660),(40,660)),"Egreso comercial":((360,660),(460,660)),
"Alta de derivantes":((610,720),(520,720)),"Baja de derivantes":((830,720),(920,720)),
"Nuevos convenios":((610,960),(520,960)),"Bajas de convenios":((830,960),(920,960)),
"Derivaciones":((1180,720),(1070,720)),"Retorno de pacientes":((1300,830),(1300,940)),
"Pacientes atendidos":((1420,720),(1540,720)),"Pacientes a otros centros":((1300,620),(1300,530)),
"Incorporación de prácticas":((190,1200),(80,1200)),"Cambio de prestigio":((890,1200),(790,1200)),
"Ingresos":((1390,1200),(1280,1200)),"Egresos":((1610,1200),(1720,1200))}
A={"Tiempo de obra":(295,90),"Tiempo de decisión de obra":(60,290),"m2 por equipo":(330,330),
"Espacio libre para equipos":(560,320),"Tiempo de entrega de equipos":(850,80),"Tiempo de decisión de compra":(560,80),
"Vida útil de equipos":(1140,90),"Estudios por equipo por mes":(820,420),"Laboratoristas requeridos":(1300,380),"Laboratoristas por equipo":(1180,330),
"Tiempo de contratación":(1380,170),"Permanencia media de laboratoristas":(1650,190),"Estudios por laboratorista por mes":(1560,400),
"Equipos requeridos":(480,440),"Déficit global":(720,330),"Atención deseada":(1000,470),"Capacidad de atención":(1560,560),
"Personal comercial deseado":(150,570),"Permanencia media comercial":(420,570),"Visitas a médicos":(250,770),"Visitas por comercial por mes":(110,830),
"Efecto de la visita":(520,830),"Médicos del mercado":(730,840),"Duración media de la relación":(940,640),
"Convenios nuevos por mes":(520,1050),"Duración media de convenio":(930,1050),"Derivaciones por médico":(1060,630),"Derivaciones por convenio":(1090,960),
"Fracción que vuelve":(1170,960),"Tiempo hasta próximo estudio":(1440,980),"Fracción normal a otros centros":(1170,540),"Demora de turno":(1580,840),
"Demora normal de turno":(1000,560),"Tiempo mínimo de turno":(1640,660),"Prácticas nuevas por mes":(190,1290),"Prácticas de referencia":(420,1290),
"Atractivo del centro":(640,1300),"Multiplicador de demanda":(1000,780),"Aumento de demanda":(900,860),"Mes del aumento":(1000,900),"Tiempo de formación del prestigio":(900,1290),"Precio promedio por estudio":(1290,1100),"Salarios":(1690,1090),
"Salario laboratorista":(1830,1020),"Salario comercial":(1870,1110),"Costos fijos":(1690,1300),"Precio por equipo":(1560,1300),"Costo por m2":(1830,1280)}
names=[x["name"] for x in spec["levels"]+spec["flows"]+spec["variables"]]
miss=[n for n in names if n not in S and n not in FL and n not in A]; assert not miss,miss
L=["\\\\\\---/// Sketch information - do not modify anything except names","V300  Do not put anything below this section - it will be ignored","*Main Model",
"$192-192-192,0,Arial|12||0-0-0|0-0-0|0-0-255|-1--1--1|255-255-255|96,96,100,0"]
i=0;ids={}
def nid():
    global i; i+=1; return i
def txt(x,y,w,t,size=14):
    L.append(f"12,{nid()},0,{x},{y},{w},12,8,7,0,24,-1,0,0,0,0-0-0,0-0-0,|{size}|B|0-0-0"); L.append(t)
txt(950,15,400,"DiagnoSim: modelo base v0 (pizarrón)",16)
for t,(x,y) in [("CAPACIDAD FÍSICA",(80,20)),("DEMANDA",(60,520)),("PACIENTES",(1300,470)),("PRESTIGIO",(400,1130)),("CAJA",(1500,1130))]:
    txt(x+60,y,90,t)
for n,(x,y) in S.items():
    ids[n]=nid(); L.append(f"10,{ids[n]},{n},{x},{y},{max(50,len(n)*4+8)},24,3,3,0,0,0,0,0,0")
fl={f["name"]:f for f in spec["flows"]}; pipes=[]
for n,((vx,vy),cl) in FL.items():
    f=fl[n]
    if cl: cid=nid(); L.append(f"12,{cid},48,{cl[0]},{cl[1]},10,8,0,3,0,0,-1,0,0,0")
    vid=nid(); vert=bool(cl) and (vx==cl[0]); L.append(f"11,{vid},0,{vx},{vy},6,8,{'33' if vert else '34'},3,0,0,{'4' if vert else '1'},0,0,0")
    ids[n]=nid(); lx,ly=(vx+60,vy) if vert else (vx,vy+30); L.append(f"10,{ids[n]},{n},{lx},{ly},50,12,40,3,0,0,-1,0,0,0")
    if not cl:
        a,b=f["source"],f["target"]; pipes+=[(vid,ids[a],100,S[a]),(vid,ids[b],4,S[b])]; continue
    st=ids[f["target"] or f["source"]]; sx,sy=S[f["target"] or f["source"]]
    if f["target"]: pipes+= [(vid,cid,100,cl),(vid,st,4,(sx,sy))]
    else: pipes+= [(vid,st,100,(sx,sy)),(vid,cid,4,cl)]
for n,(x,y) in A.items():
    ids[n]=nid(); L.append(f"10,{ids[n]},{n},{x},{y},50,12,8,3,0,0,0,0,0,0")
pos={**S,**A,**{n:(v[0][0],v[0][1]+30) for n,v in FL.items()}}
for a,b,flag,(px,py) in pipes:
    # pipe end point: the target object's position
    L.append(f"1,{nid()},{a},{b},{flag},0,0,22,0,0,0,-1--1--1,,1|({px},{py})|")
import math
occupied=list(pos.values()); shadows={}
def freespot(x,y):
    for r in range(70,260,25):
        for ang in range(200,560,30):
            cx=int(x+r*math.cos(math.radians(ang))); cy=int(y+0.6*r*math.sin(math.radians(ang)))
            if all(abs(cx-ox)>95 or abs(cy-oy)>28 for ox,oy in occupied): occupied.append((cx,cy)); return cx,cy
    return x-120,y-50
for lk in spec["links"]:
    a,b=lk["source"],lk["target"]; (x1,y1),(x2,y2)=pos[a],pos[b]; src=ids[a]
    if math.hypot(x2-x1,y2-y1)>520:
        key=(a,round(x2/300),round(y2/200))
        if key not in shadows:
            sx,sy=freespot(x2,y2); sid=nid(); shadows[key]=(sid,sx,sy)
            L.append(f"10,{sid},{a},{sx},{sy},50,12,8,2,0,3,-1,0,0,0,128-128-128,0-0-0,|12||128-128-128")
        src,x1,y1=shadows[key]
    L.append(f"1,{nid()},{src},{ids[b]},0,0,0,0,0,64,0,-1--1--1,,1|({(x1+x2)//2},{(y1+y2)//2})|")
open(out,"w",encoding="utf-8",newline="\n").write(head+"\n".join(L)+"\n"+tail)
print("ok",i)
