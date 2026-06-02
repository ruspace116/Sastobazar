/* ============================================
   SASTOBAZZAR — Main JavaScript
   GSAP + ScrollTrigger + Lenis
   ============================================ */

gsap.registerPlugin(ScrollTrigger);

document.addEventListener('DOMContentLoaded', () => {

    // ─── Lenis Smooth Scroll ─────────────────────
    const lenis = new Lenis();
    lenis.on('scroll', ScrollTrigger.update);
    gsap.ticker.add((time) => lenis.raf(time * 1000));
    gsap.ticker.lagSmoothing(0);

    // ─── Carousel ────────────────────────────────
    const track = document.getElementById('carousel-track');
    const dots = document.querySelectorAll('.dot');
    const prevBtn = document.getElementById('carousel-prev');
    const nextBtn = document.getElementById('carousel-next');

    if (track && dots.length) {
        let currentSlide = 0;
        const totalSlides = dots.length;
        let autoSlideTimer = null;

        function goToSlide(index) {
            currentSlide = ((index % totalSlides) + totalSlides) % totalSlides;
            track.style.transform = `translateX(-${currentSlide * 100}%)`;
            dots.forEach((d, i) => d.classList.toggle('active', i === currentSlide));
        }

        function startAutoSlide() {
            stopAutoSlide();
            autoSlideTimer = setInterval(() => goToSlide(currentSlide + 1), 4000);
        }

        function stopAutoSlide() {
            if (autoSlideTimer) clearInterval(autoSlideTimer);
        }

        if (prevBtn) prevBtn.addEventListener('click', () => { goToSlide(currentSlide - 1); startAutoSlide(); });
        if (nextBtn) nextBtn.addEventListener('click', () => { goToSlide(currentSlide + 1); startAutoSlide(); });
        dots.forEach(dot => {
            dot.addEventListener('click', () => {
                goToSlide(parseInt(dot.dataset.index));
                startAutoSlide();
            });
        });

        const carousel = document.getElementById('hero-carousel');
        if (carousel) {
            carousel.addEventListener('mouseenter', stopAutoSlide);
            carousel.addEventListener('mouseleave', startAutoSlide);
        }
        startAutoSlide();
    }

    // ─── Hamburger Menu ──────────────────────────
    const hamburger = document.getElementById('hamburger');
    const mobileMenu = document.getElementById('mobile-menu');

    if (hamburger && mobileMenu) {
        hamburger.addEventListener('click', () => {
            hamburger.classList.toggle('active');
            mobileMenu.classList.toggle('open');
        });
        mobileMenu.querySelectorAll('a').forEach(link => {
            link.addEventListener('click', () => {
                hamburger.classList.remove('active');
                mobileMenu.classList.remove('open');
            });
        });
    }

    // ─── Navbar scroll effect ────────────────────
    const navbar = document.getElementById('navbar');
    if (navbar) {
        window.addEventListener('scroll', () => {
            if (window.scrollY > 50) {
                navbar.style.boxShadow = '0 2px 20px rgba(0,0,0,0.06)';
            } else {
                navbar.style.boxShadow = 'none';
            }
        }, { passive: true });
    }

    // ─── Flash Sale Timer ────────────────────────
    const timerHours = document.getElementById('timer-hours');
    const timerMins = document.getElementById('timer-mins');
    const timerSecs = document.getElementById('timer-secs');

    if (timerHours && timerMins && timerSecs) {
        let totalSeconds = 2 * 3600 + 45 * 60 + 30;
        function updateTimer() {
            if (totalSeconds <= 0) { timerHours.textContent = '00'; timerMins.textContent = '00'; timerSecs.textContent = '00'; return; }
            const h = Math.floor(totalSeconds / 3600);
            const m = Math.floor((totalSeconds % 3600) / 60);
            const s = totalSeconds % 60;
            timerHours.textContent = String(h).padStart(2, '0');
            timerMins.textContent = String(m).padStart(2, '0');
            timerSecs.textContent = String(s).padStart(2, '0');
            totalSeconds--;
        }
        updateTimer();
        setInterval(updateTimer, 1000);
    }

    // ─── Auto-dismiss toasts ─────────────────────
    document.querySelectorAll('.toast').forEach(toast => {
        setTimeout(() => {
            gsap.to(toast, { opacity: 0, x: 100, duration: 0.3, onComplete: () => toast.remove() });
        }, 5000);
    });

    // ─── Floating SVG Shapes (parallax) ──────────
    document.querySelectorAll('.deco-shape').forEach((shape, i) => {
        gsap.to(shape, {
            y: `random(-80, 80)`,
            x: `random(-40, 40)`,
            rotation: `random(-25, 25)`,
            duration: 'random(6, 12)',
            repeat: -1,
            yoyo: true,
            ease: 'sine.inOut',
            delay: i * 0.3,
        });
    });

    // ─── Hero slide-in animations ────────────────
    const heroSlides = document.querySelectorAll('.slide-content');
    heroSlides.forEach(slide => {
        const tag = slide.querySelector('.slide-tag');
        const heading = slide.querySelector('h1');
        const p = slide.querySelector('p');
        const btn = slide.querySelector('.btn');

        if (tag) gsap.fromTo(tag, { opacity: 0, y: 20 }, { opacity: 1, y: 0, duration: 0.6, ease: 'power3.out', delay: 0.2 });
        if (heading) gsap.fromTo(heading, { opacity: 0, y: 30 }, { opacity: 1, y: 0, duration: 0.7, ease: 'power3.out', delay: 0.35 });
        if (p) gsap.fromTo(p, { opacity: 0, y: 20 }, { opacity: 1, y: 0, duration: 0.6, ease: 'power3.out', delay: 0.5 });
        if (btn) gsap.fromTo(btn, { opacity: 0, y: 15 }, { opacity: 1, y: 0, duration: 0.5, ease: 'power3.out', delay: 0.65 });
    });

    // ─── Section title reveal (ScrollTrigger) ────
    document.querySelectorAll('.section-title').forEach(title => {
        gsap.fromTo(title,
            { opacity: 0, y: 60 },
            {
                opacity: 1, y: 0,
                duration: 0.8,
                ease: 'power3.out',
                scrollTrigger: { trigger: title, start: 'top 85%', once: true }
            }
        );
    });

    document.querySelectorAll('.section-subtitle').forEach(sub => {
        gsap.fromTo(sub,
            { opacity: 0, y: 30 },
            {
                opacity: 1, y: 0,
                duration: 0.6,
                ease: 'power3.out',
                delay: 0.15,
                scrollTrigger: { trigger: sub, start: 'top 85%', once: true }
            }
        );
    });

    // ─── Category cards stagger ──────────────────
    const categoryCards = document.querySelectorAll('.category-card');
    if (categoryCards.length) {
        gsap.fromTo(categoryCards,
            { opacity: 0, y: 40, scale: 0.92 },
            {
                opacity: 1, y: 0, scale: 1,
                duration: 0.5,
                stagger: 0.08,
                ease: 'back.out(1.4)',
                scrollTrigger: { trigger: '.category-scroll', start: 'top 80%', once: true }
            }
        );
    }

    // ─── Product cards stagger reveal ────────────
    document.querySelectorAll('.product-grid').forEach(grid => {
        const cards = grid.querySelectorAll('.product-card');
        if (cards.length) {
            gsap.fromTo(cards,
                { opacity: 0, y: 50, scale: 0.95 },
                {
                    opacity: 1, y: 0, scale: 1,
                    duration: 0.5,
                    stagger: 0.06,
                    ease: 'power3.out',
                    scrollTrigger: { trigger: grid, start: 'top 80%', once: true }
                }
            );
        }
    });

    // ─── Horizontal scroll cards ─────────────────
    document.querySelectorAll('.product-scroll').forEach(scroll => {
        const cards = scroll.querySelectorAll('.product-card');
        if (cards.length) {
            gsap.fromTo(cards,
                { opacity: 0, x: 60 },
                {
                    opacity: 1, x: 0,
                    duration: 0.5,
                    stagger: 0.08,
                    ease: 'power3.out',
                    scrollTrigger: { trigger: scroll, start: 'top 80%', once: true }
                }
            );
        }
    });

    // ─── Stat cards counter animation ────────────
    document.querySelectorAll('.stat-card').forEach((card, i) => {
        gsap.fromTo(card,
            { opacity: 0, y: 30 },
            {
                opacity: 1, y: 0,
                duration: 0.5,
                delay: i * 0.1,
                ease: 'power3.out',
                scrollTrigger: { trigger: card, start: 'top 85%', once: true }
            }
        );
    });

    // ─── CTA banner parallax + scale ─────────────
    const ctaBanner = document.querySelector('.cta-banner');
    if (ctaBanner) {
        gsap.fromTo(ctaBanner,
            { scale: 0.95, opacity: 0.7 },
            {
                scale: 1, opacity: 1,
                ease: 'none',
                scrollTrigger: {
                    trigger: ctaBanner,
                    start: 'top 85%',
                    end: 'top 30%',
                    scrub: 1,
                }
            }
        );
    }

    // ─── Flash timer entrance ────────────────────
    const flashTimer = document.getElementById('flash-timer');
    if (flashTimer) {
        gsap.fromTo(flashTimer,
            { opacity: 0, x: 30 },
            {
                opacity: 1, x: 0,
                duration: 0.6,
                ease: 'power3.out',
                scrollTrigger: { trigger: flashTimer, start: 'top 85%', once: true }
            }
        );
    }

    // ─── Footer reveal ───────────────────────────
    const footer = document.querySelector('.footer');
    if (footer) {
        const footerCols = footer.querySelectorAll('.footer-col');
        gsap.fromTo(footerCols,
            { opacity: 0, y: 25 },
            {
                opacity: 1, y: 0,
                duration: 0.5,
                stagger: 0.1,
                ease: 'power3.out',
                scrollTrigger: { trigger: footer, start: 'top 90%', once: true }
            }
        );
    }

    // ─── Image loader wipe (from example #3) ─────
    document.querySelectorAll('.product-image-wrap').forEach(wrap => {
        const img = wrap.querySelector('img');
        if (!img) return;

        const wipe = document.createElement('div');
        wipe.className = 'image-wipe';
        wipe.setAttribute('aria-hidden', 'true');
        wrap.appendChild(wipe);

        gsap.set(wipe, { scaleX: 1, transformOrigin: 'right center' });

        gsap.to(wipe, {
            scaleX: 0,
            duration: 0.7,
            ease: 'power2.inOut',
            scrollTrigger: { trigger: wrap, start: 'top 80%', once: true },
            onComplete: () => wipe.remove(),
        });
    });

    // ─── Dashboard listings table row stagger ────
    const tableRows = document.querySelectorAll('.listings-table tbody tr');
    if (tableRows.length) {
        gsap.fromTo(tableRows,
            { opacity: 0, x: -20 },
            {
                opacity: 1, x: 0,
                duration: 0.35,
                stagger: 0.06,
                ease: 'power2.out',
                scrollTrigger: { trigger: '.listings-table', start: 'top 85%', once: true }
            }
        );
    }

    // ─── Subscribe plans entrance ────────────────
    const planCards = document.querySelectorAll('.plan-card');
    if (planCards.length) {
        gsap.fromTo(planCards,
            { opacity: 0, y: 50, scale: 0.94 },
            {
                opacity: 1, y: 0, scale: 1,
                duration: 0.6,
                stagger: 0.15,
                ease: 'back.out(1.2)',
                scrollTrigger: { trigger: '.plans-grid', start: 'top 80%', once: true }
            }
        );
    }

    // ─── Search filters slide in ─────────────────
    const filterSidebar = document.querySelector('.filter-sidebar');
    if (filterSidebar) {
        gsap.fromTo(filterSidebar,
            { opacity: 0, x: -30 },
            {
                opacity: 1, x: 0,
                duration: 0.5,
                ease: 'power3.out',
                scrollTrigger: { trigger: filterSidebar, start: 'top 85%', once: true }
            }
        );
    }

    // ─── Product detail image zoom ───────────────
    const detailImage = document.querySelector('.product-detail-image');
    if (detailImage) {
        const img = detailImage.querySelector('img');
        if (img) {
            gsap.fromTo(img,
                { scale: 1.15, opacity: 0 },
                {
                    scale: 1, opacity: 1,
                    duration: 0.9,
                    ease: 'power3.out',
                    scrollTrigger: { trigger: detailImage, start: 'top 80%', once: true }
                }
            );
        }
    }

    // ─── Detail info stagger ─────────────────────
    const detailInfo = document.querySelector('.product-detail-info');
    if (detailInfo) {
        const children = detailInfo.children;
        gsap.fromTo(children,
            { opacity: 0, y: 20 },
            {
                opacity: 1, y: 0,
                duration: 0.4,
                stagger: 0.08,
                ease: 'power3.out',
                delay: 0.3,
                scrollTrigger: { trigger: detailInfo, start: 'top 80%', once: true }
            }
        );
    }

    // ─── Magnetic button hover effect ────────────
    document.querySelectorAll('.btn-accent').forEach(btn => {
        btn.addEventListener('mousemove', (e) => {
            const rect = btn.getBoundingClientRect();
            const x = (e.clientX - rect.left - rect.width / 2) * 0.15;
            const y = (e.clientY - rect.top - rect.height / 2) * 0.15;
            gsap.to(btn, { x, y, duration: 0.3, ease: 'power2.out' });
        });
        btn.addEventListener('mouseleave', () => {
            gsap.to(btn, { x: 0, y: 0, duration: 0.4, ease: 'elastic.out(1, 0.5)' });
        });
    });

    // ─── Cursor follower on product cards ────────
    document.querySelectorAll('.product-card').forEach(card => {
        card.addEventListener('mousemove', (e) => {
            const rect = card.getBoundingClientRect();
            const x = ((e.clientX - rect.left) / rect.width - 0.5) * 6;
            const y = ((e.clientY - rect.top) / rect.height - 0.5) * 6;
            gsap.to(card, { rotateX: -y, rotateY: x, transformPerspective: 800, duration: 0.3 });
        });
        card.addEventListener('mouseleave', () => {
            gsap.to(card, { rotateX: 0, rotateY: 0, duration: 0.5, ease: 'power2.out' });
        });
    });

    // ─── Page load entrance ──────────────────────
    gsap.fromTo('main.main-content',
        { opacity: 0, y: 12 },
        { opacity: 1, y: 0, duration: 0.45, ease: 'power2.out' }
    );

    // ─── Decorative shape scroll parallax ────────
    document.querySelectorAll('.shape-float').forEach((shape, i) => {
        const direction = i % 2 === 0 ? 1 : -1;
        gsap.to(shape, {
            y: direction * gsap.utils.random(60, 140),
            rotation: direction * gsap.utils.random(10, 30),
            ease: 'none',
            scrollTrigger: {
                trigger: shape.closest('.section') || shape.parentElement,
                start: 'top bottom',
                end: 'bottom top',
                scrub: 1.5,
            }
        });
    });
});
