document.addEventListener('DOMContentLoaded', () => {
    const filterButtons = document.querySelectorAll('.filter-btn');
    const projectCards = document.querySelectorAll('.project-card');

    filterButtons.forEach(button => {
        button.addEventListener('click', (e) => {
            const category = e.target.id.replace('btn-', '');

            filterButtons.forEach(btn => {
                btn.classList.remove('bg-teal-500', 'text-slate-900', 'font-semibold');
                btn.classList.add('text-gray-400');
            });

            e.target.classList.add('bg-teal-500', 'text-slate-900', 'font-semibold');
            e.target.classList.remove('text-gray-400');

            projectCards.forEach(card => {
                const cardCategory = card.getAttribute('data-category');
                if (category === 'all' || cardCategory === category) {
                    card.style.display = 'flex';
                } else {
                    card.style.display = 'none';
                }
            });
        });
    });
});