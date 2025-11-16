// setActiveNav: Highlights the current page's navigation link based on the URL
function setActiveNav() {
	var path = location.pathname.split('/').pop() || 'index.html';
	var links = document.querySelectorAll('nav a');
	for (var i = 0; i < links.length; i++) {
		var href = links[i].getAttribute('href');
		if (href === path) { links[i].classList.add('active'); }
	}
}

// toggleMenu: Toggles the primary navigation visibility for mobile viewports
function toggleMenu() {
	var nav = document.querySelector('nav');
	if (!nav) return;
	var isHidden = getComputedStyle(nav).display === 'none';
	nav.style.display = isHidden ? 'flex' : 'none';
	if (isHidden) { nav.style.flexDirection = 'column'; nav.style.gap = '16px'; }
}

// initYear: Sets the current year in the footer for copyright
function initYear() {
	var yearEl = document.getElementById('year');
	if (yearEl) { yearEl.textContent = new Date().getFullYear(); }
}

// initScrollAnimations: Adds smooth scroll animations to elements
function initScrollAnimations() {
	var observerOptions = {
		threshold: 0.1,
		rootMargin: '0px 0px -50px 0px'
	};

	var observer = new IntersectionObserver(function(entries) {
		entries.forEach(function(entry) {
			if (entry.isIntersecting) {
				entry.target.style.opacity = '1';
				entry.target.style.transform = 'translateY(0)';
			}
		});
	}, observerOptions);

	var animatedElements = document.querySelectorAll('.feature, .job-card, .hero-card, section');
	animatedElements.forEach(function(el) {
		el.style.opacity = '0';
		el.style.transform = 'translateY(30px)';
		el.style.transition = 'opacity 0.6s ease, transform 0.6s ease';
		observer.observe(el);
	});
}

// init: Runs once on page load to initialize common behaviors
function init() {
	setActiveNav();
	initYear();
	injectPartials();
	initScrollAnimations();
}

// Run init now if DOM is already ready, otherwise on DOMContentLoaded
if (document.readyState === 'complete' || document.readyState === 'interactive') {
	setTimeout(init, 0);
} else {
	document.addEventListener('DOMContentLoaded', init);
}

// injectPartials: Loads shared header and footer HTML into placeholders
function injectPartials() {
	var headerHost = document.getElementById('app-header');
	var footerHost = document.getElementById('app-footer');
	if (headerHost) {
		fetch('header.html')
			.then(function(r){ return r.text(); })
			.then(function(html){ headerHost.innerHTML = html; setActiveNav(); })
			.catch(function(err){
				console.warn('Header include failed. If opening files directly, run a local server.', err);
			});
	}
	if (footerHost) {
		fetch('footer.html')
			.then(function(r){ return r.text(); })
			.then(function(html){ footerHost.innerHTML = html; initYear(); })
			.catch(function(err){
				console.warn('Footer include failed. If opening files directly, run a local server.', err);
			});
	}
}
