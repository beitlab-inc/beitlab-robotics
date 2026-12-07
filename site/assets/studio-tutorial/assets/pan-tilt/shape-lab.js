// Educational geometry only. No Studio auth, model request, payment or device API.
const $=id=>document.getElementById(id), tau=2*Math.PI, deg=180/Math.PI;
const canvas=$('paper'),ctx=canvas.getContext('2d');
let points=[],loaded=[],tick=0,animation=0,loadedName='';
const finite=Number.isFinite;
function settings(){return{shape:$('lab-shape').value,D:Number($('lab-distance').value),size:Number($('lab-size').value),speed:Number($('lab-speed').value)/deg,interval:Number($('lab-interval').value)}}
function inverse(u,v,D){return[Math.atan2(u,D),Math.atan2(v,Math.hypot(D,u))]}
function forward(p,t,D){return[D*Math.tan(p),D*Math.tan(t)/Math.cos(p)]}
function targets(s){
 let xy=[];
 if(s.shape==='circle')xy=Array.from({length:25},(_,i)=>[s.size*Math.cos(i*tau/24),s.size*Math.sin(i*tau/24)]);
 else{const c=[[s.size,-s.size],[s.size,s.size],[-s.size,s.size],[-s.size,-s.size],[s.size,-s.size]];for(let e=0;e<4;e++)for(let j=0;j<6;j++)xy.push(c[e].map((a,k)=>a+(c[e+1][k]-a)*j/6));xy.push(c[4])}
 return xy.map(([u,v],i)=>({u,v,q:inverse(u,v,s.D),reach:Math.hypot(s.D,u,v)-s.D,t:i===0?0:2+i*s.interval}));
}
function stop(){cancelAnimationFrame(animation);animation=0;$('lab-play').textContent='Play ideal path'}
function change(){
 stop();tick=0;$('lab-error').textContent='';const s=settings();
 if(!finite(s.D)||s.D<60||s.D>200||!finite(s.size)||s.size<2||s.size>20||!finite(s.speed)||s.speed<2/deg||s.speed>20/deg||!finite(s.interval)||s.interval<.2||s.interval>.8){$('lab-error').textContent='Use the shown finite input ranges.';return}
 points=targets(s);const travel=Math.max(...points.map(p=>p.reach));
 const valid=points.every(p=>Math.abs(p.q[0])<=30/deg&&Math.abs(p.q[1])<=20/deg);
 $('lab-range').textContent=`${valid?'Targets inside the course joint ranges.':'A target is outside the course ranges.'} Maximum extra reach: ${travel.toFixed(3)} mm. ${travel>=2?'At this reach, the example 2 mm preload is exhausted. Measure the travel and preload required for this setup.':'Extra reach stays within the example 2 mm centre preload.'} This excludes alignment and spring/friction errors.`;
 $('lab-points').replaceChildren(...points.map((p,i)=>{const tr=document.createElement('tr');for(const value of[i,p.t.toFixed(1),`${p.u.toFixed(3)} / ${p.v.toFixed(3)}`,p.q.map(q=>(q*deg).toFixed(4)).join(' / '),p.reach.toFixed(3)]){const td=document.createElement('td');td.textContent=value;tr.append(td)}return tr}));draw();
}
function draw(){
 const s=settings(),scale=260/Math.max(15,s.size*1.35,...loaded.map(p=>Math.max(Math.abs(p[0]),Math.abs(p[1])))), origin=[400,320];
 ctx.clearRect(0,0,800,640);ctx.font='17px sans-serif';ctx.textAlign='center';ctx.strokeStyle='#dce3ed';ctx.lineWidth=1;
 for(let n=-30;n<=30;n+=5){ctx.beginPath();ctx.moveTo(origin[0]+n*scale,30);ctx.lineTo(origin[0]+n*scale,600);ctx.stroke();ctx.beginPath();ctx.moveTo(50,origin[1]-n*scale);ctx.lineTo(750,origin[1]-n*scale);ctx.stroke()}
 ctx.fillStyle='#263c55';ctx.fillText('U = +Y (mm)',685,620);ctx.fillText('V = +Z',85,25);ctx.fillText('Upright paper, X = '+s.D+' mm from O',400,25);
 function line(xy,color,width){ctx.strokeStyle=color;ctx.lineWidth=width;ctx.beginPath();xy.forEach(([x,y],i)=>(i?ctx.lineTo:ctx.moveTo).call(ctx,origin[0]+x*scale,origin[1]-y*scale));ctx.stroke()}
 line(points.map(p=>[p.u,p.v]),'#2466b5',3);if(loaded.length)line(loaded,'#cc6127',3);
 const i=Math.min(points.length-1,Math.floor(tick)),p=points[i];if(!p)return;const next=points[Math.min(i+1,points.length-1)],f=tick-i,xy=[p.u+(next.u-p.u)*f,p.v+(next.v-p.v)*f],q=inverse(...xy,s.D);
 ctx.fillStyle='#18724b';ctx.beginPath();ctx.arc(origin[0]+xy[0]*scale,origin[1]-xy[1]*scale,7,0,tau);ctx.fill();
 $('lab-readout').textContent=`U ${xy[0].toFixed(3)} mm · V ${xy[1].toFixed(3)} mm\nPan ${(q[0]*deg).toFixed(4)}° · Tilt ${(q[1]*deg).toFixed(4)}°\n[${q.map(v=>v.toFixed(6)).join(', ')}] rad\nExtra reach ${(Math.hypot(s.D,...xy)-s.D).toFixed(3)} mm`;
}
function play(){if($('lab-error').textContent)return;if(animation){stop();return}if(tick>=24)tick=0;let last=performance.now();$('lab-play').textContent='Pause ideal path';function frame(now){const dt=Math.min(.1,(now-last)/1000);last=now;tick=Math.min(24,tick+dt/settings().interval);draw();if(tick<24)animation=requestAnimationFrame(frame);else{animation=0;$('lab-play').textContent='Play ideal path'}}animation=requestAnimationFrame(frame);$('lab-message').textContent='Ideal Cartesian target playback only; this does not execute Studio control or simulate pen contact.'}
function download(text,name,type){const url=URL.createObjectURL(new Blob([text],{type})),a=document.createElement('a');a.href=url;a.download=name;a.click();setTimeout(()=>URL.revokeObjectURL(url),1000)}
function yaml(value,level=0){const pad=' '.repeat(level);if(Array.isArray(value))return value.map(v=>typeof v==='object'&&v!==null?pad+'-\n'+yaml(v,level+2):pad+'- '+JSON.stringify(v)+'\n').join('');return Object.entries(value).map(([k,v])=>typeof v==='object'&&v!==null&&Object.keys(v).length?pad+k+':\n'+yaml(v,level+2):pad+k+': '+JSON.stringify(v)+'\n').join('')}
async function referenceArchitecture() {
  const embedded = document.getElementById('offline-architecture');
  if (embedded) return JSON.parse(embedded.textContent);
  const response = await fetch(new URL('../../downloads/architecture.json', import.meta.url));
  if (!response.ok) throw Error('Reference source unavailable.');
  return response.json();
}
$('lab-export').addEventListener('click',async()=>{try{const doc=await referenceArchitecture(),s=settings();if($('lab-error').textContent)throw Error('Fix the invalid settings first.');for(const c of doc.components)if(c.id==='path')c.params.velocity_limits=[s.speed,s.speed];const experiment=doc.experiments.find(e=>e.id===s.shape+'_trace');experiment.stimuli=points.map(p=>({component:'target',at_s:p.t,value:p.q}));experiment.duration_s=Math.min(30,2+24*s.interval+2);download(`# Pan-tilt pen model bench; no PWM/hardware binding.\n# shape=${s.shape}; paper_distance_mm=${s.D}; radius_or_half_size_mm=${s.size}; sample_interval_s=${s.interval}\n`+yaml(doc),'architecture.yaml','application/yaml');$('lab-message').textContent='Downloaded complete control YAML. Review/save in Studio, then explicitly run the named test.'}catch(e){$('lab-error').textContent=e.message}});
$('lab-csv').addEventListener('click',()=>download('point,time_s,u_mm,v_mm,pan_rad,tilt_rad,extra_reach_mm\n'+points.map((p,i)=>[i,p.t,p.u,p.v,...p.q,p.reach].join(',')).join('\n')+'\n','shape-targets.csv','text/csv'));
$('lab-file').addEventListener('change',async()=>{try{const file=$('lab-file').files[0];if(!file)return;if(file.size>8*1024*1024)throw Error('Use an experiment JSON smaller than 8 MiB.');const doc=JSON.parse(await file.text()),result=doc.document?.result||doc.result||doc;if(!Array.isArray(result.traces))throw Error('No recorded traces found. Download the experiment record, not only its summary.');if(result.qualification!=='control_model_only'||result.hardware_verified!==false)throw Error('Use a labelled control-model result from this course; this viewer does not infer physical measurement provenance.');const samples=result.traces.filter(row=>finite(row.t_s)&&row.t_s>=2).map(row=>[row.signals?.['pan_drive.position']?.[0],row.signals?.['tilt_drive.position']?.[0]]).filter(q=>q.every(finite));if(samples.length<2)throw Error('The file has no valid pan_drive.position and tilt_drive.position model samples.');if(samples.some(q=>Math.abs(q[0])>Math.PI/3||Math.abs(q[1])>Math.PI/3))throw Error('Samples exceed this lab’s supported projection range.');loaded=samples.map(q=>forward(...q,settings().D));loadedName=file.name;$('lab-loaded').textContent=`Loaded ${samples.length} recorded MODEL samples from ${loadedName}, t ≥ 2 s (approach omitted). Projected with displayed D=${settings().D} mm; no measured ink or hardware feedback.`;$('lab-error').textContent='';draw()}catch(e){$('lab-error').textContent=e.message}});
$('lab-clear').addEventListener('click',()=>{loaded=[];loadedName='';$('lab-file').value='';$('lab-loaded').textContent='No Studio record loaded. Only the planned path is displayed.';draw()});
for(const id of['lab-shape','lab-distance','lab-size','lab-speed','lab-interval'])$(id).addEventListener('change',()=>{if(loaded.length&&id==='lab-distance'){loaded=[];loadedName='';$('lab-file').value='';$('lab-loaded').textContent='Model data cleared because the projection distance changed. Reload the matching record.'}change()});
$('lab-play').addEventListener('click',play);$('lab-reset').addEventListener('click',()=>{stop();tick=0;draw()});change();
