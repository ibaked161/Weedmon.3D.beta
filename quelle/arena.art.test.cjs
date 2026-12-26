'use strict';
const assert=require('node:assert/strict'),{createCanvas,loadImage}=require('@napi-rs/canvas');
const {rivals}=require('../adventure');
(async()=>{
 const g=createCanvas(240,240).getContext('2d');
 for(const [sheet,rows] of [['leaders',1],['rivals0',6],['rivals1',6],['rivals2',7]]){
  const img=await loadImage(__dirname+'/../'+sheet+'.webp');
  assert.equal(img.width,8*240);assert.equal(img.height,rows*240);
  for(let row=0;row<rows;row++){
   if(sheet!=='leaders')assert.equal(Object.values(rivals).filter(r=>'rivals'+r[1]===sheet&&r[2]===row).length,1);
   for(let col=0;col<8;col++){
    g.clearRect(0,0,240,240);g.drawImage(img,-col*240,-row*240);
    const data=g.getImageData(0,0,240,240).data;
    let pixels=0;
    for(let i=3;i<data.length;i+=4)if(data[i]>4){
     const x=(i>>2)%240,y=Math.floor(i/960);
     assert(x>2&&x<237&&y>2&&y<237,sheet+' '+row+' '+col);
     pixels++;
    }
    assert(pixels>2000);
   }
  }
 }
 console.log('All 152 opponent poses and 8 leader portraits are visible and framed');
})().catch(err=>{console.error(err);process.exitCode=1});
