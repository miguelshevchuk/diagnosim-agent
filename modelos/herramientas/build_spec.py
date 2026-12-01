import json,re
L=[];F=[];V=[]
def lev(n,eq,u,note=""): L.append(dict(name=n,equation=eq,unit=u,note=note))
def flo(n,eq,u,src,tgt,note=""): F.append(dict(name=n,equation=eq,unit=u,source=src,target=tgt,note=note))
def aux(n,eq,u,note=""): V.append(dict(name=n,equation=eq,unit=u,note=note))
def const(n,eq,u,note=""): V.append(dict(name=n,equation=str(eq),unit=u,kind="constant",note=note))

# ---------- CAPACIDAD FISICA ----------
lev("Equipos","INTEG ( Compra de equipos - Retiro de equipos , 10 )","equipo","Resonadores, tomógrafos, ecógrafos, RX (agregados).")
lev("Equipos en camino","INTEG ( Pedido de equipos - Compra de equipos , 0.5 )","equipo","Línea de suministro: pedidos aún no instalados.")
flo("Pedido de equipos","Retiro de equipos + MIN ( Déficit global , Espacio libre para equipos ) / Tiempo de decisión de compra","equipo/Month",None,"Equipos en camino","Reposición + cierre del déficit, limitado por el espacio disponible.")
flo("Compra de equipos","DELAY3 ( Pedido de equipos , Tiempo de entrega de equipos )","equipo/Month","Equipos en camino","Equipos","Instalación de equipos.")
flo("Retiro de equipos","Equipos / Vida útil de equipos","equipo/Month","Equipos",None)
const("Tiempo de entrega de equipos",6,"Month"); const("Vida útil de equipos",120,"Month"); const("Tiempo de decisión de compra",3,"Month")
const("Estudios por equipo por mes",600,"paciente/(equipo*Month)")

lev("Infraestructura edilicia","INTEG ( Construcción , 2000 )","m2","Superficie para salas de equipos.")
lev("Obra en curso","INTEG ( Decisión de construir para ampliar - Construcción , 0 )","m2","Línea de suministro: m2 en obra.")
flo("Decisión de construir para ampliar","MAX ( 0 , Equipos requeridos * m2 por equipo - Infraestructura edilicia - Obra en curso ) / Tiempo de decisión de obra","m2/Month",None,"Obra en curso")
flo("Construcción","DELAY3 ( Decisión de construir para ampliar , Tiempo de obra )","m2/Month","Obra en curso","Infraestructura edilicia")
const("Tiempo de obra",18,"Month"); const("Tiempo de decisión de obra",6,"Month"); const("m2 por equipo",150,"m2/equipo")
aux("Espacio libre para equipos","MAX ( 0 , Infraestructura edilicia / m2 por equipo - Equipos - Equipos en camino )","equipo")

lev("Laboratoristas","INTEG ( Contratación de laboratoristas - Egreso de laboratoristas , 40 )","técnico","Técnicos que operan los equipos.")
flo("Contratación de laboratoristas","MAX ( 0 , Egreso de laboratoristas + ( Laboratoristas requeridos - Laboratoristas ) / Tiempo de contratación )","técnico/Month",None,"Laboratoristas")
flo("Egreso de laboratoristas","Laboratoristas / Permanencia media de laboratoristas","técnico/Month","Laboratoristas",None)
aux("Laboratoristas requeridos","Equipos * Laboratoristas por equipo","técnico")
const("Laboratoristas por equipo",4,"técnico/equipo"); const("Tiempo de contratación",3,"Month"); const("Permanencia media de laboratoristas",48,"Month")
const("Estudios por laboratorista por mes",160,"paciente/(técnico*Month)")

aux("Capacidad de atención","MIN ( Equipos * Estudios por equipo por mes , Laboratoristas * Estudios por laboratorista por mes )","paciente/Month","El recurso más escaso manda.")
aux("Atención deseada","Pacientes potenciales / Demora normal de turno","paciente/Month")
aux("Déficit global","MAX ( 0 , Equipos requeridos - Equipos - Equipos en camino )","equipo","Equipos que faltan para atender la demanda deseada.")
aux("Equipos requeridos","Atención deseada / Estudios por equipo por mes","equipo")

# ---------- DEMANDA ----------
lev("Personal comercial","INTEG ( Contratación comercial - Egreso comercial , 5 )","persona")
flo("Contratación comercial","Egreso comercial + ( Personal comercial deseado - Personal comercial ) / Tiempo de contratación","persona/Month",None,"Personal comercial")
flo("Egreso comercial","Personal comercial / Permanencia media comercial","persona/Month","Personal comercial",None)
const("Personal comercial deseado",5,"persona"); const("Permanencia media comercial",36,"Month")
aux("Visitas a médicos","Personal comercial * Visitas por comercial por mes","visita/Month")
const("Visitas por comercial por mes",80,"visita/(persona*Month)")

lev("Médicos derivantes","INTEG ( Alta de derivantes - Baja de derivantes , 530 )","médico")
flo("Alta de derivantes","Visitas a médicos * Efecto de la visita * Prestigio * ( Médicos del mercado - Médicos derivantes ) / Médicos del mercado","médico/Month",None,"Médicos derivantes")
flo("Baja de derivantes","Médicos derivantes / Duración media de la relación","médico/Month","Médicos derivantes",None)
const("Efecto de la visita",0.05,"médico/visita"); const("Médicos del mercado",2000,"médico"); const("Duración media de la relación",36,"Month")

