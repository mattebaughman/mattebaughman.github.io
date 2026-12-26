// If the script never loads, the text is visible and the controls stay hidden.
document.documentElement.classList.add('preparing');
document.addEventListener('DOMContentLoaded', () => {
    for (const button of document.querySelectorAll('button[aria-controls]')) {
        const panel = document.getElementById(button.getAttribute('aria-controls'));
        if (!panel) continue;
        panel.hidden = true;
        button.hidden = false;
        button.addEventListener('click', () => {
            panel.hidden = !panel.hidden;
            button.setAttribute('aria-expanded', String(!panel.hidden));
        });
    }
    document.documentElement.classList.remove('preparing');

    // If the font is unavailable, the local stylesheet supplies bullets and # links.
    if (document.fonts) {
        for (const font of document.fonts) {
            if (font.family.includes('Material Icons')) {
                font.load().then(() => document.documentElement.classList.add('icons-ready'))
                    .catch(() => {}); // Keep the fallback.
            }
        }
    }
});
