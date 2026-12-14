const menu=document.querySelector('dialog');
document.querySelector('#open').onclick=()=>menu.showModal();
menu.onclick=e=>{if(e.target===menu)menu.close()};
document.querySelectorAll('[data-email-href]').forEach(a=>{
 a.href='mailto:'+ATC.email;
 a.textContent=ATC.email;
});
const form=document.querySelector('#request');
if(form)form.onsubmit=e=>{
 e.preventDefault();
 const body=Array.from(new FormData(form),([key,value])=>key+': '+value).join('\n\n');
 location.href='mailto:'+ATC.email+'?subject=Projektanfrage%20Drakory%20Digital&body='+encodeURIComponent(body);
};
