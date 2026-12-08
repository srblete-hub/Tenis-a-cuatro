/* Código compartido por la pantalla (index.html) y el mando (mando.html):
   personajes (opciones + dibujo 2D + cara) y conexión entre dispositivos. */
(function (W) {
  'use strict';

  // ---------- Personajes ----------
  const OPC = {
    piel: ['#f8dcc4', '#f1c7a1', '#e0a878', '#c68a5b', '#9a6540', '#6b4226'],
    peloColor: ['#1d1a18', '#4a2f1d', '#8a5a2b', '#c9a15a', '#e8d28a', '#b5482a', '#8d8d93', '#e9e9ee', '#d94f8c', '#3f7fd6'],
    ojoColor: ['#2b1d14', '#5a3a1e', '#2f6b3a', '#2d6fb0', '#6d7480'],
    color: ['#e5484d', '#f08c2e', '#f2c230', '#5bb85d', '#1f9d8b', '#2f7fe0', '#6a5be2', '#d457b0', '#8a5a2b', '#3a3f4a'],
    pelo: ['Sin pelo', 'Corto', 'Flequillo', 'Media melena', 'Largo', 'Coleta', 'Cresta', 'Rizado', 'Moños'],
    ojos: ['Redondos', 'Ovalados', 'Almendra', 'Dormidos', 'Sonrientes'],
    cejas: ['Sin cejas', 'Rectas', 'Arqueadas', 'Gruesas'],
    nariz: ['Sin nariz', 'Pequeña', 'Redonda'],
    boca: ['Sonrisa', 'Risa', 'Seria', 'Sorpresa', 'De lado'],
    gafas: ['Sin gafas', 'Redondas', 'Cuadradas', 'De sol'],
    barba: ['Sin barba', 'Bigote', 'Perilla', 'Barba'],
  };
  const CAMPOS = ['piel', 'pelo', 'peloColor', 'ojos', 'ojoColor', 'cejas', 'nariz', 'boca', 'gafas', 'barba', 'color'];

  function azar(n) { return Math.floor(Math.random() * n); }
  function personajeAzar(nombre) {
    const a = { nombre: nombre || 'Jugador' };
    CAMPOS.forEach(k => { a[k] = azar(OPC[k].length); });
    if (Math.random() < 0.65) a.gafas = 0;
    if (Math.random() < 0.7) a.barba = 0;
    a.peloColor = azar(6);
    return a;
  }
  function sanear(a) {
    const o = { nombre: String((a && a.nombre) || 'Jugador').slice(0, 12) };
    CAMPOS.forEach(k => {
      const v = a ? (a[k] | 0) : 0;
      o[k] = Math.max(0, Math.min(OPC[k].length - 1, v));
    });
    return o;
  }

  // Cara: se usa igual en el dibujo 2D y en la textura de la cabeza 3D.
  function dibujarCara(c, a, cx, cy, r) {
    const ojoY = cy - r * 0.08, sep = r * 0.36, t = r * 0.115;
    const oscuro = '#2a1d16';
    c.lineCap = 'round'; c.lineJoin = 'round';
    // barba (debajo de todo)
    c.fillStyle = OPC.peloColor[a.peloColor];
    if (a.barba === 3) {
      c.beginPath(); c.moveTo(cx - r * 0.62, cy + r * 0.12);
      c.quadraticCurveTo(cx - r * 0.6, cy + r * 0.95, cx, cy + r * 0.98);
      c.quadraticCurveTo(cx + r * 0.6, cy + r * 0.95, cx + r * 0.62, cy + r * 0.12);
      c.quadraticCurveTo(cx + r * 0.3, cy + r * 0.3, cx, cy + r * 0.26);
      c.quadraticCurveTo(cx - r * 0.3, cy + r * 0.3, cx - r * 0.62, cy + r * 0.12); c.fill();
    } else if (a.barba === 2) {
      c.beginPath(); c.ellipse(cx, cy + r * 0.68, r * 0.2, r * 0.17, 0, 0, 7); c.fill();
    }
    // ojos
    for (var s of [-1, 1]) {
      const x = cx + s * sep;
      c.fillStyle = oscuro; c.strokeStyle = oscuro; c.lineWidth = r * 0.055;
      if (a.ojos === 0) { c.beginPath(); c.arc(x, ojoY, t, 0, 7); c.fill(); }
      else if (a.ojos === 1) { c.beginPath(); c.ellipse(x, ojoY, t * 0.85, t * 1.45, 0, 0, 7); c.fill(); }
      else if (a.ojos === 2) {
        c.fillStyle = '#fff'; c.beginPath(); c.ellipse(x, ojoY, t * 1.7, t * 1.05, 0, 0, 7); c.fill(); c.stroke();
        c.fillStyle = OPC.ojoColor[a.ojoColor]; c.beginPath(); c.arc(x, ojoY, t * 0.85, 0, 7); c.fill();
        c.fillStyle = '#111'; c.beginPath(); c.arc(x, ojoY, t * 0.4, 0, 7); c.fill();
      } else if (a.ojos === 3) {
        c.beginPath(); c.arc(x, ojoY, t * 1.2, 0, Math.PI); c.fill();
        c.beginPath(); c.moveTo(x - t * 1.5, ojoY); c.lineTo(x + t * 1.5, ojoY); c.stroke();
      } else {
        c.beginPath(); c.arc(x, ojoY + t * 0.6, t * 1.3, Math.PI * 1.1, Math.PI * 1.9); c.stroke();
      }
      if (a.ojos < 2) { c.fillStyle = OPC.ojoColor[a.ojoColor]; c.beginPath(); c.arc(x, ojoY, t * 0.42, 0, 7); c.fill(); }
      // cejas
      if (a.cejas) {
        c.strokeStyle = OPC.peloColor[a.peloColor]; c.lineWidth = r * (a.cejas === 3 ? 0.1 : 0.06);
        const y = ojoY - r * 0.26; c.beginPath();
        if (a.cejas === 1) { c.moveTo(x - t * 1.6, y); c.lineTo(x + t * 1.6, y); }
        else if (a.cejas === 2) { c.moveTo(x - t * 1.7, y + t * 0.5); c.quadraticCurveTo(x, y - t * 1.1, x + t * 1.7, y + t * 0.5); }
        else { c.moveTo(x - s * t * 1.7, y + t * 0.7); c.lineTo(x + s * t * 1.7, y - t * 0.5); }
        c.stroke();
      }
    }
    // nariz
    c.strokeStyle = 'rgba(60,30,15,.55)'; c.lineWidth = r * 0.045;
    if (a.nariz === 1) { c.beginPath(); c.arc(cx, cy + r * 0.12, r * 0.07, 0.2, Math.PI - 0.2); c.stroke(); }
    else if (a.nariz === 2) { c.beginPath(); c.arc(cx, cy + r * 0.14, r * 0.1, 0, 7); c.stroke(); }
    // boca
    const by = cy + r * 0.44;
    c.strokeStyle = '#5a1f1a'; c.fillStyle = '#7a2622'; c.lineWidth = r * 0.06; c.beginPath();
    if (a.boca === 0) { c.arc(cx, by - r * 0.12, r * 0.27, 0.25 * Math.PI, 0.75 * Math.PI); c.stroke(); }
    else if (a.boca === 1) {
      c.moveTo(cx - r * 0.27, by - r * 0.03); c.quadraticCurveTo(cx, by + r * 0.34, cx + r * 0.27, by - r * 0.03); c.closePath(); c.fill();
      c.fillStyle = '#fff'; c.fillRect(cx - r * 0.17, by - r * 0.03, r * 0.34, r * 0.06);
    }
    else if (a.boca === 2) { c.moveTo(cx - r * 0.18, by + r * 0.03); c.lineTo(cx + r * 0.18, by + r * 0.03); c.stroke(); }
    else if (a.boca === 3) { c.ellipse(cx, by + r * 0.04, r * 0.09, r * 0.12, 0, 0, 7); c.fill(); }
    else { c.moveTo(cx - r * 0.16, by + r * 0.06); c.quadraticCurveTo(cx + r * 0.08, by + r * 0.1, cx + r * 0.24, by - r * 0.06); c.stroke(); }
    // bigote
    if (a.barba === 1 || a.barba === 3) {
      c.strokeStyle = OPC.peloColor[a.peloColor]; c.lineWidth = r * 0.09; c.beginPath();
      c.moveTo(cx - r * 0.26, cy + r * 0.3); c.quadraticCurveTo(cx, cy + r * 0.2, cx + r * 0.26, cy + r * 0.3); c.stroke();
    }
    // gafas
    if (a.gafas) {
      c.strokeStyle = '#1c1c22'; c.lineWidth = r * 0.05;
      c.fillStyle = a.gafas === 3 ? 'rgba(20,20,28,.88)' : 'rgba(255,255,255,.16)';
      for (var s of [-1, 1]) {
        const x = cx + s * sep; c.beginPath();
        if (a.gafas === 1) c.arc(x, ojoY, r * 0.24, 0, 7);
        else c.rect(x - r * 0.26, ojoY - r * 0.18, r * 0.52, r * 0.36);
        c.fill(); c.stroke();
      }
      c.beginPath(); c.moveTo(cx - sep + r * 0.25, ojoY); c.lineTo(cx + sep - r * 0.25, ojoY); c.stroke();
    }
  }

  // Retrato 2D (editor del móvil y tarjetas de la pantalla).
  function dibujarPersonaje(cv, a, camiseta) {
    const c = cv.getContext('2d'), w = cv.width, h = cv.height;
    c.clearRect(0, 0, w, h);
    const cx = w / 2, R = w * 0.3, cy = h * 0.43;
    const pelo = OPC.peloColor[a.peloColor], piel = OPC.piel[a.piel];
    c.fillStyle = pelo;
    if (a.pelo === 3) { c.beginPath(); c.ellipse(cx, cy + R * 0.12, R * 1.16, R * 1.12, 0, 0, 7); c.fill(); }
    if (a.pelo === 4) { c.beginPath(); c.moveTo(cx - R * 1.14, cy); c.lineTo(cx - R * 1.2, cy + R * 1.55); c.lineTo(cx + R * 1.2, cy + R * 1.55); c.lineTo(cx + R * 1.14, cy); c.arc(cx, cy, R * 1.14, 0, Math.PI, true); c.fill(); }
    if (a.pelo === 5) { c.beginPath(); c.ellipse(cx + R * 1.0, cy - R * 0.45, R * 0.36, R * 0.62, 0.5, 0, 7); c.fill(); }
    if (a.pelo === 7) { for (let i = 0; i < 11; i++) { const g = Math.PI * (0.92 + i * 0.116); c.beginPath(); c.arc(cx + Math.cos(g) * R * 1.02, cy + Math.sin(g) * R * 1.02, R * 0.36, 0, 7); c.fill(); } }
    if (a.pelo === 8) { for (var s of [-1, 1]) { c.beginPath(); c.arc(cx + s * R * 0.78, cy - R * 0.92, R * 0.34, 0, 7); c.fill(); } }
    if (a.pelo === 6) { c.beginPath(); for (let i = 0; i < 5; i++) { const x = cx + (i - 2) * R * 0.2; c.moveTo(x - R * 0.14, cy - R * 0.9); c.lineTo(x, cy - R * (1.5 - Math.abs(i - 2) * 0.1)); c.lineTo(x + R * 0.14, cy - R * 0.9); } c.fill(); }
    // cuerpo
    c.fillStyle = camiseta || OPC.color[a.color];
    c.beginPath(); c.moveTo(cx - R * 0.95, h); c.quadraticCurveTo(cx - R * 0.95, cy + R * 1.05, cx, cy + R * 1.0);
    c.quadraticCurveTo(cx + R * 0.95, cy + R * 1.05, cx + R * 0.95, h); c.fill();
    // cabeza
    c.fillStyle = piel; c.beginPath(); c.arc(cx, cy, R, 0, 7); c.fill();
    for (var s of [-1, 1]) { c.beginPath(); c.arc(cx + s * R * 0.98, cy + R * 0.05, R * 0.15, 0, 7); c.fill(); }
    dibujarCara(c, a, cx, cy + R * 0.1, R * 0.92);
    // pelo por delante
    if (a.pelo && a.pelo !== 6) {
      const linea = { 1: -0.5, 2: -0.2, 3: -0.42, 4: -0.42, 5: -0.5, 7: -0.5, 8: -0.5 }[a.pelo];
      c.save(); c.beginPath(); c.arc(cx, cy, R * 1.06, 0, 7); c.clip();
      c.fillStyle = pelo; c.beginPath(); c.moveTo(cx - R * 1.2, cy - R * 1.3); c.lineTo(cx + R * 1.2, cy - R * 1.3);
      c.lineTo(cx + R * 1.2, cy + R * (linea + 0.25));
      if (a.pelo === 2) c.lineTo(cx - R * 1.2, cy + R * linea);
      else c.quadraticCurveTo(cx, cy + R * (linea - 0.3), cx - R * 1.2, cy + R * (linea + 0.25));
      c.fill(); c.restore();
    }
  }

  // ---------- Conexión ----------
  // Mensajes por WebSocket a través de un repetidor MQTT público: funciona también en navegadores de tele,
  // que no admiten conexión directa entre dispositivos. ?local=1 usa BroadcastChannel (pruebas).
  var Q = new URLSearchParams(location.search);
  var LOCAL = Q.get('local') === '1';
  var REPETIDORES = Q.get('mq') ? [Q.get('mq')] : ['wss://broker.emqx.io:8084/mqtt', 'wss://broker.hivemq.com:8884/mqtt', 'wss://mqtt.eclipseprojects.io:443/mqtt', 'wss://test.mosquitto.org:8081/mqtt'];
  var PREF = 'tenis4/';
  function paho() { var P = W.Paho; return P ? (P.Client ? P : P.MQTT) : null; }
  function azarId() { return Math.random().toString(36).slice(2, 10); }
  function publicar(P, cli, tema, obj) {
    try { var m = new P.Message(JSON.stringify(obj)); m.destinationName = tema; m.qos = 0; cli.send(m); } catch (e) { }
  }

  function alojar(codigo, alConectar, alEstado) {
    var cs = {};
    if (LOCAL) {
      var bc = new BroadcastChannel('tenis4-' + codigo);
      bc.onmessage = function (e) {
        var m = e.data; if (m.to !== 'tv') return;
        var k = cs[m.from];
        if (!k) { k = cs[m.from] = { send: function (d) { bc.postMessage({ to: m.from, d: d }); }, onmsg: null, onclose: null }; alConectar(k); }
        if (m.d && m.d.t === '_bye') { delete cs[m.from]; k.onclose && k.onclose(); return; }
        if (m.d && m.d.t === '_ping') return;
        k.onmsg && k.onmsg(m.d);
      };
      setTimeout(function () { alEstado('ok'); }, 0);
      return;
    }
    var P = paho(); if (!P) { alEstado('sin', 'no se cargó la librería de conexión'); return; }
    var temaTv = PREF + codigo + '/tv', abiertos = 0, mal = {}, info = REPETIDORES.map(function () { return '…'; });
    function detalle() { return REPETIDORES.map(function (u, i) { return u.split('/')[2] + ' ' + info[i]; }).join(' | '); }
    REPETIDORES.forEach(function (uri, bi) {
      function conectar() {
        var cli;
        try { cli = new P.Client(uri, 'tv' + azarId()); } catch (e) { fallo({ errorMessage: String(e && e.message || e) }); return; }
        cli.onMessageArrived = function (msg) {
          var m; try { m = JSON.parse(msg.payloadString); } catch (e) { return; }
          if (!m || !m.from || !m.d) return;
          var k = cs[m.from];
          if (!k || k.bi !== bi) {
            k = cs[m.from] = { bi: bi, visto: 0, onmsg: null, onclose: null, send: function (d) { publicar(P, cli, PREF + codigo + '/m/' + m.from, d); } };
            alConectar(k);
          }
          k.visto = Date.now();
          if (m.d.t === '_bye') { delete cs[m.from]; k.onclose && k.onclose(); return; }
          if (m.d.t === '_ping') { k.send({ t: '_pong' }); return; }
          k.onmsg && k.onmsg(m.d);
        };
        cli.onConnectionLost = function (r) { info[bi] = 'cortado ' + (r && r.errorCode || ''); alEstado(abiertos ? 'ok' : 'sin', detalle()); setTimeout(conectar, 2000); };
        cli.connect({ timeout: 8, keepAliveInterval: 20, cleanSession: true,
          onSuccess: function () { try { cli.subscribe(temaTv); } catch (e) { } abiertos++; info[bi] = 'ok'; alEstado('ok', detalle()); },
          onFailure: fallo });
      }
      function fallo(e) { mal[bi] = 1; info[bi] = 'error ' + (e && (e.errorCode || '')) + ' ' + String(e && e.errorMessage || '').slice(0, 60);
        alEstado(abiertos ? 'ok' : (Object.keys(mal).length >= REPETIDORES.length ? 'sin' : 'espera'), detalle()); setTimeout(conectar, 6000); }
      conectar();
    });
    setInterval(function () {   // un mando que lleva 10 s callado se da por desconectado
      var ahora = Date.now();
      Object.keys(cs).forEach(function (id) { var k = cs[id]; if (ahora - k.visto > 10000) { delete cs[id]; k.onclose && k.onclose(); } });
    }, 2500);
  }

  function unirse(codigo, h) {  // h: {abierto, mensaje, cerrado}
    var yo = 'm' + azarId();
    if (LOCAL) {
      var bc = new BroadcastChannel('tenis4-' + codigo);
      bc.onmessage = function (e) { if (e.data.to === yo) h.mensaje(e.data.d); };
      addEventListener('pagehide', function () { bc.postMessage({ to: 'tv', from: yo, d: { t: '_bye' } }); });
      setTimeout(h.abierto, 0);
      return { send: function (d) { bc.postMessage({ to: 'tv', from: yo, d: d }); } };
    }
    var api = { send: function () { } };
    var P = paho(), temaTv = PREF + codigo + '/tv', bi = 0, cli = null, unido = false, ultimo = 0, serie = 0, espera = 0;
    function conectar() {
      clearTimeout(espera);
      if (!P) { h.cerrado('sin'); return; }
      var miSerie = ++serie, c;
      try { c = new P.Client(REPETIDORES[bi % REPETIDORES.length], yo + 'c' + miSerie); } catch (e) { otro(); return; }
      cli = c;
      c.onMessageArrived = function (msg) {
        if (miSerie !== serie) return;
        var d; try { d = JSON.parse(msg.payloadString); } catch (e) { return; }
        ultimo = Date.now(); if (d && d.t !== '_pong') h.mensaje(d);
      };
      c.onConnectionLost = function () { if (miSerie === serie) otro(); };
      var adios = new P.Message(JSON.stringify({ from: yo, d: { t: '_bye' } })); adios.destinationName = temaTv;
      c.connect({ timeout: 6, keepAliveInterval: 15, cleanSession: true, willMessage: adios,
        onSuccess: function () {
          if (miSerie !== serie) return;
          try { c.subscribe(PREF + codigo + '/m/' + yo); } catch (e) { }
          api.send = function (d) { publicar(P, c, temaTv, { from: yo, d: d }); };
          unido = true; ultimo = Date.now(); h.abierto();
        },
        onFailure: function () { if (miSerie === serie) otro(); } });
    }
    function otro() {     // prueba con el siguiente repetidor
      var era = cli; cli = null; unido = false; api.send = function () { };
      try { era && era.disconnect(); } catch (e) { }
      bi++; h.cerrado('caido'); clearTimeout(espera); espera = setTimeout(conectar, 900);
    }
    setInterval(function () {
      if (!unido) return;
      if (Date.now() - ultimo > 7000) { serie++; otro(); return; }   // la tele no contesta por aquí
      api.send({ t: '_ping' });
    }, 2500);
    document.addEventListener('visibilitychange', function () { if (!document.hidden && !unido) conectar(); });
    conectar();
    return api;
  }

  W.Tenis = { OPC, CAMPOS, personajeAzar, sanear, dibujarCara, dibujarPersonaje, alojar, unirse, LOCAL, Q };
})(window);
