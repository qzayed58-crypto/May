(()=>{
  'use strict';
  const words=Array.isArray(window.WORDS)?window.WORDS:[];
  const $=id=>document.getElementById(id);
  const storage={favorites:'indonesian-cards-favorites-v1',rate:'indonesian-cards-speech-rate-v1'};
  let index=0, visible=words.map((_,i)=>i), onlyFavorites=false, speechRate=.88, toastTimer;
  let favorites=new Set();
  try{favorites=new Set(JSON.parse(localStorage.getItem(storage.favorites)||'[]').filter(Number.isInteger))}catch{}
  try{const saved=Number(localStorage.getItem(storage.rate));if(saved>=.6&&saved<=1.2)speechRate=saved}catch{}
  const esc=s=>String(s??'').replace(/[&<>"']/g,ch=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[ch]));
  const normalize=s=>String(s??'').toLocaleLowerCase('id').normalize('NFKC');
  const soundIcon='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 9v6h4l5 4V5L8 9H4Z"/><path d="M16 9a4 4 0 0 1 0 6M18.5 6.5a7.5 7.5 0 0 1 0 11"/></svg>';
  function say(text){if(!text||!('speechSynthesis'in window))return;window.speechSynthesis.cancel();const utterance=new SpeechSynthesisUtterance(text);utterance.lang='id-ID';utterance.rate=speechRate;window.speechSynthesis.speak(utterance)}
  function fitWordToLine(){
    const title=$('word'),panel=$('wordPanel'),speaker=$('speakWord');
    if(!title||!panel||!speaker||!title.textContent)return;
    title.style.fontSize='';
    const style=getComputedStyle(title),panelStyle=getComputedStyle(panel);
    const available=Math.max(12,panel.clientWidth-parseFloat(panelStyle.paddingLeft)-parseFloat(panelStyle.paddingRight)-speaker.offsetWidth-parseFloat(panelStyle.gap||0));
    const canvas=fitWordToLine.canvas||(fitWordToLine.canvas=document.createElement('canvas'));
    const context=canvas.getContext('2d');
    if(!context)return;
    let size=parseFloat(style.fontSize)||32;
    while(size>12){context.font=`${style.fontWeight} ${size}px ${style.fontFamily}`;if(context.measureText(title.textContent).width<=available)break;size-=.5}
    title.style.fontSize=`${Math.max(12,size)}px`;
  }
  function notify(message){const node=$('toast');node.textContent=message;node.classList.add('show');clearTimeout(toastTimer);toastTimer=setTimeout(()=>node.classList.remove('show'),1800)}
  function persistFavorites(){try{localStorage.setItem(storage.favorites,JSON.stringify([...favorites]))}catch{}}
  function highlight(text,term){const safe=esc(text);const clean=String(term||'').trim();if(!clean)return safe;const pattern=clean.replace(/[.*+?^${}()|[\]\\]/g,'\\$&');if(!pattern)return safe;return safe.replace(new RegExp(pattern,'giu',),match=>`<mark>${match}</mark>`)}
  function showEmpty(){
    $('cardContent').hidden=true;$('emptyState').hidden=false;
    $('emptyTitle').textContent=onlyFavorites&&favorites.size===0?'لا توجد كلمات محفوظة بعد':'لا توجد نتائج';
    $('emptyMessage').textContent=onlyFavorites&&favorites.size===0?'احفظ كلمة بالضغط على النجمة، وستظهر هنا.':'جرّب عبارة أخرى أو امسح البحث لعرض جميع الكلمات.';
    $('counter').textContent=`0 / ${words.length}`;
  }
  function render(){
    if(!visible.length){showEmpty();return}
    $('cardContent').hidden=false;$('emptyState').hidden=true;
    index=Math.max(0,Math.min(index,visible.length-1));
    const sourceIndex=visible[index],w=words[sourceIndex];
    $('word').textContent=w.word;$('meaning').textContent=w.meaning;$('usage').textContent=w.usage;
    fitWordToLine();
    $('counter').textContent=`${index+1} / ${visible.length}`;
    const favorite=favorites.has(sourceIndex);$('favToggle').setAttribute('aria-pressed',String(favorite));
    $('favToggle').setAttribute('aria-label',favorite?'إزالة الكلمة من المفضلة':'حفظ هذه الكلمة في المفضلة');
    $('favToggle').title=favorite?'إزالة من المفضلة':'حفظ الكلمة';
    $('prev').disabled=index===0;$('next').disabled=index===visible.length-1;
    $('examples').replaceChildren();
    (w.examples||[]).forEach((example,i)=>{
      const [sentence,translation]=example;
      const row=document.createElement('article');row.className='example-row';
      const number=document.createElement('span');number.className='example-number';number.textContent=String(i+1);number.setAttribute('aria-hidden','true');
      const copy=document.createElement('div');copy.className='example-copy';
      const id=document.createElement('div');id.className='example-id';id.lang='id';id.dir='ltr';id.innerHTML=highlight(sentence,w.word);
      const ar=document.createElement('p');ar.className='example-ar';ar.textContent=translation;
      copy.append(id,ar);
      const sound=document.createElement('button');sound.type='button';sound.className='example-sound';sound.innerHTML=soundIcon;sound.setAttribute('aria-label',`استمع إلى المثال ${i+1}`);sound.title='استمع إلى المثال';sound.addEventListener('click',()=>say(sentence));
      row.append(number,copy,sound);$('examples').append(row);
    });
    $('related').replaceChildren();
    const related=Array.isArray(w.related)?w.related:[];
    if(!related.length){const empty=document.createElement('p');empty.className='empty-related';empty.textContent='لا توجد كلمات مرتبطة لهذه الكلمة.';$('related').append(empty)}
    related.forEach(item=>{
      const [word,meaning]=item;const match=words.findIndex(entry=>normalize(entry.word)===normalize(word));
      const node=document.createElement(match>=0?'button':'div');node.className='related-item'+(match>=0?' is-link':'');
      if(match>=0){node.type='button';node.title='افتح بطاقة هذه الكلمة';node.addEventListener('click',()=>{onlyFavorites=false;$('favoritesFilter').setAttribute('aria-pressed','false');$('favoritesFilter').textContent='عرض المفضلة';$('searchInput').value='';visible=words.map((_,i)=>i);index=match;render();window.scrollTo({top:0,behavior:'smooth'})})}
      const term=document.createElement('span');term.className='related-word';term.dir='ltr';term.lang='id';term.textContent=word;
      const gloss=document.createElement('span');gloss.className='related-meaning';gloss.textContent=meaning;
      node.append(term,gloss);$('related').append(node);
    });
  }
  function renderWordList(){
    const list=$('wordListItems'),fragment=document.createDocumentFragment(),currentIndex=visible[index];
    words.forEach((entry,i)=>{
      const item=document.createElement('li');item.className='word-list-entry';
      const button=document.createElement('button');button.type='button';button.className='word-list-row';button.dataset.wordIndex=String(i);
      button.setAttribute('aria-label',`${i+1}: ${entry.word} — ${entry.meaning}`);
      if(i===currentIndex)button.setAttribute('aria-current','true');
      const term=document.createElement('span');term.className='word-list-term';
      const number=document.createElement('span');number.className='word-list-number';number.textContent=String(i+1);
      const word=document.createElement('span');word.className='word-list-indonesian';word.lang='id';word.dir='ltr';word.textContent=entry.word;
      const meaning=document.createElement('span');meaning.className='word-list-meaning';meaning.textContent=entry.meaning;
      term.append(number,word);button.append(term,meaning);item.append(button);fragment.append(item);
    });
    list.replaceChildren(fragment);$('wordListCount').textContent=`${words.length} كلمة`;
  }
  function selectWord(sourceIndex){
    if(!Number.isInteger(sourceIndex)||sourceIndex<0||sourceIndex>=words.length)return;
    onlyFavorites=false;$('favoritesFilter').setAttribute('aria-pressed','false');$('favoritesFilter').textContent='عرض المفضلة';
    $('searchInput').value='';visible=words.map((_,i)=>i);index=sourceIndex;closeWordList();render();window.scrollTo({top:0,behavior:'smooth'});
  }
  function refreshFilter(){
    const q=normalize($('searchInput').value.trim());
    visible=words.map((w,i)=>({w,i})).filter(({w,i})=>{
      if(onlyFavorites&&!favorites.has(i))return false;
      if(!q)return true;
      const searchable=[w.word,w.meaning,w.category,w.usage,...(w.examples||[]).flat(),...(w.related||[]).flat()];
      return searchable.some(value=>normalize(value).includes(q));
    }).map(item=>item.i);
    index=0;render();
  }
  $('prev').addEventListener('click',()=>{if(index>0){index--;render()}});
  $('next').addEventListener('click',()=>{if(index<visible.length-1){index++;render()}});
  $('favToggle').addEventListener('click',()=>{
    if(!visible.length)return;
    const sourceIndex=visible[index];
    if(favorites.has(sourceIndex)){favorites.delete(sourceIndex);notify('أزيلت الكلمة من المفضلة')}else{favorites.add(sourceIndex);notify('حُفظت الكلمة في المفضلة')}
    persistFavorites();if(onlyFavorites)refreshFilter();else render();
  });
  $('searchToggle').addEventListener('click',()=>{
    const panel=$('searchPanel'),open=panel.hidden;panel.hidden=!open;$('searchToggle').setAttribute('aria-expanded',String(open));
    if(open)setTimeout(()=>$('searchInput').focus(),0);
  });
  $('searchInput').addEventListener('input',refreshFilter);
  $('clearSearch').addEventListener('click',()=>{$('searchInput').value='';refreshFilter();$('searchInput').focus()});
  $('favoritesFilter').addEventListener('click',()=>{onlyFavorites=!onlyFavorites;$('favoritesFilter').setAttribute('aria-pressed',String(onlyFavorites));$('favoritesFilter').textContent=onlyFavorites?'عرض جميع الكلمات':'عرض المفضلة';refreshFilter()});
  $('homeButton').addEventListener('click',()=>{$('searchInput').value='';onlyFavorites=false;$('favoritesFilter').setAttribute('aria-pressed','false');$('favoritesFilter').textContent='عرض المفضلة';visible=words.map((_,i)=>i);index=0;$('searchPanel').hidden=true;$('searchToggle').setAttribute('aria-expanded','false');render();window.scrollTo({top:0,behavior:'smooth'})});
  $('resetView').addEventListener('click',()=>{$('searchInput').value='';onlyFavorites=false;$('favoritesFilter').setAttribute('aria-pressed','false');$('favoritesFilter').textContent='عرض المفضلة';refreshFilter()});
  $('speakWord').addEventListener('click',()=>visible.length&&say(words[visible[index]].word));
  const dialog=$('settingsDialog');
  $('settingsToggle').addEventListener('click',()=>{if(typeof dialog.showModal==='function')dialog.showModal();else dialog.setAttribute('open','');$('settingsToggle').setAttribute('aria-expanded','true')});
  dialog.addEventListener('close',()=>$('settingsToggle').setAttribute('aria-expanded','false'));
  $('speechRate').value=String(speechRate);$('speechRateValue').value=`${speechRate.toFixed(2)}×`;
  $('speechRate').addEventListener('input',event=>{speechRate=Number(event.target.value);$('speechRateValue').value=`${speechRate.toFixed(2)}×`;try{localStorage.setItem(storage.rate,String(speechRate))}catch{}});
  const wordListDialog=$('wordListDialog'),wordListToggle=$('wordListToggle');
  function closeWordList(){if(typeof wordListDialog.close==='function'&&wordListDialog.open)wordListDialog.close();else{wordListDialog.removeAttribute('open');wordListToggle.setAttribute('aria-expanded','false')}}
  wordListToggle.addEventListener('click',()=>{renderWordList();if(typeof wordListDialog.showModal==='function')wordListDialog.showModal();else wordListDialog.setAttribute('open','');wordListToggle.setAttribute('aria-expanded','true')});
  $('closeWordList').addEventListener('click',closeWordList);
  wordListDialog.addEventListener('close',()=>wordListToggle.setAttribute('aria-expanded','false'));
  wordListDialog.addEventListener('click',event=>{if(event.target===wordListDialog)closeWordList()});
  $('wordListItems').addEventListener('click',event=>{const row=event.target.closest('.word-list-row[data-word-index]');if(row)selectWord(Number(row.dataset.wordIndex))});
  document.addEventListener('keydown',event=>{
    if(event.target.matches('input,textarea,select')||dialog.open||wordListDialog.open)return;
    if(event.key==='ArrowRight'){if(index<visible.length-1){index++;render()}}
    else if(event.key==='ArrowLeft'){if(index>0){index--;render()}}
    else if(event.key==='/'){event.preventDefault();if($('searchPanel').hidden)$('searchToggle').click();else $('searchInput').focus()}
    else if(event.key==='Escape'&&!$('searchPanel').hidden){$('searchPanel').hidden=true;$('searchToggle').setAttribute('aria-expanded','false')}
  });
  window.addEventListener('resize',fitWordToLine);
  if(document.fonts?.ready)document.fonts.ready.then(fitWordToLine);
  render();
})();
