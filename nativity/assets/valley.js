var world=document.getElementById('world'),SCENE=2400;
function q(n){return s.querySelector('[data-k='+n+']')}
q('v_shepB').setAttribute('visibility','hidden'); /* he has not arrived yet */

/* ---- walking between the two scenes ---- */
var WALK=4600,FAR='translate(-1531px,39px)';
function steps(e){k(e,'.footL',[[0,O,1],[.5,T(-18,-12),1],[1,O,1]],460,{iterations:10});
 k(e,'.footR',[[0,O,1],[.5,T(-18,-12),1],[1,O,1]],460,{iterations:10,delay:230});
 k(e,'.head',[[0,T(0,0,-7)],[.5,T(0,0,7)],[1,T(0,0,-7)]],920,{iterations:5});}
/* The camera and the walker are sampled together, so he stays in sight:
   he steps left, the view catches him up, and he strolls on to the fire. */
function ease(u){u=Math.max(0,Math.min(1,u));return u*u*(3-2*u)}
function camera(t){return SCENE*ease((t-.14)/.76)}
function onScreen(t){var p=[[0,190],[.16,90],[.4,330],[.66,900],[.82,1130],[1,975]];
 for(var i=1;i<p.length;i++)if(t<=p[i][0])return p[i-1][1]+(p[i][1]-p[i-1][1])*(t-p[i-1][0])/(p[i][0]-p[i-1][0]);return 975}
function walk(e,there){var a=e.querySelector(':scope > .a'),w=[],c=[],N=46;
 for(var i=0;i<=N;i++){var t=there?i/N:1-i/N,pan=camera(t),dx=(onScreen(t)-pan-190)/1.05,bob=i%2&&i<N?-18:0;
  w.push({transform:'translate('+dx+'px,'+(39*t+bob)+'px) rotate('+(i>0&&i<N?(i%2?-5:5):0)+'deg)'});c.push({transform:'translateX('+pan+'px)'})}
 world.animate(c,{duration:WALK});world.style.transform='translateX('+(there?SCENE:0)+'px)';
 a.animate(w,{duration:WALK});a.style.transform=there?FAR:'none';steps(e)}
function travel(there){if(travelling)return;travelling=true;
 var sh=q('shepherd'),b=q('v_shepB');fx.textContent='';
 if(!sh.mark){sh.mark=document.createComment('');sh.parentNode.insertBefore(sh.mark,sh)}
 world.insertBefore(sh,fx);sh.removeAttribute('visibility');b.setAttribute('visibility','hidden');
 walk(sh,there);
 setTimeout(function(){if(there){sh.setAttribute('visibility','hidden');b.removeAttribute('visibility')}else sh.mark.parentNode.insertBefore(sh,sh.mark);
  travelling=false},WALK)}
acts.shepherd=[WALK,function(){travel(true)}];
acts.sign=[WALK,function(){travel(false)}];

/* ---- the valley ---- */
function spot(e){var m=e.getAttribute('transform').match(/[-\d.]+/g);return[+m[0]-SCENE,+m[1]]}
/* stand a sitting shepherd up between offsets a and b */
function rise(e,dur,a,b){k(e,'.top',[[0,O],[a,O],[a+.08,T(0,-48)],[b,T(0,-48)],[b+.08,O],[1,O]],dur);
 k(e,'.stand',[[0,O,0],[a,O,0],[a+.04,O,1],[b+.04,O,1],[b+.08,O,0],[1,O,0]],dur);
 k(e,'.sit',[[0,O,1],[a,O,1],[a+.04,O,0],[b+.04,O,0],[b+.08,O,1],[1,O,1]],dur)}
/* yawns and has a big stretch */
acts.v_shepA=[2800,function(e){rise(e,2800,.1,.72);
 k(e,'.armL',[[0,O],[.18,O],[.35,T(0,0,155)],[.68,T(0,0,165)],[.85,O],[1,O]],2800);
 k(e,'.armR',[[0,O],[.18,O],[.35,T(0,0,-155)],[.68,T(0,0,-165)],[.85,O],[1,O]],2800);
 k(e,'.oh',[[0,T(0,0,0,0),0],[.25,T(0,0,0,.4),1],[.45,T(0,0,0,1.3),1],[.65,T(0,0,0,1.2),1],[.75,T(0,0,0,0),0],[1,T(0,0,0,0),0]],2800);
 k(e,'.eye',[[0,'scaleY(1)'],[.3,'scaleY(.1)'],[.7,'scaleY(.1)'],[.8,'scaleY(1)'],[1,'scaleY(1)']],2800)}];
