from html import escape

wildlife={
'numbat':('Project Numbat','https://www.numbat.org.au/'),
'bilby':('Save the Bilby Fund','https://savethebilbyfund.org.au/'),
'possum':('Friends of Leadbeater’s Possum','https://leadbeaters.org.au/'),
'parrot':('BirdLife Australia','https://birdlife.org.au/'),
'wombat':('The Wombat Foundation','https://www.wombatfoundation.com.au/'),
'devil':('Save the Tasmanian Devil Appeal','https://www.utas.edu.au/community-and-partners/giving/the-tasmanian-devil-appeal')}

readings=[
('Feeling down','You can come as you are, even to a good thing.', 'The back row', 'Nell nearly missed the school concert. She had been crying and didn’t want to explain. Her sister texted a picture of two empty chairs by the exit. From the back row, Nell watched her nephew play the triangle four beats early. He found her in the dark and waved both sticks.', 'Is there someone you could sit beside without having to explain your day?'),
('Worried','You only need enough light for the bit of path under your feet.', 'The late ferry', 'The fog had swallowed the far bank. On the way down to the ferry, Max kept pointing his torch across the water. His daughter took his hand. “Dad, can I have some light down here?” At their feet, the wet steps shone like a little silver staircase.', 'What would help you through the next ten minutes? The rest can wait.'),
('Grieving','Sometimes love stays in the way we cut the bread.', 'The heel', 'Her dad always cut the heel thick and ate it standing at the bench. One Sunday, months after the funeral, Bea cut two thick heels from opposite ends of a loaf. She handed one to her brother. They stood at the bench for a long time, butter melting into the holes.', 'If it feels right, linger over one small thing you remember. There’s no need to find a lesson in it.'),
('Need motivation','Give the first five minutes a job small enough to finish.', 'One blue tile', 'The community pool had been closed for years. Asked to restore the mural, Sal spent a week walking past it. On Friday she brought a toothbrush and cleaned one blue tile. On Saturday a boy came over with a toothbrush of his own. “Which bit is mine?”', 'What’s your one blue tile today?'),
('Starting again','A second beginning gets to keep what the first one taught you.', 'The new stall', 'When his café closed, Dev sold everything except the little bell above the door. A year later he opened a market stall. There was nowhere to hang the bell, so he put it on the counter. His first regular rang it twice and asked for the usual.', 'What would you like to bring with you from your last attempt?'),
('Exhausted','Some evenings, the kindest plan is a shorter one.', 'The good plates', 'Jo had promised dinner for six. By five she was sitting on the kitchen floor, too tired to peel a potato. She sent a message: “Toast?” Her friends arrived with jam, cheese, tomatoes and a second toaster. Jo got out the good plates.', 'What could you make easier tonight, or ask someone to share?'),
('Feeling lost','A direction can begin with something you keep stopping to look at.', 'The long way', 'Between jobs, Fran took a different walk each morning. Her notebook was meant for career ideas. After a month it held thirty sketches of front gates. She took it to the old ironworks on the corner and asked if she could watch them make one.', 'What has caught your attention more than once lately?'),
('Grateful','A thank-you can give an ordinary moment a second life.', 'The spare pencil', 'On his last day at school, Leo gave the librarian a pencil. “You lent me one on my first day. I was too shy to ask.” She had forgotten. That afternoon she sharpened a dozen pencils and set them by the door in a mug marked “Help yourself”.', 'Whose small kindness do you still remember? You might tell them the detail that stayed.')]

