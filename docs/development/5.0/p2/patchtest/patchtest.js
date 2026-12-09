/* Offline-Prüfwerkzeug; keine Plugin-Runtime. Keine Factory-Keyswitches. */
function validateConfig(c, switches) {
  if(c.schema!==1)throw Error('Unbekannte Profilversion');
  for (const [k, lo, hi] of [['channel',1,16],['music_base',0,120],['switch_velocity',1,127],['pulse_ms',1,500]])
    if (!Number.isInteger(c[k]) || c[k]<lo || c[k]>hi) throw Error(`${k}: ganze Zahl ${lo} bis ${hi} erforderlich`);
  if (!['pulse','held'].includes(c.mode)) throw Error('Modus pulse oder held erforderlich');
  if (!switches) return;
  if (![c.long_note,c.short_note].every(n=>Number.isInteger(n)&&n>=0&&n<=127)) throw Error('Beide tatsächlichen Keyswitch-Noten als MIDI 0–127 eintragen');
  if (c.long_note===c.short_note) throw Error('Zwei verschiedene Umschalttasten erforderlich');
  if ([0,2,4,7].some(i=>[c.long_note,c.short_note].includes(c.music_base+i))) throw Error('Keyswitch kollidiert mit Musikton; Testlage ändern');
  if (c.mapping_confirmed!==true) throw Error('Tatsächliche Patchzuordnung zuerst ausdrücklich bestätigen');
}
function resolveEvents(d,c,switches) {
  validateConfig(c,switches);
  const rows=[];
  const emit=(tick,phase,order,sub,kind,rest)=>rows.push({tick,phase,order,sub,kind,...rest});
  for (const a of d.actions) {
    if (a.kind==='marker') emit(a.tick,-20,a.order,0,'marker',{text:a.text});
    if (a.kind==='music') {
      const note=c.music_base+a.interval;
      emit(a.tick,10,a.order,1,'music_on',{note,velocity:a.velocity,intent:a.intent});
      emit(a.tick+a.duration,-10,a.order,0,'music_off',{note,velocity:0,intent:a.intent});
    }
  }
  const requests=switches?d.actions.filter(a=>a.kind==='switch').sort((a,b)=>a.tick-b.tick||a.order-b.order):[];
  requests.forEach((a,i)=>{
    const note=c[a.articulation+'_note'];
    emit(a.tick,10,a.order,1,'switch_on',{note,velocity:c.switch_velocity,intent:a.articulation});
    const duration=a.hold??(c.mode==='pulse'?Math.round(c.pulse_ms*d.bpm*d.ppq/60000):d.end_tick-a.tick);
    const end=Math.min(d.end_tick,a.tick+Math.max(1,duration)),next=requests[i+1];
    if (next&&end>=next.tick) emit(next.tick,10,next.order,0,'switch_off',{note,velocity:0,intent:a.articulation});
    else emit(end,0,a.order,0,'switch_off',{note,velocity:0,intent:a.articulation});
  });
  return rows.sort((a,b)=>a.tick-b.tick||a.phase-b.phase||a.order-b.order||a.sub-b.sub);
}
function buildMidi(d,c,switches=true) {
  const te=new TextEncoder(), out=[], track=[];
  const vlq=n=>{const a=[n&127];while(n>>=7)a.unshift((n&127)|128);return a;};
  const meta=(type,bytes)=>[255,type,...vlq(bytes.length),...bytes];
  track.push(0,...meta(3,te.encode('STROMSCORE P2 Horns Patchpruefung - keine Factory-Map')));
  const tempo=Math.round(60000000/d.bpm);
  track.push(0,...meta(0x51,[(tempo>>16)&255,(tempo>>8)&255,tempo&255]),0,...meta(0x58,[4,2,24,8]));
  let prev=0;
  for (const a of resolveEvents(d,c,switches)) {
    track.push(...vlq(a.tick-prev));prev=a.tick;
    if(a.kind==='marker')track.push(...meta(6,te.encode(a.text)));
    else track.push((a.kind.endsWith('_on')?0x90:0x80)+c.channel-1,a.note,a.velocity);
  }
  track.push(...vlq(d.end_tick-prev),255,47,0);
  out.push(...te.encode('MThd'),0,0,0,6,0,0,0,1,(d.ppq>>8)&255,d.ppq&255,...te.encode('MTrk'));
  const n=track.length;out.push((n>>>24)&255,(n>>>16)&255,(n>>>8)&255,n&255,...track);
  return Uint8Array.from(out);
}
function buildCsv(d,c,switches=true) {
  const quote=s=>'"'+String(s??'').replaceAll('"','""')+'"';
  const rows=[['tick','takt','viertel_im_takt','ereignis','midi_note','velocity','absicht']];
  for(const a of resolveEvents(d,c,switches))rows.push([a.tick,Math.floor(a.tick/3840)+1,1+(a.tick%3840)/960,a.kind,a.note??'',a.velocity??'',a.intent??a.text??'']);
  return rows.map(a=>a.map(quote).join(',')).join('\n')+'\n';
}
if(typeof module!=='undefined')module.exports={validateConfig,resolveEvents,buildMidi,buildCsv};