/* his toast catches fire; he blows it out */
acts.v_shepB=[3000,function(e){var p=spot(e);
 k(e,'.toast',[[0,O,0],[.08,O,1],[.9,O,1],[1,O,0]],3000);
 k(e,'.armL',[[0,O],[.15,T(0,0,40)],[.5,T(0,0,40)],[.56,T(0,0,110)],[.62,T(0,0,75)],[.9,T(0,0,75)],[1,O]],3000);
 k(e,'.burn',[[0,T(0,0,0,0),0],[.28,T(0,0,0,0),1],[.42,T(0,0,0,1.6),1],[.55,T(0,0,0,1.4),1],[.6,T(0,0,0,1.7),1],[.8,T(0,0,0,0),0],[1,T(0,0,0,0),0]],3000);
 k(e,'.bread',[[0,'translate(0px,0px)'],[1,'translate(0px,0px)']],10);
 e.querySelector('.bread').animate([{fill:'#e8b76a'},{fill:'#e8b76a',offset:.35},{fill:'#2b1d14',offset:.6},{fill:'#2b1d14',offset:.95},{fill:'#e8b76a'}],{duration:3000});
 k(e,'.eye',[[0,'scale(1)'],[.34,'scale(1)'],[.42,'scale(1.9)'],[.6,'scale(1.9)'],[.66,'scale(1)'],[1,'scale(1)']],3000);
 k(e,'.oh',[[0,T(0,0,0,0),0],[.58,T(0,0,0,0),0],[.64,T(0,0,0,.8),1],[.78,T(0,0,0,.8),1],[.84,T(0,0,0,0),0],[1,T(0,0,0,0),0]],3000);
 for(var i=0;i<6;i++)fly(p[0]-150,p[1]-120,glyph('●','#cfd6ea',26),[[0,O,.8],[1,T(-40-i*8,-60+i*9,0,1.6),0]],600,1900+i*80)}];
/* plays his pipe and sways; you can see the notes */
acts.v_shepC=[3000,function(e){var p=spot(e);
 k(e,'.pipe',[[0,O,0],[.08,T(0,0,-95),1],[.92,T(0,0,-95),1],[1,O,0]],3000);
 k(e,'.armL',[[0,O],[.1,T(0,0,-135)],[.9,T(0,0,-135)],[1,O]],3000);
 k(e,':scope > .a',[[0,O],[.25,T(0,0,-9)],[.45,T(0,0,9)],[.65,T(0,0,-9)],[.85,T(0,0,9)],[1,O]],3000);
 k(e,'.eye',[[0,'scaleY(1)'],[.15,'scaleY(.15)'],[.85,'scaleY(.15)'],[1,'scaleY(1)']],3000);
 for(var i=0;i<9;i++)fly(p[0]+40,p[1]-190,glyph(i%2?'♪':'♫',['#fff6a8','#9fe0ff','#ff9fb2'][i%3],52),[[0,O,1],[1,T(80+i*9,-130-(i%3)*30,20),0]],1100,250+i*220)}];
acts.v_fire=[2400,function(e){var p=spot(e);
 k(e,'.blaze',[[0,O],[.2,T(0,0,0,1.8,2.3)],[.35,T(0,0,0,1.5,1.7)],[.55,T(0,0,0,1.9,2.6)],[1,O]],2400);
 for(var i=0;i<26;i++)fly(p[0]+(Math.random()-.5)*80,p[1]-90,glyph('●',i%2?'#ffb02e':'#fff2a0',16),[[0,O,1],[1,T((Math.random()-.5)*220,-170-Math.random()*230),0]],900,i*55)}];
