// Stages, light moods and scenery tables. Colours are hex strings.
export const SEG=200, ROAD=900, MAX=14000, PLAYER_Z=1080, KMH=293;
const T=(o)=>o;
export const THEMES={
  azur:T({sky:['0a58c8','2c8cf0','a8dcff'],haze:'cfe6fb',snowA:'f4f9ff',snowB:'dfeafa',shade:'a9c0e6',roadA:'6c7284',roadB:'747a8c',tint:'ffffff',glow:0,snow:.35,clouds:1,sun:null}),
  ger:T({sky:['1088c0','58c8e8','e0fbff'],haze:'dcf5fa',snowA:'f2fdff',snowB:'d6f0f8',shade:'98c4dc',roadA:'66788a',roadB:'6e8092',tint:'f2fcff',glow:0,snow:.6,clouds:1,sun:null}),
  apus:T({sky:['3c1878','d8407c','ffb45c'],haze:'f4a48c',snowA:'ffdcd8',snowB:'f4bfcc',shade:'a878b8',roadA:'5c4a70',roadB:'665278',tint:'f4bcc4',glow:.75,snow:.3,clouds:.8,sun:{x:330,y:92,r:44,a:'fff08c',b:'ff4c84'}}),
  noapte:T({sky:['04061c','0e1a50','3c3c94'],haze:'2c3478',snowA:'8494d4',snowB:'7080c4',shade:'3c4890',roadA:'262a4c',roadB:'2c3056',tint:'6c78c0',glow:1,snow:.55,clouds:.25,stars:1,sun:{x:110,y:38,r:15,a:'fffbe0',b:'d8e0ff',moon:1}}),
  zori:T({sky:['4458b8','b48cd8','ffd8c8'],haze:'ecc8d8',snowA:'f8e8fa',snowB:'e6d2f0',shade:'a890d0',roadA:'645e84',roadB:'6c668c',tint:'ecd4f0',glow:.4,snow:.25,clouds:1,sun:{x:150,y:104,r:26,a:'fffce0',b:'ffb8a0'}}),
  viscol:T({sky:['7c8cac','a0b0cc','c8d4e4'],haze:'ccd8e8',snowA:'e6eef8',snowB:'d2deee',shade:'9cb0cc',roadA:'707a90',roadB:'788298',tint:'ccd8ec',glow:.55,snow:1.6,clouds:.3,sun:null}),
};
// screen-size multipliers: sprite pixels -> world metres. c = solid part of the sprite width.
export const SIZE={fir0:[2.3,.2],fir1:[2.5,.2],fir2:[2,.2],xmas:[3,.25],tree0:[2.4,.08],tree1:[2.4,.08],poplar:[2.8,.12],lamp:[1.9,.2],light:[1.8,.25],left:[1.7,.9],right:[1.7,.9],snowman:[1.5,.7],crowd0:[1.6,.95],crowd1:[1.6,.95],crowd2:[1.6,.95],hut0:[1.8,.9],hut1:[1.8,.9],hut2:[1.8,.9],stop:[1.7,.9],pile:[1.5,.0],bush:[1.5,.6],dog:[1,0],bloc0:[4.2,.98],bloc1:[4.2,.98],bloc2:[4.2,.98],house0:[2.7,.85],house1:[2.7,.85],house2:[2.7,.85],km1:[1.2,.8],km2:[1.2,.8],km3:[1.2,.8],start:[1.32,0],check:[1.32,0],finish:[1.32,0],
 palace:[5.2,.95],cathedral:[5,.9],trei:[4.2,.9],theatre:[4.2,.95],university:[4.6,.95],obelisk:[3.2,.8],golia:[4.6,.9],traian:[4.2,.95],gara:[4.4,.95],cetatuia:[4.4,.95],bojdeuca:[2.9,.9],stefan:[2.7,.8],cuza:[2.7,.8],tei:[3.2,.15],
 mall:[4.8,.95],podu:[4.4,.95],galata:[4.2,.92],botanica:[4.4,.95],breazu:[4,.9],ciric:[4.2,.95],plopi:[4.2,.9]};
