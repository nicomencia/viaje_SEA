import re
SRC='/mnt/user-data/outputs/viaje-asia.html'
OUT='/mnt/user-data/outputs/viaje-asia-wh.html'
s=open(SRC,encoding='utf-8').read()

def block(start, end):
    i=s.index(start); j=s.index(end,i)
    return s[i:j]

head=s[:s.index('<header>')]
head=head.replace('<title>Un año por Asia — la propuesta</title>','<title>Un año por Asia — plan principal, con working holiday</title>')
tail=s[s.index('</div>\n</body>'):] if '</div>\n</body>' in s else '</div>\n</body>\n</html>\n'

def sec(name):
    m={'1':'<!-- ============ 1 FILIPINAS','2':'<!-- ============ 2 TAIWÁN','3':'<!-- ============ 3 VIETNAM',
       '4':'<!-- ============ 4 BORNEO','5':'<!-- ============ 5 MONGOLIA','6':'<!-- ============ 6 JAPÓN',
       '7':'<!-- ============ 7 YUNNAN','8':'<!-- ============ 8 TAILANDIA','P':'<!-- ============ PRESUPUESTO'}
    order=['1','2','3','4','5','6','7','8','P']
    a=s.index(m[name]); b=s.index(m[order[order.index(name)+1]])
    return s[a:b]

def figure(sect):
    return re.search(r'  <figure>.*?</figure>\n', sect, re.S).group(0)

def rep(t,o,n):
    assert t.count(o)==1,(o[:70],t.count(o)); return t.replace(o,n)
def sub(t,pat,new):
    t2,n=re.subn(pat,new,t,flags=re.S); assert n==1,(pat[:60],n); return t2
def renum(t,num):
    return re.sub(r'<div class="num">\d\d</div>','<div class="num">%s</div>'%num,t,count=1)

header='''<header>
  <p class="eyebrow">Plan principal · con working holiday</p>
  <h1>Un año<br>por <em>Asia</em></h1>
  <p class="dates">21 ENERO → 20 DE DICIEMBRE · 9 PAÍSES · ~11 MESES</p>
  <p class="lede">La idea de fondo: viaje lento. Nada de saltar de país cada diez días. Bases largas, alquileres negociados sobre el terreno, y moto como forma de moverse siempre que tenga sentido — no como obligación.</p>
  <p class="lede b">Este plan depende de que nos den la working holiday de Japón, que se presenta el 28 de diciembre. Con ella, Japón pasa a la primavera, justo después de Taiwán, porque hay que entrar antes de que pasen tres meses desde que lo emiten, y allí el voluntariado es legal. El resto se recoloca alrededor por clima. <b>Si no nos la dan, vale la guía de respaldo, viaje-asia.html.</b> Hasta el 9 de marzo los dos planes son idénticos.</p>
  <p class="lede b">Y dos reglas que valen para todo el viaje. La primera: <b>cuando a uno le apetece algo que al otro no, cada uno hace lo suyo unos días y luego nos juntamos.</b> No es un apaño, es cómo está diseñado. La segunda: <b>nada de cautividad ni de alimentar animales para atraerlos.</b> Ni buceo con cebo, ni tocar fauna, ni espectáculos. Si un sitio solo funciona así, no vamos.</p>
</header>

'''

# ---------- 1 FILIPINAS: igual ----------
fil=sec('1')

# ---------- 2 TAIWÁN ----------
tw=sec('2')
tw_fig=figure(tw)
taiwan='''<!-- ============ 2 TAIWÁN ============ -->
<section class="stage">
  <div class="stage-head">
    <div class="num">02</div>
    <h2>Taiwán</h2>
  </div>
  <p class="when">9 → 27 DE MARZO · ~2,5 SEMANAS · SCOOTER Y TREN</p>

  <p><b>Media vuelta a la isla, con los amigos de ella por medio.</b> Taiwán se queda en dos semanas y media porque hay que entrar en Japón antes del 27 de marzo. Da para el norte con los amigos, la costa este, que es lo mejor de la isla, y el sur. El oeste de montaña, Alishan y Sun Moon Lake, se queda fuera.</p>

'''+tw_fig+'''
  <div class="weeks">
    <div class="wk">
      <p class="wk-label">9–14 mar</p>
      <p class="wk-title">Taipéi y el norte</p>
      <p>Mercados nocturnos, termas de Beitou, los pueblos de montaña de Jiufen y Pingxi, y el museo del Palacio Nacional. <b>Jiufen está en Ruifang, que es justo donde trabaja él en marzo</b>, así que el reencuentro cae solo.</p>
    </div>

    <div class="wk">
      <p class="wk-label">15–22 mar</p>
      <p class="wk-title">Costa este y Valle del Rift</p>
      <p>La carretera 11 pegada al Pacífico y la 9 por el Valle del Rift entre arrozales y montaña, con scooter alquilado por días. Isla Verde a un salto en ferry desde Taitung, con sus termas de agua salada.</p>
    </div>

    <div class="wk">
      <p class="wk-label">23–27 mar</p>
      <p class="wk-title">Kenting, Tainan y vuelta</p>
      <p>Kenting para playa y clima tropical, Tainan para comer —el circuito de puestos de la ciudad, y si cuadra, un día de cocinar con el amigo chef—, y tren de alta velocidad a Taipéi para volar a Tokio el 27.</p>
    </div>
  </div>

  <div class="why">
    <h3>Por qué aquí y por qué ahora</h3>
    <p>Marzo es la segunda mejor época del año en Taiwán: se acabó el invierno gris del norte, la temporada de lluvias no empieza hasta mayo y los tifones quedan lejísimos. Y los amigos están en Ruifang todo marzo, así que coincidimos sus primeras dos semanas y media. Siguen en Taipéi hasta mayo: si en algún momento compensa, Taipéi está a tres horas de vuelo de Japón.</p>
  </div>
'''
tw_flags=tw[tw.index('  <p class="flag"><b>Taroko'):tw.index('</section>')]
taiwan+='\n'+tw_flags+'</section>\n\n'

