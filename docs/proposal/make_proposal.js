const fs=require('fs');
const {Document,Packer,Paragraph,TextRun,ImageRun,Table,TableRow,TableCell,WidthType,ShadingType,AlignmentType,LevelFormat,BorderStyle,HeadingLevel,PageBreak}=require('docx');
const F='Aptos';
const R=(t,o={})=>new TextRun({text:t,font:F,...o});
// parse **bold** segments
const runs=(s,o={})=>s.split(/(\*\*[^*]+\*\*)/).filter(x=>x).map(x=>x.startsWith('**')?R(x.slice(2,-2),{bold:true,...o}):R(x,o));
const P=(s,o={})=>new Paragraph({children:runs(s),spacing:{after:120,line:259},...o});
const H=(s)=>new Paragraph({heading:HeadingLevel.HEADING_1,children:[R(s,{font:'Aptos Display',size:32,color:'0F4761'})]});
const BL=(s)=>new Paragraph({numbering:{reference:'b',level:0},children:runs(s),spacing:{after:60,line:259}});
const CAP=(s)=>new Paragraph({children:[R(s,{italics:true,size:18,color:'0E2841'})],spacing:{after:160}});
const IMG=(f,w,h)=>new Paragraph({alignment:AlignmentType.CENTER,spacing:{before:40,after:20},children:[new ImageRun({type:'png',data:fs.readFileSync(f),transformation:{width:w,height:h}})]});
const W=9026, cols=[1900,4326,2800];
const bd={style:BorderStyle.SINGLE,size:4,color:'000000'}; const borders={top:bd,bottom:bd,left:bd,right:bd};
const cell=(t,w,head=false)=>new TableCell({width:{size:w,type:WidthType.DXA},borders,margins:{top:40,bottom:40,left:80,right:80},
  children:[new Paragraph({children:runs(t,head?{size:20,bold:true}:{size:20})})]});
const mk=(rows,cols)=>new Table({width:{size:W,type:WidthType.DXA},columnWidths:cols,rows:rows.map((r,i)=>new TableRow({children:r.map((t,j)=>cell(t,cols[j],i==0))}))});
const H2=(s)=>new Paragraph({heading:HeadingLevel.HEADING_2,children:[R(s,{font:'Aptos Display',size:26,color:'0F4761'})]});
const scopeTbl=mk([['','Our choice'],
 ['**Hardware**','Raspberry Pi 5 (8 GB) + Hailo-8L NPU, ~$130; all timing and energy measured on it'],
 ['**Tasks**','40 LIBERO robot tasks (4 suites), objects still or moving on a 10 cm/s belt'],
 ['**Setting**','Hardware-in-the-loop: the simulator streams camera frames to the Pi, the Pi returns actions'],
 ['**Compared with**','SmolVLA and TurboVLA run on the same Pi; π0.5 (3.6B) as teacher and GPU reference']],[1900,7126]);
const archTbl=mk([['Part','Design','Why'],
 ['**Encoder**','Small CNN (9.5M), copies a big CLIP model\'s features','CNNs run fast on the int8 NPU: 9.9 vs. 57.2 ms per frame'],
 ['**Keypoints**','32 (x, y) points per image, 2 cameras × 2 frames','Tiny input that keeps where objects are and how they move'],
 ['**Head**','4-block MLP (2.2M), flow matching in 4 steps','Fast on the CPU; plans 16 actions at once'],
 ['**Instruction**','CLIP text encoder → 1024-d vector; FiLM scales and shifts every head block','Computed once per task, free at run time']],[1700,3863,3463]);
const optTbl=mk([['Technique','What we do','Goal → measured'],
 ['**Distillation**','π0.5 corrects our small model on the states it visits (DAgger)','Keep a big model\'s skill → +10 to +21 points'],
 ['**NPU / CPU split**','Image encoder on the NPU, action head on the CPU','Vision under 20 ms → 15.7 ms'],
 ['**int8**','Encoder and head run in 8-bit numbers','No accuracy loss → same success'],
 ['**Smaller head**','Action head 4× smaller (8.7M → 2.2M)','One decision under 50 ms → 32 ms, −24% energy'],
 ['**Latency hiding**','Plan 16 actions, run 8 while planning the next','Never miss a 50 ms step → 0% missed'],
 ['**Robust training**','π0.5 corrects our model in turned-camera and moved-object scenes','Work when the scene changes → on the Pi: camera 30° 79 → 94%, object moved 8 cm 45 → 78%']],[2100,4126,2800]);
const tlTbl=mk([['When','Plan'],
 ['Week 1','Camera-robust training; run TurboVLA on the real board (CPU, and NPU + CPU like ours)'],
 ['Week 2','Final board package; latency, throughput, energy and 30-min stability report'],
 ['Demo','Live on the Pi: the same task at SmolVLA\'s, TurboVLA\'s and our speed, then each step of our system']],[1500,7526]);