function owlAct(dir){return[2600,function(e){
 k(e,'.owl',[[0,O,0],[.05,O,1],[.2,T(dir*55,-35,0,1.25),1],[.3,T(dir*48,-30,0,1.15),1],[.42,T(dir*48,-30,-35,1.15),1],[.56,T(dir*48,-30,35,1.15),1],[.7,T(dir*48,-30,0,1.15),1],[.85,T(dir*48,-30,0,1.15),1],[.97,O,1],[1,O,0]],2600);
 k(e,'.owl .eye',[[0,'scale(1)'],[.68,'scale(1)'],[.73,'scaleY(.1)'],[.78,'scale(1.4)'],[1,'scale(1)']],2600)}]}
acts.tree1=owlAct(1);acts.tree2=owlAct(-1);acts.tree3=owlAct(1);
/* six sheep, six tricks */
/* munches grass */
acts.v_sheep0=[2400,function(e){var p=spot(e);k(e,'.head',[[0,O],[.15,T(8,42,40)],[.3,T(8,34,30)],[.4,T(8,42,40)],[.5,T(8,34,30)],[.6,T(8,42,40)],[.75,T(0,-6,-8)],[1,O]],2400);
 burst(p[0]+70,p[1]-20,'ι',7,['#9fce5a','#c6e27a'],34,500)}];
/* shakes herself like a wet dog */
acts.v_sheep1=[2000,function(e){var p=spot(e),f=[[0,O]];for(var i=1;i<12;i++)f.push([i/13,T(0,0,i%2?-18:18,1.12,.95)]);f.push([1,O]);k(e,'.body',f,2000);
 k(e,'.ear',[[0,'rotate(0deg)'],[.5,'rotate(60deg)'],[1,'rotate(0deg)']],160,{iterations:11});burst(p[0],p[1]-60,'●',16,['#fff'],24,300)}];
/* falls fast asleep */
acts.v_sheep2=[3000,function(e){var p=spot(e);k(e,'.legs',[[0,'scaleY(1)'],[.15,'scaleY(.2)'],[.85,'scaleY(.2)'],[.92,'scaleY(1)'],[1,'scaleY(1)']],3000);
 k(e,'.body',[[0,O],[.15,T(0,26)],[.4,T(0,26,0,1.08)],[.55,T(0,26)],[.7,T(0,26,0,1.08)],[.85,T(0,26)],[.9,T(0,-45)],[1,O]],3000);
 k(e,'.eye',[[0,'scaleY(1)'],[.15,'scaleY(.1)'],[.85,'scaleY(.1)'],[.9,'scale(1.6)'],[1,'scale(1)']],3000);
 for(var i=0;i<3;i++)fly(p[0]-60,p[1]-90,glyph('Z','#fff',34+i*10),[[0,O,1],[1,T(-30-i*12,-90),0]],900,500+i*500)}];
/* bounces higher and higher */
acts.v_sheep3=[2400,function(e){k(e,':scope > .a',[[0,O],[.1,T(0,0,0,1.15,.8)],[.2,T(0,-50)],[.3,T(0,0,0,1.15,.8)],[.45,T(0,-110)],[.57,T(0,0,0,1.2,.75)],[.76,T(0,-230,360)],[.92,T(0,0,360,1.25,.7)],[1,T(0,0,360)]],2400);
 k(e,'.ear',[[0,'rotate(0deg)'],[.5,'rotate(-45deg)'],[1,'rotate(0deg)']],400,{iterations:6})}];
/* chases her own tail */
acts.v_sheep4=[2400,function(e){var f=[[0,O]];for(var i=1;i<=12;i++)f.push([i*.06,T(0,-(i%2)*14,0,i%2?-1:1,1)]);f.push([.8,T(0,0,-14)],[.9,T(0,0,14)],[1,O]);k(e,':scope > .a',f,2400,{easing:'linear'});
 k(e,'.head',[[0,O],[.75,O],[.82,T(0,8,30)],[.92,T(0,8,-25)],[1,O]],2400)}];
/* a huge sneeze sends her tumbling backwards */
acts.v_sheep5=[2400,function(e){var p=spot(e);k(e,'.head',[[0,O],[.25,T(-4,-10,-22)],[.4,T(-6,-16,-35)],[.46,T(8,20,35)],[.7,O],[1,O]],2400);
 k(e,':scope > .a',[[0,O],[.44,O],[.62,T(-110,-90,-200)],[.74,T(-140,0,-360)],[.82,T(-140,0,-360,1.1,.85)],[.91,T(-70,-30,-360)],[1,T(0,0,-360)]],2400);
 burst(p[0]-80,p[1]-60,'●',12,['#bfe8ff','#fff'],22,1050)}];

