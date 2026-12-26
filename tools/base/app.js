// Shared behaviour for all pages. No dependencies.
(function () {
  var root = document.documentElement;

  function stored() {
    try { return localStorage.getItem('theme'); } catch (e) { return null; }
  }
  function store(v) {
    try { localStorage.setItem('theme', v); } catch (e) { /* private mode: ignore */ }
  }

  var saved = stored();
  if (saved === 'light' || saved === 'dark') root.setAttribute('data-theme', saved);

  function isDark() {
    var t = root.getAttribute('data-theme');
    if (t) return t === 'dark';
    return window.matchMedia('(prefers-color-scheme: dark)').matches;
  }

  document.addEventListener('click', function (e) {
    var btn = e.target.closest('[data-theme-toggle]');
    if (!btn) return;
    var next = isDark() ? 'light' : 'dark';
    root.setAttribute('data-theme', next);
    store(next);
  });
})();

// Course sidebar and previous/next links, built from window.COURSE_NAV (nav.js in the course folder).
// A page opts in with <html data-course-root="..">, the relative path back to the course folder.
(function () {
  var root = document.documentElement;
  var nav = window.COURSE_NAV;
  var courseRoot = root.getAttribute('data-course-root');
  var holder = document.querySelector('[data-sidebar]');
  if (!nav || courseRoot === null || !holder) return;

  function abs(href) { return new URL(courseRoot + '/' + href, location.href).href; }
  function clean(u) { return u.split('#')[0].split('?')[0]; }
  var here = clean(location.href);
  var flat = [];

  function setOpen(btn, list, open) {
    list.hidden = !open;
    btn.setAttribute('aria-expanded', open ? 'true' : 'false');
  }

  function build(items) {
    var ul = document.createElement('ul');
    items.forEach(function (it) {
      var li = document.createElement('li');
      if (it.group) {
        li.className = 'sb-group';
        var label = document.createElement('div');
        label.className = 'sb-label';
        label.textContent = it.group;
        li.appendChild(label);
        li.appendChild(build(it.items));
      } else {
        var row = document.createElement('div');
        row.className = 'sb-row';
        var a = document.createElement('a');
        a.href = abs(it.href);
        a.textContent = it.title;
        if (clean(a.href) === here) a.setAttribute('aria-current', 'page');
        flat.push({ title: it.title, href: a.href });
        row.appendChild(a);
        li.appendChild(row);
        if (it.items) {
          var sub = build(it.items);
          var btn = document.createElement('button');
          btn.type = 'button';
          btn.className = 'sb-twisty';
          btn.setAttribute('aria-label', 'Show or hide pages under ' + it.title);
          row.appendChild(btn);
          li.appendChild(sub);
          setOpen(btn, sub, !!(a.getAttribute('aria-current') || sub.querySelector('[aria-current]')));
          btn.addEventListener('click', function (b, s) {
            return function () { setOpen(b, s, s.hidden); };
          }(btn, sub));
        }
      }
      ul.appendChild(li);
    });
    return ul;
  }

  var top = document.createElement('a');
  top.className = 'sb-course';
  top.href = abs(nav.home);
  top.textContent = nav.title;
  holder.appendChild(top);
  holder.appendChild(build(nav.items));

  // Open / close: a drawer on narrow screens, a collapsible column on wide ones.
  var wide = window.matchMedia('(min-width: 1000px)');
  var overlay = document.createElement('div');
  overlay.className = 'sb-overlay';
  document.body.appendChild(overlay);
  try { if (localStorage.getItem('sidebar') === 'collapsed') root.classList.add('sb-collapsed'); } catch (e) {}

  function closeDrawer() { root.classList.remove('sb-open'); }
  document.addEventListener('click', function (e) {
    if (!e.target.closest('[data-nav-toggle]')) return;
    if (wide.matches) {
      var collapsed = root.classList.toggle('sb-collapsed');
      try { localStorage.setItem('sidebar', collapsed ? 'collapsed' : 'open'); } catch (err) {}
    } else {
      root.classList.toggle('sb-open');
    }
  });
  overlay.addEventListener('click', closeDrawer);
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') closeDrawer(); });

  // Previous / next, in sidebar order.
  var pager = document.querySelector('[data-pager]');
  var i = -1;
  flat.forEach(function (p, n) { if (clean(p.href) === here) i = n; });
  if (pager && i >= 0) {
    var link = function (p, cls, before, after) {
      var a = document.createElement('a');
      a.className = cls;
      a.href = p.href;
      a.innerHTML = before + '<span></span>' + after;
      a.querySelector('span').textContent = p.title;
      return a;
    };
    if (i > 0) pager.insertBefore(link(flat[i - 1], 'btn secondary', '<span aria-hidden="true">←</span> ', ''), pager.firstChild);
    if (i < flat.length - 1) pager.appendChild(link(flat[i + 1], 'btn', '', ' <span aria-hidden="true">→</span>'));
  }
})();
