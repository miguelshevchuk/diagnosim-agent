import pysd,sys,warnings; warnings.filterwarnings("ignore")
m=pysd.read_vensim(sys.argv[1])
cols=["Equipos en camino","Obra en curso","Espacio libre para equipos","Equipos","Laboratoristas","Infraestructura edilicia","Capacidad de atención","Pacientes potenciales","Pacientes atendidos","Derivaciones","Retorno de pacientes","Pacientes a otros centros","Demora de turno","Médicos derivantes","Obras sociales","Prestigio","Caja"]
r=m.run(return_columns=cols,params={k:float(v) for k,v in (x.split("=") for x in sys.argv[2:])} if len(sys.argv)>2 else None)
print(r.loc[[0,3,6,12,24,36,48,60]].round(2).T.to_string())
