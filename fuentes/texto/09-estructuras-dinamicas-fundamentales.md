# 09-estructuras-dinamicas-fundamentales

Fuente: pdf/09-estructuras-dinamicas-fundamentales.pdf (6 páginas). Texto extraído automáticamente.

---

MATERIA: Pensamiento Sistémico para el Planeamiento Estratégico
MÓDULO: 9
Estructuras dinámicas fundamentales


Introducción a la unidad
En el ejercicio profesional es muy común trabajar o recibir informes que contienen
gráficos mostrando la evolución de diversas variables en función del tiempo. Esas curvas,
que tienen diferentes siluetas, responden a una variedad de estructuras dinámicas
subyacentes, que son las que determinan ese tipo de comportamiento.
Por ejemplo, una curva de crecimiento de tipo exponencial, como la que muestra el
número diario de infectados de Covid-19 durante los primeros días luego de detectada
la epidemia, refleja el hecho de que en el corazón de la estructura dinámica que explica
ese tipo de comportamiento se encuentra un lazo cerrado de refuerzo.
De igual modo, cuando vemos una curva asintótica a un cierto valor, es señal inequívoca
de que estamos frente a un lazo de balance dominante.
En la presente unidad vamos a analizar cinco comportamientos típicos (crecimiento
exponencial, búsqueda de objetivo, comportamiento oscilatorio, crecimiento en forma
de S y crecimiento en forma de S con sobre impulso), desde la perspectiva de las
estructuras dinámicas que los generan.

Crecimiento exponencial
Cuando en el año 2020 se desató la pandemia de coronavirus, pudimos ver como el
número de infectados crecía diariamente siguiendo un patrón exponencial, tal como
puede verse en la figura 1.
 Figura 1: Evolución del número de infectados en América Latina durante los primeros
                                60 días de pandemia
.




    Fuente: BBC News. Recuperado de https://www.bbc.com/mundo/noticias-america-
                                  latina-52405371
La razón de este tipo de curva tiene que ver con la manera en que están vinculadas las
variables que explican el proceso de contagio, donde cuantos más contagiados haya,


                                                                                       1
más nuevos contagiados habrá en este ciclo, y como estos se sumarán a los iniciales,
aumentará la capacidad de contagiar para el ciclo siguiente, y así sucesivamente. Por
supuesto, ningún crecimiento exponencial puede continuar hasta el infinito, porque en
algún momento el sistema encontrará factores capaces de limitar tal expansión
(hablaremos de esto más adelante cuando desarrollemos la estructura dinámica que
explica el crecimiento en forma de S).
La escalada de un conflicto, una corrida bancaria, una burbuja especulativa y el
comportamiento de un adicto respecto al objeto de su adicción, son todos ejemplos de
comportamientos de tipo exponencial.
En un proceso de crecimiento exponencial, siempre encontraremos un lazo cerrado
dominante de refuerzo, en el que la variable que expresa el estado del sistema genera
un determinado efecto, por lo general expresado como el resultado de la aplicación de
una tasa sobre el valor inicial de dicha variable. El resultado de tal interacción se suma a
dicho valor inicial, aumentando su valor para el siguiente ciclo, repitiendo el proceso.
En la siguiente figura vemos la estructura básica que explica este tipo de
comportamiento:
                            Figura 2: Crecimiento exponencial




  Fuente: Adaptado de Sterman, J. (2001) Business Dynamics – Systems Thinking and
             Modeling for a Complex World. Irwin McGraw-Hill (p. 109)


Búsqueda de un objetivo
Cuando nos encontramos con una curva que nunca llega a superar (o perforar) un cierto
nivel, podemos afirmar que estamos en presencia de un lazo dominante de balance.
En estos casos nos enfrentamos a una situación en el que ante la aplicación de algún
estímulo que tienda a sacar de su estado de equilibrio a una variable, de inmediato se
pondrá en juego una sucesión de causalidades que la volverán a llevar a su estado de
equilibrio inicial.
Un típico sistema con bucle cerrado de balance como estructura dominante es el de una
firma que ofrece algún tipo de servicio cuya calidad depende en gran medida del
mantenimiento de una relación ideal clientes/empleados de soporte.

                                                                                          2
En este tipo de sistema hay una relación ideal de clientes-empleados que permite un
nivel de presión de trabajo compatible con una tasa de errores que se encuentra por
debajo de niveles aceptables. Pero si por alguna razón se registrara un aumento en el
número de clientes, de inmediato aumentaría la presión sobre el personal, aumentando
con ello la tasa de errores, con el consiguiente impacto en la calidad percibida de los
trabajos terminados, lo cual a su vez influiría en la decisión de los clientes en el sentido
de quedarse o irse a un competidor.
La consecuencia inevitable de todo ese proceso es que luego de un tiempo el número
de clientes regresará a sus valores de equilibrio.
Detrás de todo sistema con un bucle cerrado dominante de balance, hay un límite al
crecimiento, y en este ejemplo ese límite estará dado por la cantidad de clientes que
pueden ser gestionados de manera satisfactoria por el personal de la firma, entendiendo
por satisfactorio a todo trabajo con una tasa de errores compatible los estándares de
calidad previamente estipulados por las partes.
La siguiente figura muestra la estructura dinámica genérica subyacente y el tipo de curva
que genera una situación de este tipo:
                             Figura 3: Búsqueda de objetivo




  Fuente: Adaptado de Sterman, J. (2001) Business Dynamics – Systems Thinking and
             Modeling for a Complex World. Irwin McGraw-Hill (p. 111)
