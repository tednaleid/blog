// ABOUTME: Marks the contents link for the section being read and keeps it in view.
// ABOUTME: An enhancement only: without it the contents list is still a list of working links.
const links = [...document.querySelectorAll('.contents a')];
const headings = links.map(link => document.getElementById(decodeURIComponent(link.hash.slice(1))));
let active;

const sync = () => {
  const next = links[headings.findLastIndex(heading => heading && heading.getBoundingClientRect().top < 120)];
  if (next === active) return;
  active?.removeAttribute('aria-current');
  next?.setAttribute('aria-current', 'true');
  next?.scrollIntoView({ block: 'nearest' });
  active = next;
};

addEventListener('scroll', () => requestAnimationFrame(sync), { passive: true });
sync();
