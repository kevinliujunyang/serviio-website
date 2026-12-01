(() => {
  const section = document.getElementById('pricing');
  if (!section) return;
  const track = section.querySelector('.pricing-track');
  const cards = [...track.querySelectorAll('.pricing-card')];
  const zh = section.dataset.locale === 'zh';
  const reducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)');
  let billing = 'annual';
  section.querySelectorAll('[data-billing]').forEach(button => {
    button.addEventListener('click', () => {
      billing = button.dataset.billing;
      section.querySelectorAll('[data-billing]').forEach(item => item.setAttribute('aria-pressed', String(item === button)));
      section.querySelectorAll('.pricing-amount[data-annual]').forEach(item => { item.textContent = '$' + item.dataset[billing]; });
      section.querySelectorAll('.pricing-billing[data-annual]').forEach(item => {
        const yearly = Number(item.dataset.annual) * 12;
        item.textContent = billing === 'annual'
          ? (zh ? `按年支付 $${yearly.toLocaleString('en-US')}。按月支付为 $${item.dataset.monthly}/月。` : `$${yearly.toLocaleString('en-US')} billed annually. Or $${item.dataset.monthly}/month monthly.`)
          : (zh ? `按月支付。按年支付价格为 $${item.dataset.annual}/月。` : `Billed monthly. Or $${item.dataset.annual}/month billed annually.`);
      });
    });
  });
  const previous = section.querySelector('[data-pricing-direction="-1"]');
  const next = section.querySelector('[data-pricing-direction="1"]');
  function updatePosition() {
    const bounds = track.getBoundingClientRect();
    const visible = cards.map((card, index) => ({ index, rect: card.getBoundingClientRect() }))
      .filter(({ rect }) => Math.min(rect.right, bounds.right) - Math.max(rect.left, bounds.left) > rect.width / 2);
    if (visible.length) {
      const first = visible[0].index + 1;
      const last = visible.at(-1).index + 1;
      section.querySelector('.pricing-position').textContent = zh ? `方案 ${first}–${last} / 共 ${cards.length} 种` : `Plans ${first}–${last} of ${cards.length}`;
    }
    previous.disabled = track.scrollLeft < 5;
    next.disabled = track.scrollLeft + track.clientWidth >= track.scrollWidth - 5;
  }
  [previous, next].forEach(button => button.addEventListener('click', () => {
    const step = cards[1].offsetLeft - cards[0].offsetLeft;
    const count = Math.max(1, Math.floor((track.clientWidth + 20) / step));
    track.scrollBy({ left: step * count * Number(button.dataset.pricingDirection), behavior: reducedMotion.matches ? 'instant' : 'smooth' });
  }));
  track.addEventListener('scroll', updatePosition, { passive: true });
  window.addEventListener('resize', updatePosition);
  updatePosition();
  section.querySelectorAll('[data-pricing-plan]').forEach(link => link.addEventListener('click', () => {
    const form = document.querySelector('#message form');
    if (!form) return;
    for (const [name, value] of Object.entries({ pricing_plan: link.dataset.pricingPlan, pricing_billing: link.dataset.pricingBilling || billing })) {
      let input = form.querySelector(`input[name="${name}"]`);
      if (!input) { input = document.createElement('input'); input.type = 'hidden'; input.name = name; form.appendChild(input); }
      input.value = value;
    }
    let selection = form.querySelector('.pricing-selection');
    if (!selection) {
      selection = document.createElement('p');
      selection.className = 'pricing-selection';
      selection.setAttribute('role', 'status');
      form.prepend(selection);
    }
    const name = link.closest('.pricing-card').querySelector('h3').textContent;
    selection.textContent = zh ? `您选择的方案：${name}` : `Your selected plan: ${name}`;
  }));
})();
