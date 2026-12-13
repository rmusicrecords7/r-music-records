/* Click-to-load Google Map: nothing is requested from Google until the visitor asks for the map. */
(()=>{
 document.querySelectorAll("[data-map-embed]").forEach(box=>{
  const btn=box.querySelector("[data-map-load]");
  if(!btn)return;
  btn.addEventListener("click",()=>{
   const f=document.createElement("iframe");
   f.src=box.dataset.mapEmbed;
   f.title=box.dataset.mapTitle||"Map";
   f.loading="lazy";
   f.referrerPolicy="no-referrer-when-downgrade";
   f.setAttribute("allowfullscreen","");
   box.innerHTML="";
   box.appendChild(f);
  },{once:true});
 });
})();