# ---------- 3 JAPÓN ----------
jp=sec('6')
jp_fig=figure(jp)
jp_fig=rep(jp_fig,'<b>Hokkaido</b> · coche, un mes','<b>Hokkaido</b> · coche, el final')
jp_fig=rep(jp_fig,'<b>Tohoku</b> · norte vacío','<b>Tohoku</b> · mayo, verde y vacío')
jp_fig=rep(jp_fig,'<b>Alpes japoneses</b> · a 1.500 m','<b>Alpes japoneses</b> · Ruta Alpina')
jp_fig=rep(jp_fig,'<b>Kioto y Kanazawa</b> · otoño','<b>Kioto y Kanazawa</b> · cerezos')
jp_fig=rep(jp_fig,'<b>Osaka</b> · salida','<b>Osaka y Nara</b> · Kansai')
jp_fig=rep(jp_fig,'MAPA ESQUEMÁTICO · BAJADA EN TRES TIEMPOS','MAPA ESQUEMÁTICO · SUBIDA DE SUR A NORTE CON EL CEREZO')
japon='''<!-- ============ 3 JAPÓN ============ -->
<section class="stage">
  <div class="stage-head">
    <div class="num">03</div>
    <h2>Japón</h2>
  </div>
  <p class="when">27 DE MARZO → 5 DE JUNIO · ~10 SEMANAS · TREN Y COCHE · WORKING HOLIDAY</p>

  <p><b>Subir al ritmo al que florece el cerezo.</b> Entramos con los cerezos en flor en Tokio y Kioto y vamos hacia el norte con la primavera, hasta Hokkaido a primeros de junio, que allí no tiene temporada de lluvias. Por medio, tres o cuatro semanas de voluntariado en el campo, que con la working holiday es legal, y que caen justo en la Golden Week, cuando todo el país viaja y los precios se disparan.</p>

'''+jp_fig+'''
  <div class="weeks">
    <div class="wk">
      <p class="wk-label">Semanas 1–2 · 27 mar – 9 abr</p>
      <p class="wk-title">Cerezos en Tokio y Kansai</p>
      <p>Tokio a la llegada, con los parques en flor, y las tiendas de cámaras de segunda mano para la TC-1. Después Kioto, Nara y Osaka, donde los cerezos aguantan hasta primeros de abril. Es la época más cara del año en las ciudades: reservar camas con antelación y no alargarse.</p>
    </div>

    <div class="wk">
      <p class="wk-label">Semanas 3–6 · 10 abr – 6 may</p>
      <p class="wk-title">Voluntariado en el campo</p>
      <p>Tres o cuatro semanas con un anfitrión: granja, alojamiento rural o casa de huéspedes, buscados en Workaway o WWOOF Japón. Es donde más se ahorra de todo el viaje, unos 52 € por día, y donde más se vive Japón por dentro. Cubre la Golden Week, del 29 de abril al 5 de mayo, que es cuando peor se viaja. La dirección del anfitrión sirve para empadronarnos, que la working holiday exige.</p>
    </div>

    <div class="wk">
      <p class="wk-label">Semanas 7–8 · 7–20 may</p>
      <p class="wk-title">Alpes y Tohoku</p>
      <p>La Ruta Alpina Tateyama-Kurobe, con los muros de nieve que aguantan hasta junio. Takayama, el valle del Kiso y Kamikōchi, que abre a mediados de abril. Kanazawa de paso. Y subida en tren a Tohoku, verde, vacío y barato en mayo: Kakunodate, Hiraizumi, el río Oirase.</p>
    </div>

    <div class="wk">
      <p class="wk-label">Semanas 9–10 · 21 may – 5 jun</p>
      <p class="wk-title">Hokkaido en coche</p>
      <p>Ferry de Aomori a Hakodate y coche de alquiler unas dos semanas y media: los lagos de Akan, Shiretoko, Daisetsuzan todavía con nieve arriba, Biei y Furano. Campings, <i>michi-no-eki</i> para dormir en el coche y <i>rider houses</i>, que abren para la temporada. Vuelo a Ulán Bator desde Tokio, con directo de MIAT, o desde Sapporo con escala.</p>
    </div>
  </div>

  <div class="why">
    <h3>Por qué aquí y por qué ahora</h3>
    <p>Porque el visado lo manda: hay que entrar en Japón antes de que pasen tres meses desde que lo emiten, es decir, antes de mediados de abril. Y la primavera es la otra gran época del archipiélago, con el cerezo bajando de sur a norte y Hokkaido en su mejor momento en junio.</p>
    <p>Diez semanas, con unos 25 días de voluntariado dentro. El visado da hasta un año desde la entrada: si la experiencia lo pide, se puede alargar trabajando de forma esporádica. Aquí no lo contamos, porque se descolocaría todo lo de después.</p>
  </div>

  <p class="flag"><b>La working holiday:</b> se presenta el 28 de diciembre en Madrid y se recoge entre el 11 y el 20 de enero. Todo el detalle, en el documento de la working holiday. Al entrar dan tarjeta de residente; hay que empadronarse en 14 días desde que tengamos domicilio y darse de alta en el seguro nacional de salud. Permite trabajar de forma esporádica y hacer voluntariado; nada en entretenimiento para adultos ni juego. Como salimos en junio y no volvemos, no hace falta permiso de reentrada.</p>

  <p class="flag"><b>Si no nos la dan:</b> se sigue con la guía de respaldo, con Japón de agosto a octubre como turistas y sin voluntariado.</p>

  <p class="flag"><b>El coche en Hokkaido:</b> dos semanas y media no llegan al alquiler mensual, pero se puede contratar por semanas, que sale bastante más barato que por días. El permiso internacional español vale en Japón un año desde la entrada, también con working holiday. Seguro CDW obligatorio.</p>

  <p class="flag"><b>Trenes:</b> el JR Pass nacional se ha puesto muy caro y para viaje lento sale mal — compensan más los pases regionales y los billetes sueltos. El Seishun 18 Kippu tiene un periodo de primavera, de marzo a abril, que nos cae al llegar.</p>

  <p class="flag"><b>Osos:</b> 2025 fue el peor año registrado en Japón, con 13 muertos, y 2026 va igual o peor, sobre todo en Tohoku y Hokkaido. En primavera salen de hibernar con hambre. No cambia la ruta, pero sí la forma de acampar y caminar: espray antiosos, cascabel, nada de comida en la tienda, y evitar el amanecer y el atardecer en el bosque.</p>
</section>

'''

