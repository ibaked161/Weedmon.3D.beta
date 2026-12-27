'use strict';
const assert=require('node:assert/strict');
const {createCanvas,loadImage}=require('@napi-rs/canvas');
(async()=>{
 const g=createCanvas(240,240).getContext('2d');
 for(const [name,rows] of [['actors',7],['wardrobe',10]]){
  const sheet=await loadImage(__dirname+'/../'+name+'.webp');
  assert.equal(sheet.width,1920);assert.equal(sheet.height,240*rows);
  for(let row=0;row<rows;row++){
   const npc=row===rows-1;
   if(name==='actors'&&row>=3&&!npc)continue;
   const silhouettes=new Set();
   for(let j=0;j<(npc?6:8);j++){
    g.clearRect(0,0,240,240);g.drawImage(sheet,-240*j,-240*row);
    const rgba=g.getImageData(0,0,240,240).data;
    let pixels=0,top=240,bottom=0;
    for(let i=3;i<rgba.length;i+=4)if(rgba[i]>8){
     const x=(i>>2)%240,y=Math.floor(i/960);
     assert(x>=3&&x<237&&y>=3&&y<237,name+' row '+row+' frame '+j+' clipped');
     pixels++;top=Math.min(top,y);bottom=Math.max(bottom,y);
    }
    assert(pixels>5500&&top<55&&bottom>=174,name+' row '+row+' frame '+j);
    silhouettes.add(pixels);
   }
   if(!npc)assert(silhouettes.size>3,'missing walk phases');
  }
 }
 console.log('Four trainer walks in three directions and twelve townspeople fit their frames');
})().catch(err=>{console.error(err);process.exitCode=1});