/* ---- the wolf creeps round the back, and is chased off ---- */
var HUNT=7200;
acts.wolf=[HUNT,function(e){
 var A=q('v_shepA'),prey=q('v_sheep0'),home=[1390,545];
 busy.v_shepA=busy.v_sheep0=Date.now()+HUNT;
 A.getAnimations({subtree:true}).concat(prey.getAnimations({subtree:true})).forEach(function(a){if(!(a instanceof CSSAnimation))a.cancel()});
 function at(x,y,dx,sc){return'translate('+(x-home[0])/.78+'px,'+(y-home[1])/.78+'px) scale('+(sc||1)+')'}
 var path=[[0,home[0],home[1]],[.06,1340,570],[.1,1340,570],[.18,1180,590],[.23,1180,590],[.31,960,605],[.36,960,605],[.44,720,625],[.49,720,625],[.58,395,672],[.66,375,678]];
 var f=path.map(function(p){return[p[0],at(p[1],p[2],0,p[0]?1.15:1)]});
 f.push([.69,at(400,588,0,1.15)],[.72,at(395,670,0,1.1)],[.8,at(820,600,0,1.05)],[.9,at(1210,555)],[1,at(home[0],home[1])]);
 k(e,':scope > .a',f,HUNT,{easing:'linear'});
 /* slinks low, then turns tail and runs */
 k(e,'.face',[[0,'scale(1,1)'],[.04,'scale(1,.8)'],[.68,'scale(1,.8)'],[.71,'scale(-1,1)'],[.93,'scale(-1,1)'],[.95,'scale(1,1)'],[1,'scale(1,1)']],HUNT);
 e.querySelectorAll('.leg').forEach(function(l,i){l.animate([{transform:'rotate(-25deg)'},{transform:'rotate(25deg)'}],{duration:200,iterations:HUNT/200-2,delay:(i%2)*200,direction:'alternate'})});
 k(e,'.wtail',[[0,'rotate(0deg)'],[.68,'rotate(10deg)'],[.72,'rotate(75deg)'],[.9,'rotate(75deg)'],[1,'rotate(0deg)']],HUNT);
 /* the sheep notices */
 k(prey,'.body',[[0,O],[.52,O],[.55,T(0,-22)],[.57,T(-4,0)],[.59,T(4,0)],[.61,T(-4,0)],[.63,T(4,0)],[.65,T(-4,0)],[.67,T(4,0)],[.69,O],[1,O]],HUNT);
 k(prey,'.eye',[[0,'scale(1)'],[.52,'scale(1)'],[.55,'scale(1.8)'],[.78,'scale(1.8)'],[.84,'scale(1)'],[1,'scale(1)']],HUNT);
 /* up gets the shepherd, waving a burning stick */
 rise(A,HUNT,.53,.85);
 k(A,'.brand',[[0,O,0],[.54,O,0],[.56,O,1],[.86,O,1],[.88,O,0],[1,O,0]],HUNT);
 k(A,'.armL',[[0,O],[.55,O],[.6,T(0,0,85)],[.65,T(0,0,20)],[.69,T(0,0,105)],[.73,T(0,0,30)],[.77,T(0,0,105)],[.81,T(0,0,30)],[.85,T(0,0,90)],[.9,O],[1,O]],HUNT);
 k(A,':scope > .a',[[0,O],[.6,O],[.65,T(-25,-30,-8)],[.69,O],[.74,T(-25,-30,-8)],[.79,O],[1,O]],HUNT);
 k(A,'.oh',[[0,T(0,0,0,0),0],[.57,T(0,0,0,0),0],[.6,T(),1],[.82,T(),1],[.85,T(0,0,0,0),0],[1,T(0,0,0,0),0]],HUNT);
 var up=spot(A);burst(up[0]-100,up[1]-170,'●',12,['#ffb02e','#fff2a0'],20,HUNT*.69);
 burst(-2030,575,'!',3,['#fff'],70,HUNT*.69)}];