# ---------- 4 MONGOLIA ----------
mo=sec('5')
mo_fig=figure(mo)
mo_flags=mo[mo.index('  <p class="flag"><b>Las motos:</b>'):mo.index('</section>')]
mo_flags=rep(mo_flags,'que es exactamente lo que conviene con medio año de carné.</p>','que es exactamente lo que conviene con poco rodaje.</p>')
mongolia='''<!-- ============ 4 MONGOLIA ============ -->
<section class="stage">
  <div class="stage-head">
    <div class="num">04</div>
    <h2>Mongolia</h2>
  </div>
  <p class="when">6 DE JUNIO → 15 DE JULIO · ~6 SEMANAS · MOTOS DE PASTOR</p>

  <p><b>Cuarenta días por la estepa central y Khövsgöl, y el final en el Naadam de Ulán Bator.</b> Unos 2.000 km en quince jornadas de dos o tres horas, con la mayor parte del tiempo sin tocar la moto. Ni Gobi ni Altái: quedan lejos y obligarían a etapas largas de puro trámite.</p>

'''+mo_fig+'''
  <div class="weeks">
    <div class="wk">
      <p class="wk-label">Días 1–5</p>
      <p class="wk-title">Ulán Bator y arranque suave</p>
      <p>Alquiler de las motos y del equipo de acampada —tienda, sacos, esterillas y hornillo—, compra de lo que falte y unos días de ciudad. Buena parte de las noches serán en tienda: en Mongolia la acampada libre es gratis y normal. Primera salida corta a Terelj, a una hora, para probar las motos y que ella coja el punto a la pista.</p>
    </div>

    <div class="wk">
      <p class="wk-label">Días 6–15</p>
      <p class="wk-title">Kharkhorin, el Orkhon y Tsenkher</p>
      <p>Los 380 km hasta Kharkhorin en tres jornadas cortas: parque de Hustai, con los últimos caballos salvajes del mundo; el lago Ögii; y la antigua capital de Gengis Kan. Después, base en el valle del Orkhon con la cascada, las termas de Tsenkher y parada en Tsetserleg.</p>
    </div>

    <div class="wk">
      <p class="wk-label">Días 16–21</p>
      <p class="wk-title">Terkhiin Tsagaan</p>
      <p>El lago blanco entre conos volcánicos, a dos etapas cortas de Tsenkher. Caballos, caminatas y noches en campamentos de gers.</p>
    </div>

    <div class="wk">
      <p class="wk-label">Días 22–31</p>
      <p class="wk-title">Mörön y Khövsgöl</p>
      <p>Tres o cuatro etapas hasta Mörön, para reabastecerse, y después el lago Khövsgöl, pegado a Siberia, con bosque en las orillas y agua transparente. Aquí no se conduce: cinco o seis días en el mismo sitio.</p>
    </div>

    <div class="wk">
      <p class="wk-label">Días 32–40</p>
      <p class="wk-title">Amarbayasgalant y el Naadam</p>
      <p>Vuelta hacia el este por Erdenet y el monasterio de Amarbayasgalant, uno de los pocos que sobrevivieron a las purgas de los años treinta, devolución de las motos y <b>el Naadam de Ulán Bator, del 11 al 15 de julio</b>: lucha, tiro con arco y carreras de caballos. Si vamos justos, se recorta Khövsgöl, no el margen: en Mongolia el colchón no es opcional.</p>
    </div>
  </div>

  <div class="why">
    <h3>Por qué aquí y por qué ahora</h3>
    <p>No hay alternativa. Mongolia es transitable de junio a agosto y punto: en mayo aún hay barro y deshielo, en septiembre entra el frío. Junio tiene además la estepa verde y menos gente que julio, y el Naadam cierra la etapa.</p>
    <p>El rodaje es más corto que en el plan de respaldo: la Cordillera de Filipinas para él y los scooters de Taiwán para los dos. Por eso la primera semana es suave y cerca de Ulán Bator.</p>
  </div>

'''+mo_flags+'''
  <p class="flag"><b>El Naadam:</b> Ulán Bator se llena y los precios suben esos días. Reservar el alojamiento de las últimas noches con tiempo, y las entradas a la ceremonia de apertura del estadio, el 11 de julio.</p>

  <p class="flag"><b>Visado:</b> con 40 días hace falta el e-visa de 30 y la ampliación de otros 30, como en el plan de respaldo. El e-visa se pide en mayo desde Japón.</p>
</section>

'''

