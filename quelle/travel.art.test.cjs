'use strict';
const assert=require('node:assert/strict'),{createCanvas,loadImage}=require('@napi-rs/canvas');
(async()=>{
 for(const page of ['young',...Array.from({length:7},(_,i)=>'mount'+i)]){
  const n=page==='young'?240:180,rows=n===240?2:12;
  const g=createCanvas(n,n).getContext('2d'),img=await loadImage(__dirname+'/../'+page+'.webp');
  assert.equal(img.width,n*8);assert.equal(img.height,n*rows);
  let min=n;
  for(let row=0;row<rows;row++){
   const frames=new Set();
   for(let j=0;j<8;j++){
    g.clearRect(0,0,n,n);g.drawImage(img,-n*j,-n*row);
    let count=0;
    const rgba=g.getImageData(0,0,n,n).data;
    for(let k=3;k<rgba.length;k+=4)if(rgba[k]>8){
     const x=(k>>2)%n,y=Math.floor(k/(n*4));
     min=Math.min(min,x,y,n-1-x,n-1-y);count++;
    }
    assert(count>1800);frames.add(count);
   }
   assert(frames.size>1);
  }
  console.log(page,'margin',min);assert(min>=3);
 }
})().catch(err=>{console.error(err);process.exitCode=1});
