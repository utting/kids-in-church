var s=document.getElementById('s'),fx=document.getElementById('fx'),NS='http://www.w3.org/2000/svg';
document.querySelectorAll('.eye').forEach(function(e){e.style.animationDelay=(-Math.random()*5)+'s'});
/* keyframes are [offset, transform, opacity?] */
function k(el,sel,frames,dur,opt){var list=el.querySelectorAll(sel);list.forEach(function(p){p.animate(frames.map(function(f){var o={offset:f[0],transform:f[1]};if(f.length>2)o.opacity=f[2];return o}),Object.assign({duration:dur,easing:'ease-in-out'},opt||{}))})}
function T(x,y,r,sx,sy){return'translate('+(x||0)+'px,'+(y||0)+'px) rotate('+(r||0)+'deg) scale('+(sx==null?1:sx)+','+(sy==null?(sx==null?1:sx):sy)+')'}
var O=T();
function mk(tag,at){var e=document.createElementNS(NS,tag);for(var n in at)e.setAttribute(n,at[n]);return e}
/* a particle that travels from (x,y) through offsets */
function fly(x,y,shape,frames,dur,delay){var g=mk('g',{transform:'translate('+x+','+y+')'}),i=mk('g',{opacity:0});i.appendChild(shape);g.appendChild(i);fx.appendChild(g);
 var a=i.animate(frames.map(function(f){return{offset:f[0],transform:f[1],opacity:f[2]}}),{duration:dur,delay:delay||0,easing:'ease-out'});a.onfinish=function(){g.remove()}}
function glyph(ch,col,size){var t=mk('text',{'font-size':size,fill:col,'text-anchor':'middle','font-family':'sans-serif','font-weight':'bold'});t.textContent=ch;return t}
function burst(x,y,ch,n,cols,size,delay){for(var i=0;i<n;i++){var a=i/n*6.283+Math.random(),r=80+Math.random()*110;
 fly(x,y,glyph(ch,cols[i%cols.length],size),[[0,T(0,0,0,.3),1],[1,T(Math.cos(a)*r,Math.sin(a)*r-40,0,1.2),0]],800+Math.random()*400,delay)}}