# ---------- 5 INDONESIA ----------
indonesia='''<!-- ============ 5 INDONESIA ============ -->
<section class="stage">
  <div class="stage-head">
    <div class="num">05</div>
    <h2>Indonesia</h2>
  </div>
  <p class="when">16 DE JULIO → 24 DE AGOSTO · ~6 SEMANAS · FERRIS Y SCOOTER · POR DECIDIR CON SRI LANKA</p>

  <p><b>El verano en el único sitio de la zona que está seco: las islas al este de Bali.</b> Lombok, Flores y Komodo, con buceo de primera, volcanes y pueblos, a precios parecidos a los de Vietnam. Bali solo de paso, porque en julio y agosto está lleno y caro.</p>

  <figure>
    <div class="mapbox">
      <div class="legend">
        <div><span class="k">1</span> <b>Bali</b> · llegada, de paso</div>
        <div><span class="k">2</span> <b>Lombok</b> · sur y Gili Air</div>
        <div><span class="k">3</span> <b>Labuan Bajo</b> · Komodo</div>
        <div><span class="k">4</span> <b>Bajawa</b> · pueblos ngada</div>
        <div><span class="k">5</span> <b>Moni</b> · Kelimutu</div>
        <div><span class="k">6</span> <b>Flores</b> · vuelta y vuelo</div>
      </div>
    </div>
    <figcaption>DE OESTE A ESTE · BALI → LOMBOK → FLORES</figcaption>
  </figure>

  <div class="weeks">
    <div class="wk">
      <p class="wk-label">Semanas 1–2</p>
      <p class="wk-title">Lombok, despacio</p>
      <p>Llegada a Bali y salto a Lombok en ferry rápido. El sur, alrededor de Kuta Lombok, con playas y surf y mucho menos turismo que Bali. Y unos días en Gili Air, sin coches, con tortugas a esnórquel desde la playa. Si apetece, el Rinjani: dos o tres días de trekking con guía hasta el borde del cráter.</p>
    </div>

    <div class="wk">
      <p class="wk-label">Semanas 3–4</p>
      <p class="wk-title">Labuan Bajo y Komodo</p>
      <p>Vuelo corto a Labuan Bajo, en Flores. El parque de Komodo es de los mejores sitios de buceo del mundo: mantas, tiburones y corriente fuerte. Muchas inmersiones piden Advanced, así que es el sitio para que él se lo saque. Y los dragones de Komodo, en libertad y con guardas del parque.</p>
    </div>

    <div class="wk">
      <p class="wk-label">Semanas 5–6</p>
      <p class="wk-title">Flores por tierra</p>
      <p>La carretera transflores, en scooter por tramos o en coche compartido: Ruteng y sus arrozales en tela de araña, Bajawa con los pueblos tradicionales ngada a los pies del volcán Inerie, y Moni para subir al amanecer a los lagos de colores del Kelimutu. Vuelo a Bali y de ahí a Kota Kinabalu, con escala en Kuala Lumpur.</p>
    </div>
  </div>

  <div class="why">
    <h3>Por qué aquí y por qué ahora</h3>
    <p>Julio y agosto son plena estación seca en las islas menores de la Sonda, justo cuando casi todo el resto del sudeste asiático está en monzón. Y es de lo más barato del viaje: unos 35 € al día los dos.</p>
    <p>Además encaja con lo que nos gusta: buceo sin cebo en un parque nacional, volcanes que se suben andando, y una semana larga de playa tranquila después de seis semanas de estepa.</p>
  </div>

  <p class="flag"><b>Visado:</b> visado a la llegada, 500.000 rupias por persona, unos 30 €, para 30 días y prorrogable una vez otros 30. Con 40 días hay que prorrogarlo: se hace por internet o en la oficina de inmigración antes de que venza. Antes de volar, rellenar la tarjeta digital de llegada All Indonesia. Y en Bali, la tasa turística de 150.000 rupias por cabeza.</p>

  <p class="flag"><b>Con nuestro criterio:</b> nada de carros de caballos en las Gili, que es como se mueven allí los turistas; se va a pie o en bici. Nada de café de civeta, que sale de animales enjaulados. Y en Komodo, los dragones solo con guarda y sin comida.</p>

  <p class="flag"><b>Comer vegetariano es fácil:</b> tempeh, tofu, gado-gado y nasi campur sin carne están en todas partes.</p>

  <p class="flag"><b>La alternativa, Sri Lanka:</b> en julio y agosto está seca la costa este, Trincomalee y Arugam Bay, y en agosto los elefantes salvajes se juntan en Minneriya, el gran encuentro de elefantes en libertad de Asia. Para españoles, la autorización de entrada es gratis desde el 25 de mayo de 2026, para 30 días, y prorrogable pagando. La comida vegetariana es todavía más fácil. La pega: solo está seca media isla, y queda más lejos de Borneo. Lo decidimos sobre la marcha.</p>
</section>

'''

