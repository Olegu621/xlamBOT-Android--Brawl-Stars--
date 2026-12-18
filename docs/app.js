'use strict';
const styles = {
  aggressive: {name: 'Ближе к экшену.', description: 'Активнее сближается с противником и давит, когда есть преимущество. Учитывает тип бойца и его рабочую дистанцию.', tempo: 'Высокий', priority: 'Давление в бою', approach: 'Сближение по ситуации', glyph: '↗'},
  balanced: {name: 'Держит баланс.', description: 'Сочетает атаку с осторожным движением. Подбирает дистанцию и меняет решение по обстановке, без постоянного напора.', tempo: 'Умеренный', priority: 'Атака и выживание', approach: 'По ситуации на поле', glyph: '⇄'},
  tactical: {name: 'Сначала позиция.', description: 'Осторожнее выбирает сближение, держит дистанцию и отходит при опасности. В центре внимания — безопасное положение на поле.', tempo: 'Осторожный', priority: 'Позиция и выживание', approach: 'Контроль дистанции', glyph: '◎'}
};
const tabs = [...document.querySelectorAll('[data-style]')];
function selectStyle(tab) {
  const style = styles[tab.dataset.style];
  tabs.forEach(item => { const active = item === tab; item.setAttribute('aria-selected', String(active)); item.tabIndex = active ? 0 : -1; });
  document.querySelector('#style-panel').setAttribute('aria-labelledby', tab.id);
  for (const [field, value] of Object.entries(style)) {
    const target = field === 'glyph' ? document.querySelector('.style-glyph') : document.querySelector(`#style-${field}`);
    if (target) target.textContent = value;
  }
}
tabs.forEach((tab,index) => {
  tab.addEventListener('click', () => selectStyle(tab));
  tab.addEventListener('keydown', event => {
    const offsets = {ArrowRight: 1, ArrowDown: 1, ArrowLeft: -1, ArrowUp: -1};
    let next;
    if (event.key === 'Home') next = tabs[0];
    else if (event.key === 'End') next = tabs[tabs.length-1];
    else if (event.key in offsets) next = tabs[(index + offsets[event.key] + tabs.length) % tabs.length];
    if (next) { event.preventDefault(); selectStyle(next); next.focus(); }
  });
});
function revealAnchor() {
  const id = location.hash.slice(1);
  const target = id ? document.getElementById(id) : null;
  if (target?.matches('details')) {
    if (target.hidden) {
      const search = document.querySelector('#faq-search');
      search.value = '';
      search.dispatchEvent(new Event('input'));
    }
    target.open = true;
    target.scrollIntoView();
  }
}
window.addEventListener('hashchange', revealAnchor);
const faqSearch = document.querySelector('#faq-search');
faqSearch?.addEventListener('input', () => {
  const query = faqSearch.value.trim().toLocaleLowerCase('ru');
  let visible = 0;
  document.querySelectorAll('.faq').forEach(item => {
    item.hidden = !item.textContent.toLocaleLowerCase('ru').includes(query);
    if (!item.hidden) visible++;
  });
  document.querySelector('#faq-empty').hidden = visible > 0;
});

revealAnchor();