style='''<style>
#purpose{font:italic 17px/1.35 Georgia,serif;color:var(--minor);margin:0 0 0 6px}.brand{display:grid;gap:3px}header{height:auto;min-height:100px;padding:14px 0}
#feelings{border-bottom:1px solid var(--rule);padding:16px 0;scroll-margin-top:12px}#feelings summary{cursor:pointer;list-style:none;display:flex;align-items:center;gap:12px;font:24px/1.25 Georgia,serif;min-height:44px}#feelings summary::-webkit-details-marker{display:none}#feelings summary:after{content:'+';color:var(--accent);font:26px Georgia;margin-left:auto}#feelings[open] summary:after{content:'−'}
#choices{display:flex;flex-wrap:wrap;gap:8px;margin:12px 0 6px}#choices button{border:1px solid var(--rule);padding:8px 16px;min-height:44px;border-radius:28px;font-size:15px}#choices button:hover{border-color:var(--accent)}#choices button[aria-pressed=true]{background:var(--ink);color:var(--bg)}#feelings :focus-visible{outline:2px solid var(--accent);outline-offset:3px}
#moment{max-width:680px;margin:24px auto 10px;padding:clamp(18px,4vw,36px);border-radius:20px;background:var(--soft);scroll-margin-top:20px}#moment blockquote{font-size:clamp(28px,3vw,39px);margin:12px 0}#moment h3{font:24px Georgia;margin:22px 0 8px}#moment p{font:18px/1.55 Georgia;margin:8px 0 18px}#moment .pause{border-top:1px solid var(--rule);padding-top:16px;font-style:italic}#moment button{text-decoration:underline;min-height:44px}#moment button+button{margin-left:20px}.protect{border-top:1px solid var(--rule);padding-top:12px;margin-top:16px;font-size:14px}.protect a{font-weight:bold;display:inline-block}
@media(max-width:740px){header{flex-wrap:wrap;gap:4px 8px;min-height:86px}#purpose{font-size:14px;margin:0}#feelings summary{font-size:22px}#feelings{padding:9px 0}#choices{display:grid;grid-template-columns:1fr 1fr}#choices button{padding:7px 3px;font-size:14px}}
@media(max-width:460px){header{position:relative;padding-bottom:34px}#purpose{position:absolute;bottom:10px;left:0}.logo{font-size:21px}nav{gap:7px}header{flex-wrap:nowrap}.logo{white-space:nowrap}}
</style>'''

def panel():
    buttons=''.join(f'<button aria-pressed="false" aria-controls="moment">{escape(x[0])}</button>' for x in readings)
    cards=''.join(f'<template><div class="tag">{escape(label)}</div><blockquote>“{escape(quote)}”</blockquote><cite>— Keno</cite><h3>{escape(title)}</h3><p>{escape(story)}</p><p class="pause">{escape(prompt)}</p></template>' for label,quote,title,story,prompt in readings)
    return f'''<details hidden id="feelings"><summary>How are you feeling?</summary><div id="choices" role="group" aria-label="Choose a feeling">{buttons}</div>{cards}<section hidden id="moment" tabindex="-1" aria-label="Your reading"><div aria-live="polite"></div><button id="again">Choose again</button><button id="closeMood">Close</button></section></details>'''

script='''<script>(()=>{
const box=document.getElementById('feelings'),result=box.querySelector('#moment'),buttons=box.querySelectorAll('#choices button'),cards=box.querySelectorAll('template'),summary=box.querySelector('summary');
box.hidden=false;if(location.hash==='#feelings')box.open=true;
function clear(){buttons.forEach(b=>b.setAttribute('aria-pressed','false'));result.hidden=true;result.firstElementChild.replaceChildren()}
buttons.forEach((b,i)=>b.onclick=()=>{clear();b.setAttribute('aria-pressed','true');result.firstElementChild.append(cards[i].content.cloneNode(true));result.hidden=false;result.focus({preventScroll:true});result.scrollIntoView({block:'nearest',behavior:'instant'})});
box.querySelector('#again').onclick=()=>{const last=box.querySelector('[aria-pressed=true]');clear();last.focus();box.scrollIntoView({block:'start',behavior:'instant'})};
box.querySelector('#closeMood').onclick=()=>{box.open=false;summary.focus()};box.ontoggle=()=>{if(!box.open)clear()};
})();</script>'''

def enhance(page,key,home):
    org,link=wildlife[key]
    page=page.replace('</head>',style+'</head>').replace('<header><a','<header><div class="brand"><a').replace('</a><nav>','</a><div id="purpose">Inspiring Humans. Protecting Wildlife</div></div><nav>')
    page=page.replace('</aside>',f'<div class="protect">Help protect this species<br><a target="_blank" rel="noopener noreferrer" href="{link}">{escape(org)} ↗</a></div></aside>')
    if home:page=page.replace('<main>','<main>'+panel()).replace('</body>',script+'</body>')
    else:page=page.replace('<main>','<main><div style="padding-top:16px"><a href="/#feelings">How are you feeling? →</a></div>')
    return page