# ---------- 6 BORNEO ----------
bo=renum(sec('4'),'06')
bo=bo.replace('<!-- ============ 4 BORNEO','<!-- ============ 6 BORNEO')
bo=rep(bo,'18 DE MAYO → 15 DE JUNIO · ~4 SEMANAS · SIN MOTOS','25 DE AGOSTO → 21 DE SEPTIEMBRE · ~4 SEMANAS · SIN MOTOS')
bo=rep(bo,'Es el cierre del mes de descanso, justo antes de Mongolia.</p>','Es el cierre del mes tranquilo, justo antes de las motos de Vietnam.</p>')
bo=sub(bo,r'<p>Mayo cae entre monzones, que es la ventana buena\..*?</p>',
       '<p>Agosto y septiembre caen dentro de la temporada seca de Sabah, que va de marzo a octubre. Y funciona como mes tranquilo entre la playa de Indonesia y las motos de Vietnam.</p>')
bo=sub(bo,r'  <p class="flag"><b>La salida, por Seúl:</b>.*?</p>\n',
       '  <p class="flag"><b>La salida:</b> de Kota Kinabalu o de Tawau a Hanói, con escala en Kuala Lumpur. Sin hueco que rellenar: Vietnam empieza al día siguiente.</p>\n\n  <p class="flag"><b>Danum en temporada alta:</b> las agencias cuentan como temporada alta del 15 de julio al 15 de octubre. Al centro de investigación conviene escribirle en diciembre y reservar en cuanto sepamos que nos dan la working holiday.</p>\n')

# ---------- 7 VIETNAM NORTE ----------
vietnam='''<!-- ============ 7 VIETNAM ============ -->
<section class="stage">
  <div class="stage-head">
    <div class="num">07</div>
    <h2>Vietnam · el norte</h2>
  </div>
  <p class="when">22 DE SEPTIEMBRE → 10 DE OCTUBRE · ~3 SEMANAS · DOS 50 CC</p>

  <p><b>Solo el norte, en la época de la cosecha.</b> Hanoi, el bucle de Ha Giang con las terrazas de arroz doradas, y Ninh Binh, en dos 50 cc compradas en Hanoi, que son las únicas motos que podemos conducir legalmente. El centro y el sur se quedan fuera: en septiembre y octubre la costa central está en plena época de tifones e inundaciones. Y de aquí a China se pasa por tierra.</p>

  <div class="weeks">
    <div class="wk">
      <p class="wk-label">22–26 sep</p>
      <p class="wk-title">Hanoi y las motos</p>
      <p>Llegada desde Kuala Lumpur, unos días de ciudad y compra de dos 50 cc de marchas, con los papeles en regla y el motor original. Casco, guantes y chaqueta los traemos de Mongolia. Autobús nocturno a Ha Giang con las motos en la bodega.</p>
    </div>

    <div class="wk">
      <p class="wk-label">27 sep – 2 oct</p>
      <p class="wk-title">El bucle de Ha Giang</p>
      <p>Unos 350 km en cinco etapas, durmiendo en casas de familias y con las mochilas grandes guardadas en la ciudad de Ha Giang. Karst vertical, el paso de Ma Pi Leng, pueblos hmong, y a finales de septiembre el arroz amarillo en las terrazas. El alojamiento tramita el permiso de zona fronteriza. Si ella prefiere no conducir aquí, <i>easy rider</i> de agencia con licencia. Vuelta a Hanoi en autobús nocturno.</p>
    </div>

    <div class="wk">
      <p class="wk-label">3–7 oct</p>
      <p class="wk-title">Ninh Binh</p>
      <p>De Hanoi a Ninh Binh en moto, 95 km por llano, y unos días en barca entre karst y por los alrededores. Vuelta a Hanoi y venta de las motos, que en 50 cc es fácil porque son las de los estudiantes.</p>
    </div>

    <div class="wk">
      <p class="wk-label">8–10 oct</p>
      <p class="wk-title">Lao Cai y la frontera</p>
      <p>Tren nocturno a Lao Cai, y si apetece un día en Sapa. Cruce a pie a Hekou, en China, el 11 de octubre.</p>
    </div>
  </div>

  <div class="why">
    <h3>Por qué aquí y por qué ahora</h3>
    <p>El norte de Vietnam tiene dos buenas épocas, la primavera y el otoño, y en este plan la primavera es de Japón. Finales de septiembre y primeros de octubre son el final de las lluvias y la cosecha del arroz, que es cuando las terrazas están más bonitas. Y de Hanoi a Yunnan se va por tierra.</p>
    <p>Es también el país más barato del viaje: 30 € al día los dos.</p>
  </div>

  <p class="flag"><b>Por qué 50 cc:</b> Vietnam solo reconoce el permiso internacional del Convenio de Viena de 1968, y España solo expide el de Ginebra de 1949. Con una moto de 110 o 150 iríamos sin carné y sin seguro. Las de menos de 50 cc no necesitan carné en Vietnam, solo matrícula y casco. Hay que confirmarlo por escrito con la aseguradora. Al comprar: papeles que digan 50 cc y motor original; si el anuncio dice "up máy", descartada. Frenos de tambor: en las bajadas largas, marcha corta y freno motor. Detalle en el documento de la moto.</p>

  <p class="flag"><b>El tiempo:</b> a finales de septiembre todavía puede entrar algún tifón por el golfo de Tonkín. Si pilla, se cambia el orden y se hace Ninh Binh antes que Ha Giang.</p>

  <p class="flag"><b>Visado:</b> con 19 días basta la exención de 45 días para españoles, vigente hasta marzo de 2028. Sin e-visa. Desde julio de 2026 hay una declaración de salud obligatoria al entrar y al salir del país.</p>

  <p class="flag"><b>Si queremos más Vietnam,</b> los días salen de Indonesia o de Tailandia. El centro y el sur quedan para otro viaje, o para la guía de respaldo.</p>
</section>

'''

