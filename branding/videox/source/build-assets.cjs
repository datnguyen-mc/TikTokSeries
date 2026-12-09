/* VideoX — Cut / Create identity. Regenerate from this vector source. */
const fs = require('fs');
const path = require('path');
const sharp = require('sharp');
const opentype = require('opentype.js');
const root = path.resolve(__dirname, '..');
const bold = opentype.loadSync(path.join(__dirname, 'fonts/Montserrat-Bold.ttf'));
const regular = opentype.loadSync(path.join(__dirname, 'fonts/Montserrat-Regular.ttf'));
const C = {ink:'#11151B', lime:'#C9FF5C', chalk:'#F4F5EF', gray:'#A3AAA2'};
const shapes = [
  'M0 0H34L58 32 40 50Z',
  'M82 0H124L103 26 50 46Z',
  'M16 68L96 39 126 82H89L68 57 45 88H0Z'
];
const smallShapes = [
  'M0 0H34L56 30 38 47Z',
  'M82 0H124L103 24 52 43Z',
  'M16 69L96 40 126 82H89L68 60 46 88H0Z'
];
const n = v => Math.round(v * 1000) / 1000;
function textOutline(text, size, font=bold, tracking=0) {
  let x = 0, d = '', prev;
  for (const glyph of font.stringToGlyphs(text)) {
    if (prev) x += font.getKerningValue(prev, glyph) * size / font.unitsPerEm;
    d += glyph.getPath(x, 0, size).toPathData(3);
    x += glyph.advanceWidth * size / font.unitsPerEm + tracking;
    prev = glyph;
  }
  return { d, w: x - tracking };
}
function label(text, x, y, size, fill=C.chalk, font=bold, tracking=0) {
  const t = textOutline(text, size, font, tracking);
  return `<path d="${t.d}" transform="translate(${x} ${y})" fill="${fill}"/>`;
}
function mark(x,y,w,fill=C.lime,{optical=false,h=w*88/128}={}) {
  const data = optical ? smallShapes : shapes;
  return `<g transform="translate(${n(x)} ${n(y)}) scale(${n(w/128)} ${n(h/88)})" fill="${fill}">${data.map(d=>`<path d="${d}"/>`).join('')}</g>`;
}
const capAt100 = -bold.getPath('H',0,0,100).getBoundingBox().y1;
function wordmarkData(fill=C.chalk) {
  const h=78, fontSize=100*h/capAt100;
  const word=textOutline('Video',fontSize,bold,-2.0);
  const xW=75, gap=2;
  // Letter X keeps typographic proportions; a short splice echoes the monogram.
  const letterX='<path d="M0 0H22L33 17 22 33Z"/><path d="M52 0H74L48 39 75 78H53L37 54 21 78H0L26 39 24 36 35 21Z"/>';
  const content=`<g fill="${fill}"><path d="${word.d}" transform="translate(0 ${h})"/><g transform="translate(${n(word.w+gap)} 0)">${letterX}</g></g>`;
  return {w:word.w+gap+xW,h,content};
}
const wordDimensions=wordmarkData();
const LW=14+145+30+wordDimensions.w+14, LH=128;
function logoParts(mode='dark') {
  const fg = mode==='white' ? '#FFFFFF' : mode==='black' ? '#000000' : mode==='dark' ? C.chalk : C.ink;
  const markFill = mode==='dark' ? C.lime : fg;
  const word=wordmarkData(fg);
  return `${mark(14,14,145,markFill,{h:100})}<g transform="translate(189 25)">${word.content}</g>`;
}
function logoAt(x,y,width,mode='dark') {
  return `<g transform="translate(${x} ${y}) scale(${n(width/LW)})">${logoParts(mode)}</g>`;
}
function svg(w,h,body,title='VideoX') {
  return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${n(w)} ${n(h)}" role="img" aria-label="${title}"><title>${title}</title>${body}</svg>`;
}
function iconParts({square=false,optical=false,maskable=false}={}) {
  const w=maskable?64:78, h=w*88/128;
  return `<rect width="100" height="100" rx="${square?0:22}" fill="${C.ink}"/>${mark((100-w)/2,(100-h)/2,w,C.lime,{optical,h})}`;
}
const iconSVG = options => svg(100,100,iconParts(options),'VideoX app icon');
function write(rel,content) {
  const p=path.join(root,rel); fs.mkdirSync(path.dirname(p),{recursive:true}); fs.writeFileSync(p,content); return p;
}
async function png(rel,source,width,height,{opaque=false}={}) {
  const p=path.join(root,rel); fs.mkdirSync(path.dirname(p),{recursive:true});
  let s=sharp(Buffer.from(source)).resize({width,height,fit:'contain'});
  if(opaque) s=s.removeAlpha();
  await s.png().toFile(p);
}
function patternSVG() {
  let parts=`<rect width="960" height="560" fill="${C.ink}"/>`;
  for(let row=0;row<4;row++) for(let col=-1;col<6;col++) {
    parts+=mark(col*230+(row%2)*115,row*155-60,168,C.lime);
  }
  return svg(960,560,parts,'VideoX diagonal motion pattern');
}
function socialPost() {
  let s=`<rect width="1080" height="1080" fill="${C.chalk}"/>`;
  s+=logoAt(62,64,440,'light');
  s+=`<path d="M850 0H1080V1080H780L540 750Z" fill="${C.lime}"/>`;
  s+=label('MAKE',76,352,112,C.ink);
  s+=label('EVERY',76,472,112,C.ink);
  s+=label('FRAME',76,592,112,C.ink);
  s+=label('COUNT.',76,712,112,C.ink);
  s+=mark(730,815,260,C.ink);
  s+=label('AI VIDEO CREATION',80,970,20,C.ink,bold,2);
  s+=label('IDEAS INTO MOTION.',80,1008,18,C.ink,regular,1);
  return svg(1080,1080,s,'VideoX social post template');
}
function socialStory() {
  let s=`<rect width="1080" height="1920" fill="${C.ink}"/>`;
  s+=logoAt(70,165,480,'dark');
  s+=mark(140,470,800,C.lime);
  s+=label('YOUR IDEAS.',80,1270,91,C.chalk);
  s+=label('IN MOTION.',80,1378,91,C.chalk);
  s+=`<path d="M760 1470L1000 1383V1395L760 1482Z" fill="${C.lime}"/>`;
  s+=label('AI VIDEO CREATION',80,1620,24,C.lime,bold,2);
  s+=label('VIDEOX',80,1698,24,C.chalk,regular,6);
  return svg(1080,1920,s,'VideoX story template');
}
function coverSVG() {
  let s=`<rect width="1640" height="624" fill="${C.ink}"/>`;
  s+=`<path d="M1160 0H1640V624H965L1300 155Z" fill="${C.lime}"/>`;
  s+=logoAt(86,68,490,'dark');
  s+=label('MAKE EVERY',94,346,86,C.chalk);
  s+=label('FRAME COUNT.',94,444,86,C.chalk);
  s+=label('AI VIDEO CREATION',98,539,20,C.lime,bold,2);
  s+=mark(1220,320,330,C.ink);
  return svg(1640,624,s,'VideoX social cover');
}
function previewSVG() {
  let s=`<rect width="1800" height="1580" fill="${C.ink}"/>`;
  s+=label('VIDEOX / NEW IDENTITY',70,65,20,C.chalk,bold,4);
  s+=label('CUT / CREATE',1410,65,16,C.gray,regular,2);
  s+=logoAt(60,162,1000,'dark');
  s+=mark(1300,160,390,C.lime);
  s+=label('Make every frame count.',80,460,38,C.chalk);
  s+=label('A new visual identity for AI video creation.',82,504,20,C.gray,regular);
  // Consistent logo, monochrome and app samples.
  s+=`<rect x="60" y="580" width="800" height="260" fill="${C.chalk}"/>`;
  s+=label('01 / PRIMARY ON LIGHT',90,620,14,C.ink,bold,2);
  s+=logoAt(90,661,710,'light');
  s+=`<rect x="880" y="580" width="470" height="260" fill="${C.lime}"/>`;
  s+=label('02 / MONOGRAM',910,620,14,C.ink,bold,2);
  s+=mark(1010,660,210,C.ink);
  s+=`<rect x="1370" y="580" width="370" height="260" fill="#242B32"/>`;
  s+=label('03 / APP ICON',1400,620,14,C.chalk,bold,2);
  s+=`<g transform="translate(1480 656) scale(1.42)">${iconParts()}</g>`;
  // Brand palette and typography.
  const cols=[['INK',C.ink,C.chalk],['LIME',C.lime,C.ink],['CHALK',C.chalk,C.ink]];
  cols.forEach((a,i)=>{
    const x=60+i*270;
    s+=`<rect x="${x}" y="865" width="250" height="184" fill="${a[1]}" stroke="#353C40"/>`;
    s+=label(a[0],x+22,912,17,a[2],bold,2);
    s+=label(a[1],x+22,1018,18,a[2],regular,1);
  });
  s+=label('MONTSERRAT / CUSTOM CUT-X',906,908,17,C.lime,bold,1);
  s+=label('Ideas into motion.',904,969,46,C.chalk);
  s+=label('Bold headlines. Clear, readable body copy.',906,1017,19,C.gray,regular);
  // Applications.
  const post=socialPost().replace(/^.*?<title>.*?<\/title>/,'').replace(/<\/svg>$/,'');
  const story=socialStory().replace(/^.*?<title>.*?<\/title>/,'').replace(/<\/svg>$/,'');
  const cover=coverSVG().replace(/^.*?<title>.*?<\/title>/,'').replace(/<\/svg>$/,'');
  s+=`<g transform="translate(60 1094) scale(.37)">${post}</g>`;
  s+=`<g transform="translate(480 1094) scale(.208125)">${story}</g>`;
  s+=`<g transform="translate(740 1094) scale(.60975)">${cover}</g>`;
  s+=label('SOCIAL POST',62,1534,13,C.gray,bold,2);
  s+=label('STORY',482,1534,13,C.gray,bold,2);
  s+=label('COVER / CAMPAIGN LANGUAGE',742,1534,13,C.gray,bold,2);
  return svg(1800,1580,s,'VideoX new identity — production assets');
}
async function main() {
  const assetMap={};
  for(const [suffix,mode] of [['dark','dark'],['light','light'],['mono-white','white'],['mono-black','black']]) {
    const logo=svg(LW,LH,logoParts(mode),`VideoX ${suffix} logo`);
    assetMap[`svg/videox-logo-${suffix}.svg`]=logo;
    for(const scale of [1,2]) await png(`png/logo/videox-logo-${suffix}@${scale}x.png`,logo,Math.ceil(LW)*scale,LH*scale);
  }
  for(const [suffix,color] of [['dark',C.chalk],['light',C.ink]]) {
    const word=wordmarkData(color);
    assetMap[`svg/videox-wordmark-${suffix}.svg`]=svg(word.w+24,102,`<g transform="translate(12 12)">${word.content}</g>`,`VideoX ${suffix} wordmark`);
  }
  assetMap['svg/videox-mark.svg']=svg(128,88,mark(0,0,128), 'VideoX cut-X monogram');
  assetMap['svg/videox-mark-ink.svg']=svg(128,88,mark(0,0,128,C.ink),'VideoX ink monogram');
  assetMap['svg/videox-icon.svg']=iconSVG();
  assetMap['svg/videox-icon-mono-white.svg']=svg(128,88,mark(0,0,128,'#FFFFFF'),'VideoX white monogram');
  assetMap['svg/videox-icon-mono-black.svg']=svg(128,88,mark(0,0,128,'#000000'),'VideoX black monogram');
  assetMap['svg/videox-pattern.svg']=patternSVG();
  assetMap['favicons/favicon.svg']=iconSVG({optical:true});
  assetMap['source/master.svg']=svg(LW,LH,logoParts('dark'),'VideoX master outlined logo');
  assetMap['source/monogram-master.svg']=svg(128,88,mark(0,0,128),'VideoX monogram construction master');
  assetMap['social/post-1080.svg']=socialPost();
  assetMap['social/story-1080x1920.svg']=socialStory();
  assetMap['social/cover-1640x624.svg']=coverSVG();
  assetMap['preview/videox-brand-board.svg']=previewSVG();
  for(const [rel,source] of Object.entries(assetMap)) write(rel,source);
  for(const size of [16,24,32,48,64,128,256,512,1024]) {
    await png(`png/icon/videox-icon-${size}.png`,iconSVG({optical:size<=32}),size,size);
  }
  for(const size of [16,32,48]) await png(`favicons/favicon-${size}.png`,iconSVG({optical:true}),size,size);
  await png('favicons/apple-touch-icon.png',iconSVG({square:true}),180,180,{opaque:true});
  for(const size of [192,512]) await png(`favicons/android-chrome-${size}.png`,iconSVG(),size,size);
  await png('favicons/maskable-512.png',iconSVG({square:true,maskable:true}),512,512,{opaque:true});
  await png('png/app-store-1024.png',iconSVG({square:true}),1024,1024,{opaque:true});
  await png('social/avatar-1080.png',iconSVG({square:true,maskable:true}),1080,1080,{opaque:true});
  await png('social/post-1080.png',socialPost(),1080,1080,{opaque:true});
  await png('social/story-1080x1920.png',socialStory(),1080,1920,{opaque:true});
  await png('social/cover-1640x624.png',coverSVG(),1640,624,{opaque:true});
  await png('preview/videox-brand-board.png',previewSVG(),1800,1580,{opaque:true});
  // Browser-compatible ICO container holding independently rendered PNG images.
  const sizes=[16,32,48,64];
  const buffers=await Promise.all(sizes.map(z=>sharp(Buffer.from(iconSVG({optical:true}))).resize(z,z).png().toBuffer()));
  const head=Buffer.alloc(6+sizes.length*16); head.writeUInt16LE(1,2); head.writeUInt16LE(sizes.length,4);
  let offset=head.length;
  sizes.forEach((z,i)=>{let p=6+i*16;head[p]=z;head[p+1]=z;head.writeUInt16LE(1,p+4);head.writeUInt16LE(32,p+6);head.writeUInt32LE(buffers[i].length,p+8);head.writeUInt32LE(offset,p+12);offset+=buffers[i].length;});
  write('favicons/favicon.ico',Buffer.concat([head,...buffers]));
  write('favicons/site.webmanifest',JSON.stringify({name:'VideoX',short_name:'VideoX',start_url:'/',display:'standalone',background_color:C.ink,theme_color:C.ink,icons:[{src:'android-chrome-192.png',sizes:'192x192',type:'image/png',purpose:'any'},{src:'android-chrome-512.png',sizes:'512x512',type:'image/png',purpose:'any'},{src:'maskable-512.png',sizes:'512x512',type:'image/png',purpose:'maskable'}]},null,2));
  write('source/brand-tokens.css',`:root {\n  --videox-ink: ${C.ink};\n  --videox-lime: ${C.lime};\n  --videox-chalk: ${C.chalk};\n  --videox-muted: ${C.gray};\n  --videox-font: 'Montserrat', sans-serif;\n}\n`);
  console.log(JSON.stringify({root,logoViewBox:[n(LW),LH],svgCount:Object.keys(assetMap).length,colors:C},null,2));
}
main().catch(e=>{console.error(e);process.exitCode=1;});
