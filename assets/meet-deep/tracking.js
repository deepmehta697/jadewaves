(() => {
  const campaign = document.querySelector('[data-video-campaign]');
  const player = campaign?.querySelector('video');
  if (!player) return;

  const category = campaign.dataset.videoCampaign;
  const isPublic = category === 'public';
  const key = campaign.dataset.videoKey;
  if (!['public', 'industry', 'prospect'].includes(category) || !/^[a-z0-9-]+$/.test(key)) return;
  const candidate = new URLSearchParams(location.hash.slice(1)).get('ref') || '';
  const code = isPublic && /^[a-f0-9]{32}$/.test(candidate) ? candidate : '';
  const pageLocation = new URL(isPublic ? '/meet-deep/' : '/introductions/', 'https://jadewavesenterprise.com');
  if (code) pageLocation.searchParams.set('meet_ref', code);
  if (!isPublic) pageLocation.searchParams.set('campaign', key);
  const tracked = new Set();
  function record(suffix, values = {}, once = true) {
    if (once && tracked.has(suffix)) return;
    if (typeof window.gtag !== 'function') return;
    tracked.add(suffix);
    window.gtag('event', (isPublic ? 'meet_deep_' : 'intro_' + category + '_') + suffix, {
      page_location: pageLocation.href,
      page_title: isPublic ? 'Meet Deep Mehta' : 'Jade Waves introduction',
      page_referrer: '',
      video_category: category,
      video_campaign: key,
      ...values,
    });
  }

  let visitTimer;
  const scheduleVisit = () => {
    clearTimeout(visitTimer);
    if (document.hidden || tracked.has('page_visit')) return;
    visitTimer = setTimeout(() => {
      if (document.hidden) return;
      record('page_visit');
      if (code) record('link_visit');
    }, 1200);
  };
  document.addEventListener('visibilitychange', scheduleVisit);
  scheduleVisit();

  function watchedFraction() {
    if (!Number.isFinite(player.duration) || player.duration <= 0) return 0;
    let seconds = 0;
    for (let i = 0; i < player.played.length; i += 1) {
      seconds += player.played.end(i) - player.played.start(i);
    }
    return seconds / player.duration;
  }
  player.addEventListener('playing', () => record('video_start'));
  function milestones() {
    const fraction = watchedFraction();
    if (fraction >= .25) record('video_25', { video_percent: 25 });
    if (fraction >= .5) record('video_halfway', { video_percent: 50 });
    if (fraction >= .75) record('video_75', { video_percent: 75 });
    return fraction;
  }
  player.addEventListener('timeupdate', milestones);
  player.addEventListener('ended', () => {
    const fraction = milestones();
    if (fraction >= .95) record('video_finish');
    // Browsers may omit the last frame from the played range.
    if (fraction >= .99 && (1 - fraction) * player.duration <= .25) {
      record('video_100', { video_percent: 100 });
    }
  });
  document.addEventListener('click', event => {
    const watch = event.target.closest('[data-intro-watch]');
    if (watch) {
      event.preventDefault();
      player.closest('figure')?.scrollIntoView({ block: 'start' });
      player.focus({ preventScroll: true });
      player.play().catch(() => {});
      return;
    }
    const link = event.target.closest('[data-intro-cta]');
    if (!link) return;
    const action = link.dataset.introCta;
    if (action === 'contact' || action === 'products') record(action + '_click', {}, false);
    // Keep any recipient fragment intact when using the in-page contact CTA.
    if (code && action === 'contact' && new URL(link.href).hash === '#contact') {
      event.preventDefault();
      document.getElementById('contact')?.scrollIntoView({ block: 'start' });
      document.querySelector('#contact input[name="name"]')?.focus({ preventScroll: true });
    }
  });
})();