# ---------- 8 YUNNAN ----------
yu=renum(sec('7'),'08')
yu=yu.replace('<!-- ============ 7 YUNNAN','<!-- ============ 8 YUNNAN')
yu=rep(yu,'13 DE OCTUBRE → 12 DE NOVIEMBRE · 30 DÍAS EXACTOS · TREN Y AUTOBÚS','11 DE OCTUBRE → 9 DE NOVIEMBRE · 30 DÍAS · TREN Y AUTOBÚS')
yu=rep(yu,'Entrada por Kunming y subida suave.','Entrada por tierra desde Vietnam: a pie de Lao Cai a Hekou y tren a Kunming. Después, subida suave.')
yu=rep(yu,'y vuelo desde Kunming a Bangkok el 12 de noviembre.','y vuelo desde Kunming a Bangkok el 9 de noviembre.')
yu=rep(yu,'Entrando el 13 de octubre, Deqin cae a primeros de noviembre','Entrando el 11 de octubre, Deqin cae a finales de octubre')
yu=rep(yu,'Se compra en el aeropuerto de Kunming con el pasaporte','Se compra en Kunming con el pasaporte')
yu=yu.replace('</section>','''  <p class="flag"><b>La frontera:</b> en Hekou revisan a fondo, a veces el móvil y la mochila. Nada de mapas o libros con temas delicados para China, ni drones. Si China no renueva la exención de 30 días, hace falta visado L, y pedirlo en Vietnam como turistas no está claro: el plan B es tramitarlo en Hong Kong, de camino desde Borneo. Lo sabremos en diciembre.</p>
</section>''',1)

# ---------- 9 TAILANDIA ----------
th=renum(sec('8'),'09')
th=th.replace('<!-- ============ 8 TAILANDIA','<!-- ============ 9 TAILANDIA')
th=rep(th,'12 DE NOVIEMBRE → 20 DE DICIEMBRE · ~5,5 SEMANAS · SIN PLAN','10 DE NOVIEMBRE → 20 DE DICIEMBRE · ~6 SEMANAS · SIN PLAN')
th=rep(th,'Cinco semanas y media quietos en el mar de Andamán para cerrar once meses de movimiento, con dos de voluntariado por medio, y en casa para Navidad.','Seis semanas quietos en el mar de Andamán para cerrar once meses de movimiento, y en casa para Navidad.')
th=rep(th,'<p class="wk-title">Quietos, y dos semanas de voluntariado</p>','<p class="wk-title">Quietos</p>')
th=rep(th,'Playa, arrecife y no hacer nada, con unos quince días de workaway en un bungalow o una escuela de buceo de la misma costa. ','Playa, arrecife y no hacer nada. Sin voluntariado: aquí es ilegal, y con el de Japón no hace falta. ')
th=sub(th,r'Para dos personas y cinco semanas y media, con quince días de voluntariado dentro, unos 1\.200 €','Para dos personas y seis semanas, unos 1.660 €')
th=rep(th,'Nosotros estamos 38 días.','Nosotros estamos 41 días.')
th=rep(th,'Se pide desde Japón, entre finales de agosto y septiembre.','Se pide desde Borneo o Vietnam, entre mediados de septiembre y octubre.')