export const sizeOf=n=>SIZE[n]||[1.7,.9]; // billboards share the default
export const LANDMARKS={palace:['PALATUL CULTURII','PALACE OF CULTURE, 1925'],stefan:['ȘTEFAN CEL MARE','THE PRINCE ON HORSEBACK, 1883'],cathedral:['CATEDRALA MITROPOLITANĂ','METROPOLITAN CATHEDRAL, 1887'],trei:['TREI IERARHI','THE CHURCH OF STONE LACE, 1639'],theatre:['TEATRUL NAȚIONAL','VASILE ALECSANDRI THEATRE, 1896'],university:['UNIVERSITATEA CUZA','ROMANIA\'S FIRST UNIVERSITY, 1860'],obelisk:['OBELISCUL LEILOR','OBELISK OF LIONS, 1834'],golia:['TURNUL GOLIA','GOLIA MONASTERY TOWER, 1600S'],traian:['HOTEL TRAIAN','GRAND HOTEL IN UNIRII SQUARE, 1882'],gara:['GARA MARE','IAȘI RAILWAY STATION, 1870'],cetatuia:['MĂNĂSTIREA CETĂȚUIA','HILLTOP MONASTERY, 1672'],bojdeuca:['BOJDEUCA LUI CREANGĂ','THE STORYTELLER\'S COTTAGE'],cuza:['STATUIA LUI CUZA','UNIRII SQUARE, 1912'],tei:['TEIUL LUI EMINESCU','THE POET\'S LINDEN TREE'],mall:['MALL MOLDOVA','PĂCURARI, OPENED 2025'],podu:['PODU ROȘ','THE RED-RAILED BRIDGE ON THE BAHLUI'],galata:['MĂNĂSTIREA GALATA','HILLTOP MONASTERY, 1580S'],botanica:['GRĂDINA BOTANICĂ','THE GLASSHOUSES ABOVE COPOU'],breazu:['PĂDUREA BREAZU','THE FOREST NORTH OF TOWN'],ciric:['LACUL CIRIC','FROZEN SOLID, MOSTLY'],plopi:['PLOPII FĂRĂ SOȚ','EMINESCU\'S POPLARS, BUCIUM']};
const city=['lamp'],xm=['hut0','hut1','hut2'];
// n name, bg landmark on the horizon, sky skyline strip, th theme, len segments, k curves, h hills, lm roadside landmarks [name, side, position 0-1]
export const STAGES=[
 [{n:'PIAȚA PALATULUI',bg:'palace',sky:'city',th:'azur',len:2500,k:2.6,h:18,lm:[['stefan',1,.05],['theatre',-1,.36],['trei',1,.66]],near:['tree0','tree1','fir2','lamp'],far:['house0','house2','hut0'],ice:0,cars:9}],
 [{n:'BD. ȘTEFAN CEL MARE',bg:'cathedral',sky:'city',th:'ger',len:2700,k:3.1,h:14,lm:[['cathedral',1,.07],['trei',-1,.40],['theatre',1,.74]],near:['tree1','lamp','lamp','fir2'],far:['house0','bloc2','hut2','house2'],ice:1,cars:11},
  {n:'PODU ROȘ',bg:'podu',sky:'blocks',th:'apus',len:2700,k:3.3,h:26,lm:[['podu',1,.07],['podu',1,.62]],near:['poplar','lamp','stop','light'],far:['bloc0','bloc1','bloc2'],ice:1,cars:13,river:-1}],
 [{n:'PIAȚA UNIRII',bg:'traian',sky:'city',th:'noapte',len:2800,k:3.4,h:16,lm:[['traian',1,.07],['cuza',-1,.36],['traian',-1,.72]],near:['xmas','lamp','lamp','snowman'],far:['hut0','bloc2','hut1','house0','hut2'],ice:2,cars:13},
  {n:'TÂRGU CUCULUI',bg:'golia',sky:'city',th:'zori',len:2800,k:3.7,h:30,lm:[['golia',1,.07],['golia',-1,.62]],near:['tree0','lamp','fir0'],far:['house1','bloc1','house2'],ice:1,cars:14},
  {n:'NICOLINA',bg:'galata',sky:'blocks',th:'viscol',len:2800,k:3.4,h:30,lm:[['galata',-1,.07],['galata',-1,.62]],near:['poplar','stop','fir2','light'],far:['bloc0','bloc1','bloc0','bloc2'],ice:3,cars:14,river:1}],
 [{n:'COPOU',bg:'university',sky:'city',th:'zori',len:2900,k:3.7,h:44,lm:[['university',-1,.07],['obelisk',1,.38],['tei',-1,.70]],near:['tree0','tree1','fir0','lamp'],far:['house2','house0'],ice:1,cars:13},
  {n:'ȚICĂU',bg:'bojdeuca',sky:'city',th:'noapte',len:2900,k:4.2,h:50,lm:[['bojdeuca',1,.07],['bojdeuca',-1,.62]],near:['tree1','fir2','lamp','snowman'],far:['house0','house1','house2'],ice:2,cars:12},
  {n:'GARA MARE',bg:'gara',sky:'blocks',th:'ger',len:2900,k:3.8,h:22,lm:[['gara',-1,.07],['gara',1,.62]],near:['lamp','light','poplar','stop'],far:['bloc2','bloc0','house1'],ice:2,cars:16},
  {n:'CETĂȚUIA',bg:'cetatuia',sky:'woods',th:'apus',len:2900,k:4.3,h:62,lm:[['cetatuia',1,.07],['cetatuia',-1,.62]],near:['fir0','fir1','fir2','tree0'],far:['house2','fir1'],ice:1,cars:12}],
 [{n:'GRĂDINA BOTANICĂ',bg:'botanica',sky:'woods',th:'azur',len:3000,k:4.2,h:46,lm:[['botanica',-1,.07],['botanica',1,.62]],near:['fir0','tree1','tree0','bush'],far:['fir1','house2'],ice:2,cars:13,end:'YOU PARKED IN A FLOWER BED. NOBODY CAN TELL UNDER THE SNOW.'},
  {n:'PĂDUREA BREAZU',bg:'breazu',sky:'woods',th:'viscol',len:3000,k:4.6,h:60,lm:[['breazu',1,.07],['breazu',-1,.62]],near:['fir0','fir1','fir2','fir1'],far:['fir1','fir0'],ice:3,cars:11,end:'A BEAR ASKS FOR A LIFT. THE BAYON HAS ROOM IN THE BOOT.'},
  {n:'LACUL CIRIC',bg:'ciric',sky:'woods',th:'zori',len:3000,k:4.2,h:36,lm:[['ciric',1,.07],['ciric',1,.62]],near:['poplar','fir2','tree1','bush'],far:['house1','fir0'],ice:3,cars:13,river:-1,end:'THE LAKE IS FROZEN. ONE MORE DRIFT, FOR SCIENCE.'},
  {n:'MALL MOLDOVA',bg:'mall',sky:'blocks',th:'noapte',len:3000,k:4.4,h:34,lm:[['mall',1,.07],['mall',-1,.62]],near:['lamp','light','xmas','stop'],far:['bloc0','bloc1','bloc2'],ice:2,cars:17,end:'YOU FOUND A PARKING SPOT ON CHRISTMAS EVE. LEGENDARY.'},
  {n:'BUCIUM',bg:'plopi',sky:'woods',th:'apus',len:3000,k:4.8,h:74,lm:[['plopi',-1,.07],['plopi',1,.62]],near:['tree0','fir0','poplar'],far:['house0','house2','fir1'],ice:1,cars:12,end:'THE WINE HILLS! THE BAYON STAYS HERE TONIGHT. SO DO YOU.'}],
];
// one special ability per car: secs active, fill seconds to recharge
export const ABILITIES={
 turbo:{n:'TURBO SLEDGE',d:'FOUR SECONDS OF ROCKET BOOST',c:'#ff9030',secs:4,fill:20},
 quattro:{n:'QUATTRO',d:'MORE PULL, AND ICE OR DEEP SNOW WON\'T STOP YOU',c:'#40e0ff',secs:8,fill:22},
 vip:{n:'OFFICIAL CONVOY',d:'BLUE LIGHTS: TRAFFIC PULLS OVER',c:'#5090ff',secs:9,fill:22},
 drift:{n:'KING OF DRIFT',d:'DRIFTS CHARGE TWICE AS FAST, DOUBLE POINTS',c:'#ff50d0',secs:10,fill:20},
 tank:{n:'DIESEL TANK',d:'PLOUGH STRAIGHT THROUGH EVERYTHING',c:'#ffc030',secs:7,fill:24},
 mini:{n:'TOY CAR',d:'SHRINK AND SQUEEZE THROUGH ANY GAP',c:'#ffe860',secs:9,fill:20}};
export const BOARDS=['b_covrigi','b_ceai','b_fm','b_cat','b_iasi','b_drift','b_tei','b_copou'];
export const TRAFFIC={dacia_w:[.215,5600],dacia_b:[.215,6200],dacia_g:[.215,5200],dacia_o:[.215,6800],hatch:[.2,5000],truck:[.31,4600],tram:[.3,4200],bus:[.31,4800],sleigh:[.19,2400]};
export const SONGS=['TEI ÎN FLOARE','COPOU BREEZE','ULTIMUL TRAMVAI'];