const doc=new Document({
 styles:{default:{document:{run:{font:F,size:22}},title:{run:{font:'Aptos Display',size:56},paragraph:{spacing:{before:0,after:120},keepNext:true}},heading1:{run:{font:'Aptos Display',size:32,color:'0F4761'},paragraph:{spacing:{before:200,after:80},keepNext:true}},heading2:{run:{font:'Aptos Display',size:26,color:'0F4761'},paragraph:{spacing:{before:140,after:60},keepNext:true}}}},
 numbering:{config:[{reference:'b',levels:[{level:0,format:LevelFormat.BULLET,text:'•',alignment:AlignmentType.LEFT,style:{paragraph:{indent:{left:360,hanging:220}}}}]}]},
 sections:[{properties:{page:{size:{width:11906,height:16838},margin:{top:1440,bottom:1440,left:1440,right:1440}}},children:[
  new Paragraph({spacing:{before:3000},children:[]}),
  new Paragraph({heading:HeadingLevel.TITLE,children:[R('A Real-Time Robot Policy on a Raspberry Pi',{font:'Aptos Display',size:56})]}),
  P('A small, fast policy for a Raspberry Pi 5 + Hailo-8L NPU, compared with large robot models (VLAs)'),
  P('CSED490F Deep Learning Implementation — Final Project Proposal'),
  P('Team 6'),
  new Paragraph({children:[new PageBreak()]}),
  H('1. Target project'),
  P('**Problem: robot AI models (VLAs) are too slow on a Raspberry Pi, so they fail when the world moves.**',{spacing:{after:60}}),
  IMG('figA_why.png',600,143),
  CAP('Figure 1. Example: the bowl slides at 10 cm/s. TurboVLA thinks 1.2 s on the Pi and misses; on the real Pi it succeeds 53% vs. our 83%.'),
  P('**Goal:** an acceleration system that runs a complete robot policy on the Pi **within one 50 ms control step**, at high throughput, while keeping the skill of a large VLA. We design and train our own network.'),
  P('**Scope:** a Raspberry Pi 5 + Hailo-8L NPU (~$130) runs the whole policy on camera frames streamed from a simulator (hardware-in-the-loop). We test 40 LIBERO robot tasks with still and moving objects, against SmolVLA and TurboVLA on the same Pi.'),
  H('2. Detailed plan'),
  H2('2.1 Model architecture'),
  IMG('fig_model.png',600,201),
  CAP('Figure 2. Our model (~12M): vision on the NPU, a small head on the CPU; a CLIP text vector, computed once per task, steers the head (FiLM).'),
  P('**Designed for the board.** Each part of the model answers one limit of the Pi 5 + Hailo-8L:',{spacing:{after:40}}),
  IMG('fig_board_design.png',500,177),
  CAP('Figure 3. Board limits (grey) and the design choice each one led to (NPU blue, CPU green); grey notes show the alternative we measured.'),
  H2('2.2 Model optimization and implementation'),
  BL('**Lower latency.** We distill CLIP RN50x4 into the first three stages of CLIP RN50 plus a small head (9.5M; 57 → 10 ms per frame), compile it to int8 for the NPU, and shrink the CPU head 4× (47 → 32 ms per decision).'),
  BL('**Higher throughput.** The arm runs 8 planned actions (400 ms) while the next plan is computed (Fig. 4): it never waits, and the Pi is busy 8% of the time.'),
  BL('**Keep the skill.** π0.5 (GPU server, training only) corrects our model on the states it reaches, also with a turned camera or moved objects.'),
  BL('**Implementation.** Hailo int8 encoder on the NPU, NumPy head on the 4 ARM cores; a simulator streams camera frames to the Pi.'),
  IMG('fig_pipeline.png',520,100),
  CAP('Figure 4. One cycle on the Pi: NPU (15.7 ms) and CPU (16.6 ms) compute the next plan while the arm moves.'),
  H2('2.3 Results so far'),
  IMG('fig_results.png',480,204),
  CAP('Figure 5. (a) On the real Pi; baselines on its CPU. (b) One episode in simulation, each policy at its Pi delay.'),
  P('**Example.** In Fig. 5b ours lifts the can at 3.3 s; TurboVLA, seeing the scene once every 1.2 s, arrives after the can has slid 5 cm and misses it.'),
  H2('2.4 Plan: harder tasks and benchmarks'),
  P('Each step makes the test harder; π0.5 helps train our model for it; we re-check on the Pi.',{spacing:{after:60}}),
  BL('**One model for every change.** Train a single model that handles a turned camera, a moved object and a jumping object together.'),
  BL('**Published hard benchmarks.** LIBERO-PRO and LIBERO-Plus change positions, camera, lighting and wording; large models report there.'),
  BL('**Harder tasks.** Faster objects, several changes at once, reworded instructions, and long multi-step tasks with a turned camera.'),
  BL('**Demo.** The final model and TurboVLA on the Pi, on the same moving tasks: success, time per decision and energy.'),
 ]}]});
Packer.toBuffer(doc).then(b=>{fs.writeFileSync('Final_project_proposal_6.docx',b);console.log('ok')});