# ---------- PRESUPUESTO ----------
pres='''<!-- ============ PRESUPUESTO ============ -->
<section class="close">
  <h3>El presupuesto</h3>
  <p>Solo gastos <b>del viaje</b>: alojamiento, comida, transporte dentro de cada país, alquileres, actividades, vuelos y seguro. Fuera queda todo lo previo a salir — carné, equipación, mochilas, vacunas.</p>

  <p>Hostales y habitaciones baratas, comida local, y <b>25 días de voluntariado en Japón</b>, legales con la working holiday. Nada contado en otros países. Las cifras están en la pestaña "Plan WH" de la hoja de presupuesto.</p>

  <table class="lic">
    <tr><td class="c"><b>63 €/día</b></td><td><span class="country">Filipinas · 34 días juntos · 2.130 €</span>Igual que en el plan de respaldo: vuelos internos, el esnórquel con ballena y scooters sueltos. El buceo y los doce días por separado van aparte.</td></tr>
    <tr><td class="c"><b>75 €/día</b></td><td><span class="country">Taiwán · 18 días · 1.344 €</span>Caro de dormir y barato de comer, con scooters sueltos, el ferry a Isla Verde y el tren rápido de vuelta.</td></tr>
    <tr><td class="c"><b>64 €/día</b></td><td><span class="country">Japón · 70 días · 4.480 €</span>Diez semanas con 25 días de voluntariado dentro, que ahorran unos 1.300 €. Coche en Hokkaido por semanas, trenes regionales y la Ruta Alpina.</td></tr>
    <tr><td class="c"><b>72 €/día</b></td><td><span class="country">Mongolia · 40 días · 2.870 €</span>Vivir sale por 25 € al día los dos, acampando buena parte de las noches. Lo que pesa son las motos, unos 910 €, el equipo de moto y de acampada, y el Naadam.</td></tr>
    <tr><td class="c"><b>57 €/día</b></td><td><span class="country">Indonesia · 40 días · 2.270 €</span>El día a día, unos 35 € los dos. Lo que sube es el buceo en Komodo y los saltos entre islas.</td></tr>
    <tr><td class="c"><b>97 €/día</b></td><td><span class="country">Borneo · 28 días · 2.712 €</span><b>El más caro por día.</b> El lodge del Kinabatangan, tres noches en Danum y el buceo, concentrados en un mes.</td></tr>
    <tr><td class="c"><b>50 €/día</b></td><td><span class="country">Vietnam norte · 19 días · 950 €</span>Dos 50 cc por unos 700 €, recuperando unos 500 al venderlas en Hanoi, y los autobuses con las motos a Ha Giang. <b>El día de más más barato del viaje: 30 €.</b></td></tr>
    <tr><td class="c"><b>66 €/día</b></td><td><span class="country">Yunnan · 30 días · 1.970 €</span>Barato de dormir y de comer, pero las entradas a parques en China suben la cuenta más de lo que uno espera.</td></tr>
    <tr><td class="c"><b>41 €/día</b></td><td><span class="country">Tailandia · 41 días · 1.662 €</span>Playa barata para terminar, ya sin voluntariado.</td></tr>
  </table>

  <div class="why">
    <h3>El total</h3>
    <p>Nueve países juntos: <b>20.388 €</b>. Lo de cada uno por su lado en Filipinas: <b>2.020 €</b>. Vuelos internacionales: <b>4.270 €</b>. Seguro, visados, SIMs y comisiones: <b>3.060 €</b>. Más un 12 % de imprevistos, <b>3.569 €</b>.</p>
    <p style="font-family:var(--display);font-size:24px;line-height:1.25;margin:16px 0 10px;color:var(--buoy)">33.307 € los dos</p>
    <p>Son 334 días, del 21 de enero al 20 de diciembre: <b>100 € al día entre los dos, 50 € por persona.</b></p>
    <p>Sobre los 30.000 € de fondo común nos pasamos en <b>3.307 €</b>, unos 140 € menos que con el plan de respaldo. La diferencia de verdad no está en el total sino en el riesgo: aquí todo el voluntariado contado es legal, y en el de respaldo estaba en Japón y Tailandia, donde no lo es.</p>
  </div>

  <p class="flag"><b>Dónde salen baratos los días y dónde caros.</b> Lo que cuesta <i>un día de más</i>: Vietnam 30 €, Tailandia 32, Indonesia 35, Yunnan 36 (pero el visado no deja pasar de 30 días), Filipinas 40, Mongolia 42 acampando, Borneo 44, Taiwán 58, Japón 60. Un día de voluntariado en Japón, 8 €.</p>

  <div class="why">
    <h3>Total por persona</h3>
    <p style="font-family:var(--display);font-size:22px;line-height:1.3;margin:12px 0 8px;color:var(--buoy)">Ella: 16.418 €<br>Él: 16.888 €</p>
    <p>Unos 470 € de diferencia, y casi toda es el curso de buceo de Filipinas. El Advanced en Komodo, si él se lo saca, va fuera del total.</p>
  </div>

  <p class="flag"><b>El colchón de imprevistos no es opcional.</b> Once meses dan para una avería seria de moto, un vuelo perdido, un cambio de plan por tifones o cierres de carretera, y algún susto médico con franquicia.</p>

  <p class="flag"><b>Dónde recortar:</b> más días de voluntariado en Japón, que es donde más rinde, a 52 € por día. Después, semanas de Japón o Mongolia por Indonesia o Vietnam. Y luego el buceo, que entre Filipinas, Komodo y Mabul es la partida opcional más grande.</p>

  <p class="flag"><b>Fiabilidad:</b> lo más incierto son los vuelos de Ulán Bator a Indonesia y de Indonesia a Borneo, el alquiler de las motos en Mongolia, y los precios de Japón en temporada de cerezos. Precios de 2026 para un viaje de 2027.</p>
</section>

'''

