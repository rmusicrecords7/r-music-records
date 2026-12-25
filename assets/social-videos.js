/* Official social profile embeds for R Music Records.
   Text follows the page language (<html lang>). No empty placeholders are shown:
   each card has a short description and a button to the profile; Instagram and TikTok
   add their official embeds below when the platform allows it. */
(()=>{
 const grid=document.querySelector("[data-social-video-grid]");
 if(!grid)return;
 const lang=(document.documentElement.lang||"en").slice(0,2).toLowerCase();
 const T={
  uk:{open:"Дивитися всі відео ↗",ig:"Короткі відео про зведення, мастеринг і роботу в студії.",tt:"Останні публічні відео з профілю @r_music_records.",yt:"Архів коротких порад зі звуку та продакшену на YouTube."},
  ru:{open:"Смотреть все видео ↗",ig:"Короткие видео о сведении, мастеринге и работе в студии.",tt:"Последние публичные видео из профиля @r_music_records.",yt:"Архив коротких советов о звуке и продакшене на YouTube."},
  en:{open:"Watch all videos ↗",ig:"Short videos about mixing, mastering and studio work.",tt:"Latest public videos from @r_music_records.",yt:"Short tips on sound and production on YouTube."},
  de:{open:"Alle Videos ansehen ↗",ig:"Kurze Videos über Mixing, Mastering und Studioarbeit.",tt:"Neueste öffentliche Videos von @r_music_records.",yt:"Kurze Tipps zu Sound und Produktion auf YouTube."},
  fr:{open:"Voir toutes les vidéos ↗",ig:"Vidéos courtes sur le mixage, le mastering et le travail en studio.",tt:"Dernières vidéos publiques de @r_music_records.",yt:"Conseils courts sur le son et la production sur YouTube."}
 };
 const L={
  uk:["Показати відео тут","Після натискання завантажиться вміст Instagram або TikTok, який може зберігати власні cookies."],
  ru:["Показать видео здесь","После нажатия загрузится контент Instagram или TikTok, который может сохранять собственные cookies."],
  en:["Show videos here","This loads content from Instagram or TikTok, which may set their own cookies."],
  de:["Videos hier anzeigen","Dabei werden Inhalte von Instagram oder TikTok geladen, die eigene Cookies setzen können."],
  fr:["Afficher les vidéos ici","Cela charge du contenu Instagram ou TikTok, qui peut déposer ses propres cookies."]
 };
 const t=T[lang]||T.en,l=L[lang]||L.en;
 grid.querySelectorAll(".social-video-card").forEach(el=>el.remove());
 const addScript=(src,id)=>{if(document.getElementById(id))return;const s=document.createElement("script");s.id=id;s.async=true;s.src=src;document.body.appendChild(s);};
 const card=(title,text,href,body,src,id)=>{
  const el=document.createElement("article");el.className="social-video-card";
  const head=document.createElement("div");head.className="social-video-card-copy";
  const h=document.createElement("h3");h.textContent=title;
  const p=document.createElement("p");p.textContent=text;
  head.append(h,p);el.append(head);
  const link=document.createElement("a");link.className="social-video-open";link.href=href;link.target="_blank";link.rel="noopener noreferrer";link.textContent=t.open;el.append(link);
  if(body){
   const b=document.createElement("button");b.type="button";b.className="social-video-load";b.textContent=l[0];b.setAttribute("aria-label",l[0]+": "+title);
   const n=document.createElement("p");n.className="social-video-privacy";n.textContent=l[1];
   b.addEventListener("click",()=>{const w=document.createElement("div");w.className="social-video-embed";w.append(body);b.remove();n.remove();el.append(w);addScript(src,id);},{once:true});
   el.append(b,n);
  }
  grid.append(el);
 };
 card("YouTube Shorts",t.yt,"https://www.youtube.com/@r_music_records/shorts");
 const insta=document.createElement("blockquote");
 insta.className="instagram-media";
 insta.setAttribute("data-instgrm-permalink","https://www.instagram.com/r_music_records/");
 insta.setAttribute("data-instgrm-version","14");
 insta.style.cssText="background:#fff;border:0;border-radius:12px;margin:0 auto 12px;max-width:540px;width:100%;min-width:0;";
 card("Instagram Reels",t.ig,"https://www.instagram.com/r_music_records/",insta,"https://www.instagram.com/embed.js","rmm-instagram-embed");
 const tiktok=document.createElement("blockquote");
 tiktok.className="tiktok-embed";
 tiktok.setAttribute("cite","https://www.tiktok.com/@r_music_records");
 tiktok.setAttribute("data-unique-id","r_music_records");
 tiktok.setAttribute("data-embed-type","creator");
 tiktok.style.cssText="max-width:720px;min-width:0;width:100%;margin:0 auto 12px;";
 const tsec=document.createElement("section");tiktok.append(tsec);
 card("TikTok",t.tt,"https://www.tiktok.com/@r_music_records",tiktok,"https://www.tiktok.com/embed.js","rmm-tiktok-embed");
})();
