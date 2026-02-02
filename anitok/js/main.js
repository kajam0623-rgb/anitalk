/**
 * 애니톡 만화학원 홈페이지 JavaScript
 */

document.addEventListener('DOMContentLoaded', function () {
    // ============================================
    // 헤더 스크롤 효과
    // ============================================
    const header = document.getElementById('header');
    const scrollTopBtn = document.getElementById('scrollTopBtn');

    function handleScroll() {
        const scrollY = window.scrollY;

        // 헤더 스타일 변경
        if (scrollY > 50) {
            header.classList.add('scrolled');
        } else {
            header.classList.remove('scrolled');
        }

        // 맨 위로 버튼 표시/숨김
        if (scrollY > 300) {
            scrollTopBtn.style.display = 'flex';
        } else {
            scrollTopBtn.style.display = 'none';
        }
    }

    window.addEventListener('scroll', handleScroll);

    // 맨 위로 스크롤
    scrollTopBtn.addEventListener('click', function () {
        window.scrollTo({
            top: 0,
            behavior: 'smooth'
        });
    });

    // ============================================
    // 모바일 메뉴
    // ============================================
    const mobileMenuBtn = document.getElementById('mobileMenuBtn');
    const navMenu = document.querySelector('.nav-menu');
    let isMenuOpen = false;

    mobileMenuBtn.addEventListener('click', function () {
        isMenuOpen = !isMenuOpen;

        if (isMenuOpen) {
            navMenu.style.display = 'flex';
            navMenu.style.flexDirection = 'column';
            navMenu.style.position = 'absolute';
            navMenu.style.top = '100%';
            navMenu.style.left = '0';
            navMenu.style.right = '0';
            navMenu.style.background = 'rgba(15, 23, 42, 0.98)';
            navMenu.style.padding = '1rem';
            navMenu.style.gap = '0.5rem';
        } else {
            navMenu.style.display = '';
            navMenu.style.flexDirection = '';
            navMenu.style.position = '';
            navMenu.style.top = '';
            navMenu.style.left = '';
            navMenu.style.right = '';
            navMenu.style.background = '';
            navMenu.style.padding = '';
            navMenu.style.gap = '';
        }
    });

    // ============================================
    // 스크롤 애니메이션 (Fade In)
    // ============================================
    const fadeElements = document.querySelectorAll('.fade-in');

    const observerOptions = {
        threshold: 0.1,
        rootMargin: '0px 0px -50px 0px'
    };

    const fadeObserver = new IntersectionObserver(function (entries) {
        entries.forEach(function (entry) {
            if (entry.isIntersecting) {
                entry.target.classList.add('visible');
                fadeObserver.unobserve(entry.target);
            }
        });
    }, observerOptions);

    fadeElements.forEach(function (element) {
        fadeObserver.observe(element);
    });

    // ============================================
    // 숫자 카운트 애니메이션
    // ============================================
    function animateNumber(element, target, duration) {
        const start = 0;
        const startTime = performance.now();

        function update(currentTime) {
            const elapsed = currentTime - startTime;
            const progress = Math.min(elapsed / duration, 1);

            // easeOutQuart
            const eased = 1 - Math.pow(1 - progress, 4);
            const current = Math.floor(start + (target - start) * eased);

            element.textContent = current.toLocaleString() + (element.dataset.suffix || '');

            if (progress < 1) {
                requestAnimationFrame(update);
            }
        }

        requestAnimationFrame(update);
    }

    // 통계 숫자 애니메이션
    const statNumbers = document.querySelectorAll('.stat-number');
    const statsObserver = new IntersectionObserver(function (entries) {
        entries.forEach(function (entry) {
            if (entry.isIntersecting) {
                const element = entry.target;
                const text = element.textContent;
                const number = parseInt(text.replace(/[^0-9]/g, ''));
                const suffix = text.replace(/[0-9,]/g, '');

                element.dataset.suffix = suffix;
                animateNumber(element, number, 2000);
                statsObserver.unobserve(element);
            }
        });
    }, { threshold: 0.5 });

    statNumbers.forEach(function (stat) {
        statsObserver.observe(stat);
    });

    // ============================================
    // 부드러운 스크롤 네비게이션
    // ============================================
    document.querySelectorAll('a[href^="#"]').forEach(function (anchor) {
        anchor.addEventListener('click', function (e) {
            const href = this.getAttribute('href');
            if (href === '#') return;

            e.preventDefault();
            const target = document.querySelector(href);

            if (target) {
                const headerHeight = header.offsetHeight;
                const targetPosition = target.offsetTop - headerHeight;

                window.scrollTo({
                    top: targetPosition,
                    behavior: 'smooth'
                });
            }
        });
    });

    // ============================================
    // 파티클 애니메이션 개선
    // ============================================
    const particles = document.querySelectorAll('.particle');

    particles.forEach(function (particle, index) {
        // 랜덤 크기
        const size = Math.random() * 4 + 2;
        particle.style.width = size + 'px';
        particle.style.height = size + 'px';

        // 랜덤 투명도
        particle.style.opacity = Math.random() * 0.5 + 0.2;

        // 애니메이션 시간 랜덤화
        const duration = Math.random() * 10 + 10;
        particle.style.animationDuration = duration + 's';
    });

    // ============================================
    // 카드 호버 효과 (마우스 추적)
    // ============================================
    const cards = document.querySelectorAll('.admission-card, .campus-card');

    cards.forEach(function (card) {
        card.addEventListener('mousemove', function (e) {
            const rect = card.getBoundingClientRect();
            const x = e.clientX - rect.left;
            const y = e.clientY - rect.top;

            card.style.setProperty('--mouse-x', x + 'px');
            card.style.setProperty('--mouse-y', y + 'px');
        });
    });

    // ============================================
    // 현재 연도 자동 업데이트
    // ============================================
    const yearElements = document.querySelectorAll('.current-year');
    const currentYear = new Date().getFullYear();

    yearElements.forEach(function (element) {
        element.textContent = currentYear;
    });

    console.log('✅ 애니톡 홈페이지 스크립트 로드 완료');
});