antes='''<!-- ============ ANTES DE SALIR ============ -->
<section class="close">
  <h3>Antes de salir</h3>
  <p>Los trámites van en documentos aparte, porque cada uno tiene su propio calendario.</p>

  <table class="lic">
    <tr>
      <td class="c"><span class="tag t-alta">28 dic</span></td>
      <td><span class="country">Working holiday de Japón</span>
      Cita en la Embajada de Japón en Madrid, los dos. Certificado médico desde el 7 de diciembre, certificado del banco desde el 13, 4.000 € en la cuenta de cada uno, y reserva de vuelo con entrada en Japón el 27 de marzo. Recogida entre el 11 y el 20 de enero. <b>De esto depende qué plan vale.</b> Detalle en el documento de la working holiday.</td>
    </tr>
    <tr>
      <td class="c"><span class="tag t-alta">Urgente</span></td>
      <td><span class="country">Vacunas</span>
      La dengue y la hepatitis A ya están puestas y la rabia tiene fecha. Falta la médica de cabecera para la encefalitis japonesa y la tifoidea, y en esa misma cita, el certificado médico para la working holiday.</td>
    </tr>
    <tr>
      <td class="c"><span class="tag t-alta">Diciembre</span></td>
      <td><span class="country">La moto y el seguro</span>
      El A2, el permiso internacional y el seguro. Al contratarlo, preguntar por escrito si cubre las 50 cc en Vietnam y la moto en Mongolia con el permiso español.</td>
    </tr>
    <tr>
      <td class="c"><span class="tag t-media">Vigilar</span></td>
      <td><span class="country">Visados y trámites</span>
      Igual que en el plan de respaldo, más Indonesia o Sri Lanka y la entrada por tierra en China. Las exenciones de China y Mongolia siguen siendo las dos variables.</td>
    </tr>
  </table>

  <h3>Vuelos</h3>
  <table class="lic">
    <tr>
      <td class="c"><span class="tag t-baja">Hecho</span></td>
      <td><span class="country">España → Manila · comprado</span>
      21 de enero, 770 € los dos, con escala de día en Shanghái. El siguiente es Manila → Taipéi del 9 de marzo, que lo pide el e-visa de Filipinas.</td>
    </tr>
    <tr>
      <td class="c"><span class="tag t-media">Tras el visado</span></td>
      <td><span class="country">Taipéi → Tokio, 27 de marzo</span>
      Para la cita basta una reserva. Se compra en cuanto tengamos el visado en la mano, a mediados de enero.</td>
    </tr>
    <tr>
      <td class="c"><span class="tag t-baja">Sobre la marcha</span></td>
      <td><span class="country">El resto</span>
      Tokio → Ulán Bator, Ulán Bator → Indonesia, Indonesia → Kota Kinabalu, Borneo → Hanói, Kunming → Bangkok y Bangkok → España. Los de Mongolia son los que más conviene mirar con tiempo, por el Naadam.</td>
    </tr>
  </table>
</section>

'''

cierre='''<!-- ============ CIERRE ============ -->
<section class="close">
  <h3>Por qué este orden y no otro</h3>
  <ol class="reasons">
    <li><b>El visado de Japón manda.</b> Hay que entrar antes de que pasen tres meses desde que lo emiten, así que Japón va justo después de Taiwán.</li>
    <li><b>Taiwán tiene fecha impuesta.</b> Los amigos están en Ruifang en marzo, y marzo es además su segunda mejor época.</li>
    <li><b>Mongolia solo existe en verano,</b> y del norte de Japón hay vuelo directo a Ulán Bator.</li>
    <li><b>La segunda mitad del verano va donde está seco:</b> Indonesia, y después Borneo.</li>
    <li><b>El norte de Vietnam en otoño,</b> y de ahí a Yunnan por tierra, que en octubre está en su mejor momento.</li>
    <li><b>Termina bajando, no subiendo.</b> Semana de descompresión en Yunnan y seis semanas de playa barata en Tailandia.</li>
  </ol>

  <h3>Lo que queda abierto</h3>
  <p>Ordenado por cuándo corre prisa.</p>
  <ul class="open">
    <li><b>La working holiday, el 28 de diciembre.</b> Si nos la dan, vale esta guía; si no, la de respaldo.</li>
    <li><b>Danum Valley: escribir al centro en diciembre</b> para confirmar el precio de tres noches a finales de agosto o septiembre, y reservar en cuanto tengamos el visado.</li>
    <li><b>Mongolia y Vietnam: el seguro, en diciembre.</b> Preguntar por escrito si cubre la moto en Mongolia con el permiso español y las 50 cc en Vietnam.</li>
    <li><b>Filipinas: Bicol y los tiburones ballena.</b> Si el Mayón sigue en alerta 3, Bicol se queda en tres o cuatro días o se cae, y los tiburones ballena se ven en Pintuyan, en Leyte del Sur. Decidir a primeros de enero.</li>
    <li><b>Japón: dónde hacer el voluntariado</b> y dónde empadronarnos. Buscar anfitrión en febrero o marzo para mediados de abril.</li>
    <li><b>Indonesia o Sri Lanka.</b> Se decide sobre la marcha, como muy tarde en junio.</li>
    <li><b>Borneo: cuántos días en Semporna.</b> O más días en Kundasang, o unos días en la costa de Kudat, o acortar Borneo.</li>
    <li><b>China: exención o visado.</b> Si en diciembre no han renovado la exención, el visado L habrá que tramitarlo en Hong Kong, de camino desde Borneo.</li>
    <li><b>Vietnam: Ha Giang para ella,</b> conduciendo o con <i>easy rider</i>.</li>
    <li><b>El A2,</b> para ir con una moto o con dos en Taiwán y la Cordillera.</li>
  </ul>
</section>

'''

doc=head+header+fil+taiwan+japon+mongolia+indonesia+bo+vietnam+yu+th+pres+antes+cierre+'</div>\n</body>\n</html>\n'
open(OUT,'w',encoding='utf-8').write(doc)
for t in ['p','li','ul','ol','tr','td','div','section','figure','b','i','table','svg']:
    a=len(re.findall(r'<%s[ >]'%t,doc)); b=doc.count('</%s>'%t)
    assert a==b,(t,a,b)
print('ok', len(doc))
