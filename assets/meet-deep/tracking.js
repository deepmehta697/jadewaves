(() => {
  const player = document.querySelector('.meet-deep__media video');
  if (!player || typeof window.gtag !== 'function') return;

  const candidate = new URLSearchParams(window.location.hash.slice(1)).get('ref') || '';
  const code = /^[a-f0-9]{32}$/.test(candidate) ? candidate : '';
  const pageLocation = new URL('https://jadewavesenterprise.com/meet-deep/');
  // The link fragment stays out of the page request and outgoing referrers.
  // Use a canonical reporting URL with just the validated opaque code.
  if (code) pageLocation.searchParams.set('meet_ref', code);

  const tracked = new Set();
  function record(suffix) {
    if (tracked.has(suffix)) return;
    tracked.add(suffix);
    window.gtag('event', 'meet_deep_' + suffix, { page_location: pageLocation.href });
  }

  if (code) {
    let visitTimer;
    const scheduleVisit = () => {
      window.clearTimeout(visitTimer);
      if (!document.hidden && !tracked.has('link_visit')) {
        visitTimer = window.setTimeout(() => {
          if (!document.hidden) record('link_visit');
        }, 1200);
      }
    };
    document.addEventListener('visibilitychange', scheduleVisit);
    scheduleVisit();
  }

  function watchedFraction() {
    if (!Number.isFinite(player.duration) || player.duration <= 0) return 0;
    let seconds = 0;
    for (let i = 0; i < player.played.length; i += 1) {
      seconds += player.played.end(i) - player.played.start(i);
    }
    return seconds / player.duration;
  }

  player.addEventListener('playing', () => record('video_start'));
  function recordHalfway() {
    if (watchedFraction() >= 0.5) record('video_halfway');
  }
  player.addEventListener('timeupdate', recordHalfway);
  player.addEventListener('ended', () => {
    recordHalfway();
    if (watchedFraction() >= 0.95) record('video_finish');
  });
})();