lev("Obras sociales","INTEG ( Nuevos convenios - Bajas de convenios , 30 )","convenio","OBS: fuente de derivaciones.")
flo("Nuevos convenios","Convenios nuevos por mes","convenio/Month",None,"Obras sociales")
flo("Bajas de convenios","Obras sociales / Duración media de convenio","convenio/Month","Obras sociales",None)
const("Convenios nuevos por mes",0.5,"convenio/Month"); const("Duración media de convenio",60,"Month")

flo("Derivaciones","Multiplicador de demanda * Prestigio * ( Médicos derivantes * Derivaciones por médico + Obras sociales * Derivaciones por convenio )","paciente/Month",None,"Pacientes potenciales")
const("Derivaciones por médico",6,"paciente/(médico*Month)"); const("Derivaciones por convenio",44,"paciente/(convenio*Month)")

lev("Pacientes potenciales","INTEG ( Derivaciones + Retorno de pacientes - Pacientes atendidos - Pacientes a otros centros , 3000 )","paciente","Pacientes que quieren hacerse un estudio con nosotros (esperando turno).")
flo("Pacientes atendidos","MIN ( Capacidad de atención , Pacientes potenciales / Tiempo mínimo de turno )","paciente/Month","Pacientes potenciales",None)
flo("Pacientes a otros centros","Pacientes potenciales * Fracción normal a otros centros * ( Demora de turno / Demora normal de turno ) / Prestigio","paciente/Month","Pacientes potenciales",None)
flo("Retorno de pacientes","DELAY3 ( Pacientes atendidos * Fracción que vuelve , Tiempo hasta próximo estudio )","paciente/Month",None,"Pacientes potenciales","Lazo del pizarrón: después del turno el paciente vuelve a ser potencial.")
const("Fracción que vuelve",0.3,"Dmnl"); const("Tiempo hasta próximo estudio",12,"Month")
const("Tiempo mínimo de turno",0.25,"Month"); const("Fracción normal a otros centros",0.1,"1/Month")
aux("Demora de turno","ZIDZ ( Pacientes potenciales , Pacientes atendidos )","Month")
const("Demora normal de turno",0.5,"Month")

aux("Multiplicador de demanda","1 + STEP ( Aumento de demanda , Mes del aumento )","Dmnl","Entrada de prueba: escalón de demanda (0 = sin shock).")
const("Aumento de demanda",0,"Dmnl"); const("Mes del aumento",6,"Month")
# ---------- PRESTIGIO ----------
lev("Prácticas ofrecidas","INTEG ( Incorporación de prácticas , 8 )","práctica","PROVISORIO: cartera de tipos de estudio.")
flo("Incorporación de prácticas","Prácticas nuevas por mes","práctica/Month",None,"Prácticas ofrecidas")
const("Prácticas nuevas por mes",0,"práctica/Month"); const("Prácticas de referencia",8,"práctica")
aux("Atractivo del centro","MIN ( 1.5 , Demora normal de turno / MAX ( 0.01 , Demora de turno ) ) * ( Prácticas ofrecidas / Prácticas de referencia ) ^ 0.3","Dmnl")
lev("Prestigio","INTEG ( Cambio de prestigio , 1 )","Dmnl","Percepción acumulada; 1 = normal.")
flo("Cambio de prestigio","( Atractivo del centro - Prestigio ) / Tiempo de formación del prestigio","1/Month",None,"Prestigio")
const("Tiempo de formación del prestigio",12,"Month")

# ---------- CAJA ----------
lev("Caja","INTEG ( Ingresos - Egresos , 500000000 )","$")
flo("Ingresos","Pacientes atendidos * Precio promedio por estudio","$/Month",None,"Caja")
flo("Egresos","Salarios + Costos fijos + Compra de equipos * Precio por equipo + Construcción * Costo por m2","$/Month","Caja",None)
aux("Salarios","Laboratoristas * Salario laboratorista + Personal comercial * Salario comercial","$/Month")
const("Precio promedio por estudio",60000,"$/paciente"); const("Salario laboratorista",2500000,"$/(técnico*Month)"); const("Salario comercial",2000000,"$/(persona*Month)")
const("Costos fijos",150000000,"$/Month"); const("Precio por equipo",900000000,"$/equipo"); const("Costo por m2",2000000,"$/m2")
names=[x["name"] for x in L+F+V]
flowtargets={(f["name"],f["source"]) for f in F}|{(f["name"],f["target"]) for f in F}
links=[]
for x in F+V:
    for n in names:
        if n!=x["name"] and re.search(r"(?<![\wáéíóúñ])"+re.escape(n)+r"(?![\wáéíóúñ])",x["equation"]):
            links.append({"source":n,"target":x["name"]})
spec=dict(name="diagnosim_base_v0",title="DiagnoSim: modelo base v0",simulation=dict(initial_time=0,final_time=60,time_step=0.125,time_unit="Month"),levels=L,flows=F,variables=V,links=links)
json.dump(spec,open("/home/claude/diagnosim/diagnosim_base_v0.json","w"),ensure_ascii=False,indent=1)
print(len(L),"stocks",len(F),"flujos",len(V),"vars",len(links),"links")
