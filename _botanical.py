p='E:/Entertaiment/Project/wedding_invitation/index.html'
s=open(p,encoding='utf-8').read()

css='''
    /* Botanical corner accents */
    .botanical { position: absolute; pointer-events: none; z-index: 0; opacity: 0.16; }
    .botanical svg { width: 100%; height: 100%; }
    .botanical.tl { top: -20px; left: -20px; width: 200px; height: 200px; }
    .botanical.br { bottom: -20px; right: -20px; width: 240px; height: 240px; transform: rotate(180deg); }
    section { position: relative; overflow: hidden; }
    .section .container, .hero-inner { position: relative; z-index: 1; }
'''
s=s.replace('  </style>', css+'  </style>')

leaf = ('<svg viewBox="0 0 200 200" xmlns="http://www.w3.org/2000/svg">'
        '<g stroke="#2F4A3A" stroke-width="1.2" fill="#2F4A3A">'
        '<path d="M100 190 Q 30 150 40 80 Q 50 30 100 10 Q 150 30 160 80 Q 170 150 100 190 Z" opacity="0.55"/>'
        '<path d="M100 190 L100 10" stroke="#1C1917" stroke-width="1" opacity="0.6" fill="none"/>'
        '<path d="M100 160 Q 70 140 60 110" stroke="#1C1917" stroke-width="0.8" opacity="0.5" fill="none"/>'
        '<path d="M100 160 Q 130 140 140 110" stroke="#1C1917" stroke-width="0.8" opacity="0.5" fill="none"/>'
        '<path d="M100 120 Q 75 105 70 80" stroke="#1C1917" stroke-width="0.8" opacity="0.5" fill="none"/>'
        '<path d="M100 120 Q 125 105 130 80" stroke="#1C1917" stroke-width="0.8" opacity="0.5" fill="none"/>'
        '<path d="M100 80 Q 85 70 82 50" stroke="#1C1917" stroke-width="0.8" opacity="0.5" fill="none"/>'
        '<path d="M100 80 Q 115 70 118 50" stroke="#1C1917" stroke-width="0.8" opacity="0.5" fill="none"/>'
        '<circle cx="100" cy="10" r="3" fill="#B8860B"/>'
        '</g></svg>')

bot = '\n    <div class="botanical tl">'+leaf+'</div>\n    <div class="botanical br">'+leaf+'</div>'

s=s.replace('<section class="hero" id="heroSection">', '<section class="hero" id="heroSection">'+bot, 1)
for sid in ['coupleSection','quranSection','scheduleSection','storySection','gallerySection','giftSection','rsvpSection']:
    s=s.replace(f'<section class="section" id="{sid}">', f'<section class="section" id="{sid}">{bot}', 1)
    s=s.replace(f'<section class="section section-band" id="{sid}">', f'<section class="section section-band" id="{sid}">{bot}', 1)

open(p,'w',encoding='utf-8').write(s)
print('done')
"