var acts={
 /* star loops the sky, dizzy */
 star:[2400,function(e){k(e,':scope > .a',[[0,O],[.15,T(0,0,0,1.4,.7)],[.35,T(-230,40,-360,1.1)],[.55,T(0,200,-720,1.1)],[.75,T(230,40,-1080,1.1)],[.88,T(0,0,-1440,1.3)],[.94,T(0,0,-1425,1)],[1,T(0,0,-1440)]],2400);
  for(var i=1;i<12;i++){var a=i/12*6.283;fly(800-230*Math.sin(a),212-100*Math.cos(a),glyph('★','#fff3a6',40),[[0,O,1],[1,T(0,30,90,.2),0]],600,300+i*130)}}],
 /* angel loop-the-loop, halo slips, catches it on her head */
 angel:[2600,function(e){k(e,':scope > .a',[[0,O],[.18,T(90,-70,90)],[.34,T(0,-130,180)],[.5,T(-90,-70,270)],[.66,T(0,0,360)],[1,T(0,0,360)]],2600);
  k(e,'.wing',[[0,'rotate(0deg)'],[.5,'rotate(-35deg)'],[1,'rotate(0deg)']],260,{iterations:10});
  k(e,'.ring',[[0,O],[.25,O],[.45,T(110,90,200)],[.65,T(130,190,400)],[.82,T(-20,-70,720)],[.9,T(0,20,720,1.3,.7)],[1,T(0,0,720)]],2600)}],
 /* moon yawns, pulls on a nightcap and snores */
 moon:[3000,function(e){k(e,'.yawn',[[0,T(0,0,0,.1),1],[.2,T(0,0,0,1,1.3),1],[.35,T(0,0,0,1,1.3),1],[.5,T(0,0,0,.3),1],[.65,T(0,0,0,.55),1],[.8,T(0,0,0,.3),1],[1,T(0,0,0,.1),0]],3000);
  k(e,'.cap',[[0,T(0,-160,-40),0],[.22,T(0,8,8),1],[.3,T(),1],[.85,T(0,0,6),1],[1,T(120,-90,90),0]],3000);
  k(e,'.eye',[[0,'scaleY(1)'],[.2,'scaleY(.1)'],[.88,'scaleY(.1)'],[1,'scaleY(1)']],3000);
  k(e,':scope > .a',[[0,O],[.25,T(0,0,-8,1.15)],[.5,T(0,20,18)],[.65,T(0,20,14,1.08)],[.8,T(0,20,18)],[1,O]],3000);
  for(var i=0;i<3;i++)fly(1365,100,glyph('Z','#fff',44+i*14),[[0,O,1],[1,T(-80-i*15,-70,-20),0]],900,900+i*450)}],
 /* donkey's ears become a helicopter */
 donkey:[2600,function(e){k(e,'.ear',[[0,'rotate(0deg)'],[.8,'rotate(2880deg)'],[1,'rotate(2880deg)']],2600);
  k(e,':scope > .a',[[0,O],[.18,T(0,0,0,1.08,.9)],[.45,T(-30,-190,-12)],[.65,T(30,-170,10)],[.82,T(0,0,0,1.2,.75)],[.9,T(0,-30)],[1,O]],2600);
  k(e,'.tail',[[0,'rotate(0deg)'],[.5,'rotate(80deg)'],[1,'rotate(0deg)']],300,{iterations:7});
  burst(505,690,'●',8,['#d9b07a','#c99a66'],36,2100)}],
 /* cow licks its own nose */
 cow:[2600,function(e){k(e,'.tongue',[[0,T(0,0,0,0),1],[.2,T(0,0,0,1.05),1],[.32,T(0,0,25,1.05),1],[.44,T(0,0,-20,1.05),1],[.56,T(0,0,25,1.05),1],[.68,T(0,0,0,1.05),1],[.82,T(0,0,0,0),1],[1,T(0,0,0,0),0]],2600);
  k(e,'.head',[[0,O],[.2,T(0,-8,-14)],[.45,T(0,-8,12)],[.65,T(0,-8,-14)],[.85,T(0,8,0,1.1,.9)],[1,O]],2600);
  k(e,'.tail',[[0,'rotate(0deg)'],[.5,'rotate(130deg)'],[1,'rotate(0deg)']],520,{iterations:5})}],
 /* camel puts on sunglasses and dances */
 camel:[3000,function(e){k(e,'.shades',[[0,T(0,-130,-60),0],[.15,T(0,6),1],[.2,T(),1],[.88,T(),1],[1,T(-90,-60,-90),0]],3000);
  k(e,':scope > .a',[[0,O],[.2,O],[.3,T(-35,-30,-10)],[.4,T(0,0,0,1.08,.9)],[.5,T(35,-30,10)],[.6,T(0,0,0,1.08,.9)],[.7,T(-35,-30,-10)],[.8,T(0,0,0,1.08,.9)],[.9,T(20,-20,8)],[1,O]],3000);
  k(e,'.head',[[0,'rotate(0deg)'],[.5,'rotate(-22deg)'],[1,'rotate(12deg)']],300,{iterations:8,delay:500,direction:'alternate'});
  burst(1440,500,'♪',6,['#fff6a8','#9fe0ff'],60,800)}],
 /* Mary plays peekaboo */
 mary:[2800,function(e){var up=function(side){var on=T(0,0,-side*171),off=T(0,0,-side*105);var a=e.querySelectorAll('.arm')[side<0?0:1];
   a.animate([[0,O],[.14,on],[.36,on],[.45,off],[.55,off],[.64,on],[.74,on],[.82,off],[.93,off],[1,O]].map(function(f){return{offset:f[0],transform:f[1]}}),{duration:2800,easing:'ease-in-out'})};up(-1);up(1);
  k(e,'.mitt',[[0,'scale(1)'],[.14,'scale(2)'],[.74,'scale(2)'],[1,'scale(1)']],2800);
  k(e,'.oh',[[0,'scale(0)',0],[.4,'scale(0)',0],[.46,'scale(1.2)',1],[.56,'scale(1)',1],[.6,'scale(0)',0],[.8,'scale(0)',0],[.85,'scale(1.3)',1],[.95,'scale(1)',1],[1,'scale(0)',0]],2800);
  k(e,':scope > .a',[[0,O],[.36,T(0,8,0,1.04,.95)],[.45,T(0,-35)],[.55,O],[.74,T(0,8,0,1.04,.95)],[.83,T(0,-45)],[.93,O],[1,O]],2800);
  burst(682,560,'♥',8,['#ff6b8b','#ff9fb2'],48,2250)}],
 /* Joseph's beard grows to the ground, then springs back */
 joseph:[2700,function(e){k(e,'.beard',[[0,'scale(1,1)'],[.3,'scale(1.3,4.1)'],[.42,'scale(1.2,3.6)'],[.5,'scale(1.3,4.1)'],[.7,'scale(1.3,4.1)'],[.8,'scale(1.1,.4)'],[.88,'scale(1,1.5)'],[.94,'scale(1,.85)'],[1,'scale(1,1)']],2700);
  k(e,'.head',[[0,O],[.35,O],[.45,T(0,0,14)],[.55,T(0,0,-14)],[.65,T(0,0,10)],[.75,O],[.82,T(0,-22)],[1,O]],2700);
  k(e,'.eye',[[0,'scale(1)'],[.3,'scale(1.9)'],[.75,'scale(1.9)'],[1,'scale(1)']],2700)}],
 /* baby giggles, kicks and blows bubbles */
 baby:[2800,function(e){k(e,'.foot',[[0,O],[.5,T(10,-36,-50,1.3)],[1,O]],360,{iterations:7});
  k(e,'.foot2',[[0,O],[.5,T(10,-32,-40,1.3)],[1,O]],360,{iterations:7,delay:180});
  k(e,'.hand',[[0,O],[.5,T(10,-26)],[1,O]],300,{iterations:9});
  k(e,'.baby',[[0,O],[.25,T(0,-9,-5)],[.5,O],[.75,T(0,-9,5)],[1,O]],500,{iterations:5});
  k(e,'.eye',[[0,'scaleY(1)'],[.1,'scaleY(.2)'],[.9,'scaleY(.2)'],[1,'scaleY(1)']],2600);
  for(var i=0;i<10;i++){var x=(Math.random()-.5)*260,b=mk('circle',{r:14+Math.random()*20,fill:'rgba(190,230,255,.3)',stroke:'#e8f8ff','stroke-width':4});
   fly(757,734,b,[[0,T(0,0,0,.2),1],[.85,T(x,-200-Math.random()*130),1],[1,T(x,-220-Math.random()*130,0,1.7),0]],1300,i*150)}}],
 /* shepherd's headcloth flies off: bald! */
 shepherd:[2600,function(e){k(e,'.hat',[[0,O],[.12,T(0,6,0,1,.85)],[.35,T(20,-190,360)],[.6,T(-25,-170,620)],[.82,T(0,8,720,1.1,.85)],[1,T(0,0,720)]],2600);
  k(e,':scope > .a',[[0,O],[.12,T(0,0,0,1.08,.9)],[.3,T(0,-60)],[.42,O],[.55,T(0,-45)],[.68,O],[1,O]],2600);
  k(e,'.eye',[[0,'scale(1)'],[.2,'scale(1.8)'],[.75,'scale(1.8)'],[1,'scale(1)']],2600);
  var a=e.querySelectorAll('.arm')[0];a.animate([{transform:O},{transform:T(0,0,130)},{transform:T(0,0,90)},{transform:T(0,0,130)},{transform:O}],{duration:2200})}],
 /* big sheep puffs up like a balloon, then zooms about deflating */
 sheep1:[2700,function(e){k(e,'.wool',[[0,O],[.12,T(0,0,0,1.3)],[.18,T(0,0,0,1.2)],[.3,T(0,0,0,1.65)],[.36,T(0,0,0,1.5)],[.5,T(0,0,0,2.1)],[.82,T(0,0,0,.8)],[.92,T(0,0,0,1.1)],[1,O]],2700);
  k(e,':scope > .a',[[0,O],[.45,T(0,-20)],[.55,T(100,-260,140)],[.64,T(-90,-300,-100)],[.73,T(120,-170,220)],[.82,T(-40,-90,330)],[.92,T(0,0,360,1.15,.8)],[1,T(0,0,360)]],2700);
  burst(330,780,'●',9,['#fff'],30,2350)}],
 /* little lamb's wool pops off: spotty underpants */
 sheep2:[2600,function(e){k(e,'.wool',[[0,O],[.08,T(0,0,0,1.1,.85)],[.22,T(0,-170,180)],[.7,T(0,-150,340)],[.86,T(0,6,360,1.15,.85)],[1,T(0,0,360)]],2600);
  k(e,'.head',[[0,O],[.28,O],[.38,T(0,0,35)],[.5,T(0,0,-25)],[.62,T(0,0,30)],[.75,O],[1,O]],2600);
  k(e,':scope > .a',[[0,O],[.25,O],[.35,T(-12,0,-6)],[.45,T(12,0,6)],[.55,T(-12,0,-6)],[.65,T(12,0,6)],[.75,O],[1,O]],2600)}],
 /* gold: coins fountain, crown drops over his eyes */
 king1:[2500,function(e){k(e,'.lid',[[0,O],[.12,T(0,-38,-25)],[.6,T(0,-38,-25)],[.72,O],[1,O]],2500);
  for(var i=0;i<16;i++){var c=mk('circle',{r:13,fill:'#ffd23c',stroke:'#a8780c','stroke-width':4}),x=(Math.random()-.5)*190;
   fly(1175,690,c,[[0,O,1],[.45,T(x/2,-150-Math.random()*90),1],[1,T(x,70),1]],900,200+i*60)}
  k(e,'.crown',[[0,O],[.3,O],[.4,T(0,40,8)],[.75,T(0,40,8)],[.85,T(0,-45,-10)],[.94,T(0,4)],[1,O]],2500);
  k(e,'.head',[[0,O],[.45,T(0,0,-16)],[.55,T(0,0,16)],[.65,T(0,0,-16)],[.75,T(0,0,12)],[1,O]],2500)}],
 /* frankincense: sniff, sniff... ACHOO! */
 king2:[2500,function(e){k(e,'.lid',[[0,O],[.1,T(0,-30)],[.55,T(0,-30)],[.65,T(0,-90,200)],[.85,O],[1,O]],2500);
  for(var i=0;i<7;i++){var c=mk('circle',{r:18,fill:'#d9c6f2'});fly(1305,720,c,[[0,T(0,0,0,.3),.9],[1,T(30+(Math.random()-.5)*70,-130,0,1.7),0]],800,100+i*110)}
  k(e,':scope > .a',[[0,O],[.3,T(0,-4,6)],[.45,T(0,-10,12,.97,1.06)],[.52,T(0,0,-26,1.1,.88)],[.62,T(0,-25,-10)],[.75,O],[1,O]],2500);
  k(e,'.eye',[[0,'scaleY(1)'],[.3,'scaleY(.15)'],[.65,'scaleY(.15)'],[.75,'scaleY(1)'],[1,'scaleY(1)']],2500);
  k(e,'.crown',[[0,O],[.5,O],[.66,T(-90,-120,-300)],[.82,T(20,-60,-700)],[.92,T(0,6,-720)],[1,T(0,0,-720)]],2500);
  burst(1305,640,'●',12,['#bfe8ff','#fff'],26,1250)}],
 /* myrrh: a frog jumps out and sits on his head */
 king3:[3000,function(e){k(e,'.lid',[[0,O],[.1,T(0,-34,-30)],[.85,T(0,-34,-30)],[.95,O],[1,O]],3000);
  k(e,'.frog',[[0,T(0,0,0,.2),0],[.08,T(0,-20,0,.7),1],[.18,T(0,-40),1],[.3,T(70,-240),1],[.4,T(30,-196,0,1.25,.7),1],[.48,T(30,-200),1],[.56,T(30,-235),1],[.64,T(30,-196,0,1.25,.7),1],[.72,T(30,-200),1],[.82,T(-35,-150,-30),1],[.92,T(0,-20,0,.6),1],[1,T(0,0,0,.2),0]],3000);
  k(e,'.eye',[[0,'scale(1)'],[.3,'scale(1)'],[.42,'scale(1.9)'],[.72,'scale(1.9)'],[.85,'scale(1)'],[1,'scale(1)']],3000);
  k(e,'.head',[[0,O],[.38,O],[.43,T(0,10)],[.5,T(0,0,-8)],[.62,T(0,0,8)],[.67,T(0,10)],[.75,O],[1,O]],3000)}]
};
var busy={};
function touch(n,el){var now=Date.now();if(busy[n]>now)return;busy[n]=now+acts[n][0];/* big movers come to the front, then go back to their own place */
 if(/^(star|angel|donkey|sheep1)$/.test(n)){var mark=document.createComment('');s.insertBefore(mark,el);s.insertBefore(el,fx);setTimeout(function(){s.insertBefore(el,mark);mark.remove()},acts[n][0])}
 acts[n][1](el)}
s.addEventListener('pointerdown',function(ev){ev.preventDefault();var el=ev.target.closest('.t');
 if(el){touch(el.getAttribute('data-k'),el);return}
 var p=new DOMPoint(ev.clientX,ev.clientY).matrixTransform(s.getScreenCTM().inverse());burst(p.x,p.y,'★',7,['#fff6a8','#fff','#ffd23c','#9fe0ff'],40)});