Comportamiento oscilatorio
De manera análoga al caso de la búsqueda de un objetivo que vimos en el punto
anterior, el comportamiento de tipo oscilatorio también es generado por un lazo
dominante de balance, sólo que en este caso encontraremos demoras en todas o
algunas de las relaciones de causalidad que lo componen.
Lo que sucede dentro de un sistema de este tipo, es que debido a las demoras existentes,
se producen sucesivos sobre impulsos alrededor del nivel objetivo buscado.
En la siguiente figura vemos un gráfico mostrando la manera en que oscila la variable
que define el estado del sistema, así como también la estructura dinámica que da lugar
a dicho comportamiento. Por supuesto, no siempre encontraremos demoras en todas


                                                                                          3
las relaciones de causalidad, pero alcanzará con que existen en una de ellas como para
disparar este tipo de comportamiento.
                          Figura 4: Comportamiento oscilatorio




  Fuente: Adaptado de Sterman, J. (2001) Business Dynamics – Systems Thinking and
             Modeling for a Complex World. Irwin McGraw-Hill (p. 114)


Como regla práctica, podemos decir que siempre que nos encontremos con una variable
que muestre un comportamiento de tipo oscilatorio, estaremos en presencia de
demoras en alguna de las fases que integran el sistema, ya sea en el proceso de medición
y reporte de las discrepancias existentes entre el estado de equilibrio y el real, en la
toma de decisiones o en la etapa de ejecución.
La existencia de tales demoras implicará que las medidas correctivas se apliquen a
destiempo respecto del estado real del sistema, dando lugar a sobre impulsos por
encima o por debajo del nivel buscado.
Un muy buen ejemplo de comportamiento oscilatorio se puede encontrar en el estudio
de los ciclos económicos y de los precios de los commodities, donde la existencia de
demoras en medición, reporte, diseño de medias y ejecución son evidentes.

Crecimiento en forma de S
Este es un caso en el que actúan dos lazos cerrados de manera simultánea, uno de
refuerzo y otro de balance, tal y como se muestra en la siguiente figura:




                                                                                      4
                         Figura 5: Crecimiento en forma de S




  Fuente: Adaptado de Sterman, J. (2001) Business Dynamics – Systems Thinking and
             Modeling for a Complex World. Irwin McGraw-Hill (p. 118)
Lo que se puede deducir, a partir de la curva, es que en un principio el lazo dominante
de la estructura es el de refuerzo, y de ahí que no haya diferencias entre este
comportamiento y el de la figura 2. Esto es así, porque la capacidad de carga del
sistema es tan grande, que no constituye una limitación digna de provocar ningún tipo
de reacción dentro del sistema.
Es claro que la curva no será exactamente igual a la que tendría un sistema compuesto
únicamente por un lazo cerrado de refuerzo, pero como en los primeros momentos el
contrapeso del lazo de balance es despreciable, predomina el comportamiento
exponencial.
El punto de inflexión de la curva indica el momento preciso en el que el lazo de balance
comienza a tomar el control de la situación, iniciándose un proceso de desaceleración
en la tasa de crecimiento. El estado del sistema sigue creciendo, pero ahora lo hace
cada vez más lentamente.
De manera análoga a lo que sucedía con la primera parte de la curva, en este caso esta
parte es similar a la que vimos en la figura 3, si bien sus valores absolutos no serán
coincidentes ya que, aún perdiendo influencia, el proceso de refuerzo sigue existiendo.

Crecimiento en forma de S con sobre impulso
Un proceso de crecimiento en forma de S con sobre impulso se caracteriza por tener
dos lazos dominantes, uno de refuerzo y otro de balance, de manera similar a lo que
sucedía con el crecimiento en forma de S que vimos en el punto anterior, sólo que en
este caso encontraremos demoras intercaladas a lo largo del lazo de balance.
En la siguiente figura vemos tanto la forma de la curva como la estructura dinámica
que la genera:

                                                                                       5
               Figura 6: Comportamiento oscilatorio con sobre impulso




  Fuente: Adaptado de Sterman, J. (2001) Business Dynamics – Systems Thinking and
             Modeling for a Complex World. Irwin McGraw-Hill (p. 121)


Como en el caso del comportamiento oscilatorio, las demoras provocan que la
reacción del sistema a las variaciones en la brecha existente entre la capacidad de
carga y el estado actual tenga lugar a destiempo. Esto quiere decir que mientras
conforme a la situación real, la variable que indica el estado del sistema no debería
seguir creciendo, porque ya ha llegado a tocar la capacidad de carga, lo seguirá
haciendo puesto que aún no ha recibido la información que le indique que ha llegado a
tal condición.


Para profundizar esta lectura deberá dirigirse a:
Sterman, J. (2000). Business Dynamics. Systemss Thinking and Modeling for a Complex
World. Irwing McGraw-Hill Higher Education.
Extensión: Capítulo 4, páginas 107-122
Enlace: https://archive.org/details/businessdynamics0000ster




                                                                                    6
