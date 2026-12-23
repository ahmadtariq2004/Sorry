import streamlit as st


st.set_page_config(
    page_title="A Little Note for Aqsa",
    page_icon="💗",
    layout="centered",
    initial_sidebar_state="collapsed",
)


def mascot_svg(kind: str = "bunny", mood: str = "happy") -> str:
    """Return a small, original inline mascot illustration."""
    if kind == "cat":
        ears = '<path d="M34 48 29 15l25 20M67 35l25-20-5 34" fill="#fff8ff" stroke="#a971c9" stroke-width="4" stroke-linejoin="round"/>'
        face = '<path d="M35 48c0-17 14-29 31-29s31 12 31 29v25c0 18-14 29-31 29S35 91 35 73Z" fill="#fff8ff" stroke="#a971c9" stroke-width="4"/>'
    else:
        ears = '<path d="M44 42C27 15 32 2 44 7c10 4 14 19 15 33M72 40c2-28 14-37 22-27 7 9 1 23-9 34" fill="#fff8ff" stroke="#a971c9" stroke-width="4" stroke-linejoin="round"/>'
        face = '<ellipse cx="65" cy="65" rx="36" ry="34" fill="#fff8ff" stroke="#a971c9" stroke-width="4"/>'
    eyes = '<path d="M51 61q4-6 8 0M73 61q4-6 8 0" fill="none" stroke="#60416e" stroke-width="3" stroke-linecap="round"/>'
    if mood == "sad":
        eyes = '<path d="m51 61 7 3m15-3-7 3" fill="none" stroke="#60416e" stroke-width="3" stroke-linecap="round"/>'
        mouth = '<path d="M61 77q5-6 10 0" fill="none" stroke="#d66b95" stroke-width="3" stroke-linecap="round"/>'
        tears = '<path d="M48 67q-5 8 0 10 5-2 0-10m35-1q-5 8 0 10 5-2 0-10" fill="#93d9f2"/>'
    elif mood == "pleading":
        eyes = '<ellipse cx="55" cy="61" rx="4" ry="6" fill="#60416e"/><ellipse cx="77" cy="61" rx="4" ry="6" fill="#60416e"/><circle cx="56" cy="59" r="1.5" fill="white"/><circle cx="78" cy="59" r="1.5" fill="white"/>'
        mouth = '<ellipse cx="66" cy="77" rx="4" ry="5" fill="none" stroke="#d66b95" stroke-width="3"/>'
        tears = ""
    else:
        mouth = '<path d="M59 73q7 8 14 0" fill="none" stroke="#d66b95" stroke-width="3" stroke-linecap="round"/>'
        tears = ""
    return (
        '<svg viewBox="0 0 130 135" role="img" aria-label="Cute illustrated '
        + ("cat" if kind == "cat" else "bunny")
        + '" xmlns="http://www.w3.org/2000/svg">'
        + '<ellipse cx="66" cy="125" rx="35" ry="6" fill="#b97ed0" opacity=".17"/>'
        + ears
        + face
        + '<ellipse cx="46" cy="72" rx="8" ry="4" fill="#f4a2bd" opacity=".7"/>'
        + '<ellipse cx="86" cy="72" rx="8" ry="4" fill="#f4a2bd" opacity=".7"/>'
        + eyes
        + mouth
        + tears
        + '<path d="M38 96q27 18 54 0v15q-27 19-54 0Z" fill="#f7b6ce" stroke="#a971c9" stroke-width="3"/>'
        + '<circle cx="99" cy="39" r="5" fill="#ffe3a6"/><path d="M103 25v9m-4-5h8" stroke="#fff" stroke-width="2" stroke-linecap="round"/>'
        + "</svg>"
    )


st.markdown(
    """
    <style>
    :root {
        --ink: #573d6d;
        --pink: #ec78ad;
        --lavender: #a47de0;
        --glass: rgba(255, 250, 255, .76);
    }
    html, body, [data-testid="stAppViewContainer"] {
        min-height: 100%;
        background:
            radial-gradient(ellipse at 12% 18%, rgba(255,255,255,.76), transparent 27%),
            radial-gradient(ellipse at 87% 76%, rgba(255,218,237,.8), transparent 31%),
            linear-gradient(135deg, #f9c9df 0%, #e6c8f4 48%, #d1c7fb 100%) !important;
        color: var(--ink);
    }
    [data-testid="stHeader"], [data-testid="stToolbar"] { background: transparent; }
    [data-testid="stMainBlockContainer"] {
        max-width: 900px;
        padding: 2rem 1.1rem 3.2rem;
        position: relative;
        z-index: 1;
    }
    [data-testid="stVerticalBlock"] { gap: .7rem; }
    .ambient {
        position: fixed; inset: 0; z-index: 0; pointer-events: none; overflow: hidden;
        background-image:
            radial-gradient(2px 2px at 12% 34%, rgba(255,255,255,.95) 50%, transparent 70%),
            radial-gradient(2px 2px at 77% 21%, rgba(255,255,255,.9) 50%, transparent 70%),
            radial-gradient(2px 2px at 91% 60%, rgba(255,255,255,.8) 50%, transparent 70%),
            radial-gradient(2px 2px at 39% 82%, rgba(255,255,255,.85) 50%, transparent 70%);
        animation: twinkle 3.4s ease-in-out infinite alternate;
    }
    .float-heart {
        position: fixed; z-index: 0; pointer-events: none; opacity: .55;
        color: #fff5fb; font-size: 25px;
        text-shadow: 0 0 15px rgba(239,112,174,.65);
        animation: drift 7s ease-in-out infinite;
    }
    .h1 { left: 6%; top: 26%; animation-delay: -2s; }
    .h2 { right: 8%; top: 19%; font-size: 19px; animation-delay: -4s; }
    .h3 { right: 12%; bottom: 18%; font-size: 30px; animation-delay: -1s; }
    .h4 { left: 13%; bottom: 12%; font-size: 17px; animation-delay: -5s; }
    .page-wrap { text-align: center; animation: soft-in .85s ease both; }
    .eyebrow {
        color: #9163a9; letter-spacing: .22em; text-transform: uppercase;
        font-size: .74rem; font-weight: 800; margin: .3rem 0 .75rem;
    }
    .welcome-title {
        font-family: "Trebuchet MS", "Segoe UI", cursive;
        color: #734b92; font-size: clamp(2rem, 6vw, 3.5rem);
        line-height: 1.12; margin: .25rem auto .65rem;
        text-shadow: 0 3px 0 rgba(255,255,255,.8), 0 0 24px rgba(221,131,194,.4);
    }
    .welcome-subtitle { color: #8b6d9b; font-size: 1.05rem; margin: 0 auto 1.3rem; }
    .mascot-row {
        display: flex; align-items: center; justify-content: center; gap: clamp(1rem, 6vw, 3.8rem);
        margin: .5rem auto 1.15rem;
    }
    .mascot {
        width: clamp(76px, 15vw, 132px); filter: drop-shadow(0 10px 13px rgba(131,75,157,.18));
        animation: bob 3.2s ease-in-out infinite;
    }
    .mascot svg { display: block; width: 100%; height: auto; }
    .mascot:nth-child(2) { animation-delay: -.9s; }
    .mascot:nth-child(3) { animation-delay: -1.7s; }
    .note-card {
        margin: .65rem auto 1rem; padding: clamp(1.2rem, 4vw, 2rem);
        background: var(--glass); border: 1px solid rgba(255,255,255,.86);
        border-radius: 28px; box-shadow: 0 18px 55px rgba(115,75,146,.17), inset 0 1px 0 white;
        backdrop-filter: blur(14px); text-align: left; max-width: 760px;
        animation: soft-in .9s ease both;
    }
    .question {
        color: #68477f; text-align: center; font-family: "Trebuchet MS", cursive;
        font-size: clamp(1.45rem, 4vw, 2rem); font-weight: 800; line-height: 1.5;
        margin: .45rem auto 1.1rem; max-width: 700px;
        animation: text-reveal 1.15s ease both;
    }
    .apology {
        color: #59446a; font-size: clamp(1.04rem, 2.5vw, 1.17rem);
        line-height: 1.9; letter-spacing: .005em;
    }
    .apology p { margin: 0 0 1rem; }
    .apology strong { color: #b44d8d; text-shadow: 0 1px 10px rgba(229,123,185,.22); }
    .card-caption { text-align: center; color: #a271aa; font-size: .85rem; margin: 0 0 .5rem; }
    .action-hint { text-align: center; color: #967aa3; font-size: .88rem; margin: 0 0 .35rem; }
    [data-testid="stButton"] { display: flex; justify-content: center; }
    [data-testid="stButton"] > button {
        min-height: 3.05rem; padding: .72rem 1.55rem;
        border: 1px solid rgba(255,255,255,.88) !important; border-radius: 999px !important;
        color: white !important; font-weight: 800 !important; font-size: 1rem !important;
        background: linear-gradient(115deg, #ed82b5, #a47de0) !important;
        box-shadow: 0 8px 22px rgba(166,93,172,.26), inset 0 1px 0 rgba(255,255,255,.52);
        transition: transform .22s ease, box-shadow .22s ease, filter .22s ease !important;
    }
    [data-testid="stButton"] > button:hover {
        transform: translateY(-3px) scale(1.035); filter: saturate(1.12);
        box-shadow: 0 12px 29px rgba(166,93,172,.4), 0 0 18px rgba(255,187,221,.65);
    }
    [data-testid="stButton"] > button:active { transform: scale(.97); }
    [data-testid="stButton"] > button:focus { box-shadow: 0 0 0 3px rgba(255,255,255,.7), 0 0 0 6px #d889bd !important; }
    .st-key-welcome [data-testid="stButton"] > button { animation: pulse 2s ease-in-out infinite; }
    .character-label { font-size: .83rem; color: #987ba8; margin-top: .35rem; }
    .celebrate-title {
        font-family: "Trebuchet MS", cursive; color: #81449b;
        font-size: clamp(2.1rem, 7vw, 4.1rem); font-weight: 900;
        text-shadow: 0 0 22px rgba(255,255,255,.95), 0 0 35px rgba(239,117,182,.62);
        animation: celebrate 1s ease-in-out infinite alternate;
    }
    .thank-you {
        color: #c34f98; font-size: clamp(2rem, 8vw, 4.5rem); font-weight: 900;
        letter-spacing: .035em; text-shadow: 0 0 12px white, 0 0 25px #f6a5d0;
        animation: glow 1.3s ease-in-out infinite alternate;
    }
    .celebration { position: relative; overflow: hidden; }
    .confetti { position: fixed; z-index: 2; top: -15px; width: 9px; height: 15px; border-radius: 3px; pointer-events: none; animation: confetti-fall 3.8s linear forwards; }
    .firework { position: fixed; z-index: 1; width: 9px; height: 9px; border-radius: 50%; pointer-events: none; animation: fireworks 1.7s ease-out 3; box-shadow: 0 0 0 8px rgba(255,221,133,.18), 0 0 0 17px rgba(247,150,203,.13), 0 0 35px 15px rgba(255,238,174,.65); }
    .fw1 { left: 17%; top: 24%; } .fw2 { right: 18%; top: 31%; animation-delay: .55s; } .fw3 { right: 28%; bottom: 18%; animation-delay: 1s; }
    .plea-overlay {
        position: fixed; inset: 0; z-index: 10; display: grid; place-items: center;
        background: rgba(109,70,126,.19); backdrop-filter: blur(4px);
        animation: plea-popup-odd 3s linear forwards; pointer-events: none;
    }
    .plea-overlay.plea-even { animation-name: plea-popup-even; }
    .plea-card {
        text-align: center; padding: 1.2rem 2.4rem 1rem; min-width: min(80vw, 290px);
        border-radius: 30px; background: rgba(255,250,255,.96);
        border: 2px solid white; box-shadow: 0 20px 65px rgba(104,56,131,.3), 0 0 28px rgba(255,171,215,.7);
        animation: plea-bounce .55s cubic-bezier(.2,.9,.3,1.3) both;
    }
    .plea-card .mascot { width: 92px; }
    .plea-text { color: #bd548f; font-size: 1.65rem; font-weight: 900; margin: .1rem 0 .4rem; }
    .door-overlay { position: fixed; inset: 0; z-index: 20; pointer-events: none; }
    .door-panel {
        position: absolute; top: 0; bottom: 0; width: 50.2%;
        background: linear-gradient(135deg, #d993c4 0%, #a884ce 52%, #8271bf 100%);
        box-shadow: inset 0 0 45px rgba(255,255,255,.23);
        animation-duration: 1.28s; animation-delay: .22s; animation-timing-function: cubic-bezier(.76,0,.22,1);
        animation-fill-mode: forwards;
    }
    .door-panel:after {
        content: "✧  ♡  ✧"; position: absolute; top: 48%; color: rgba(255,255,255,.8);
        font-size: clamp(1.5rem, 4vw, 3rem); letter-spacing: .55em;
        text-shadow: 0 0 18px white; white-space: nowrap;
    }
    .door-left { left: 0; transform-origin: left; animation-name: door-left-open; border-right: 3px solid rgba(255,255,255,.7); }
    .door-right { right: 0; transform-origin: right; animation-name: door-right-open; border-left: 3px solid rgba(255,255,255,.7); }
    @keyframes soft-in { from { opacity: 0; transform: translateY(12px) scale(.99); } to { opacity: 1; transform: translateY(0) scale(1); } }
    @keyframes text-reveal { from { opacity: 0; clip-path: inset(0 100% 0 0); } to { opacity: 1; clip-path: inset(0 0 0 0); } }
    @keyframes drift { 0%,100% { transform: translateY(0) rotate(-8deg); } 50% { transform: translateY(-19px) rotate(8deg); } }
    @keyframes bob { 0%,100% { transform: translateY(0) rotate(-2deg); } 50% { transform: translateY(-11px) rotate(2deg); } }
    @keyframes twinkle { from { opacity: .55; } to { opacity: 1; } }
    @keyframes pulse { 0%,100% { box-shadow: 0 8px 22px rgba(166,93,172,.26), 0 0 0 0 rgba(246,153,205,.4); } 50% { box-shadow: 0 8px 25px rgba(166,93,172,.36), 0 0 0 8px rgba(246,153,205,0); } }
    @keyframes door-left-open { 0%,22% { transform: translateX(0) perspective(900px) rotateY(0); } 100% { transform: translateX(-102%) perspective(900px) rotateY(9deg); } }
    @keyframes door-right-open { 0%,22% { transform: translateX(0) perspective(900px) rotateY(0); } 100% { transform: translateX(102%) perspective(900px) rotateY(-9deg); } }
    @keyframes plea-popup-odd { 0%,88% { opacity: 1; visibility: visible; } 99%,100% { opacity: 0; visibility: hidden; } }
    @keyframes plea-popup-even { 0%,88% { opacity: 1; visibility: visible; } 99%,100% { opacity: 0; visibility: hidden; } }
    @keyframes plea-bounce { from { opacity: 0; transform: scale(.55) translateY(20px); } to { opacity: 1; transform: scale(1) translateY(0); } }
    @keyframes celebrate { from { transform: scale(1) rotate(-1deg); } to { transform: scale(1.045) rotate(1deg); } }
    @keyframes glow { from { filter: brightness(1); transform: scale(1); } to { filter: brightness(1.14); transform: scale(1.025); } }
    @keyframes confetti-fall { 0% { transform: translate3d(0,-5vh,0) rotate(0); opacity: 1; } 100% { transform: translate3d(var(--drift),110vh,0) rotate(760deg); opacity: .15; } }
    @keyframes fireworks { 0% { transform: scale(.3); opacity: 1; } 100% { transform: scale(2.2); opacity: 0; } }
    @media (max-width: 600px) {
        [data-testid="stMainBlockContainer"] { padding: 1.35rem .75rem 2.5rem; }
        .note-card { border-radius: 22px; padding: 1.1rem 1rem; }
        .apology { line-height: 1.78; }
        [data-testid="stButton"] > button { padding: .68rem 1rem; font-size: .94rem !important; }
    }
    @media (prefers-reduced-motion: reduce) {
        *, *:before, *:after { animation-duration: .01ms !important; animation-iteration-count: 1 !important; scroll-behavior: auto !important; }
        .plea-overlay { animation-duration: 3s !important; }
    }
    </style>
    <div class="ambient" aria-hidden="true"></div>
    <span class="float-heart h1" aria-hidden="true">♡</span>
    <span class="float-heart h2" aria-hidden="true">✦</span>
    <span class="float-heart h3" aria-hidden="true">♡</span>
    <span class="float-heart h4" aria-hidden="true">✧</span>
    """,
    unsafe_allow_html=True,
)

if "screen" not in st.session_state:
    st.session_state.screen = 1
    st.session_state.exit_clicked = False
    st.session_state.transition_pending = False
    st.session_state.plea_count = 0


def open_door_transition() -> None:
    st.markdown(
        '<div class="door-overlay" aria-hidden="true"><div class="door-panel door-left"></div>'
        '<div class="door-panel door-right"></div></div>',
        unsafe_allow_html=True,
    )


if st.session_state.transition_pending:
    open_door_transition()
    st.session_state.transition_pending = False


screen = st.session_state.screen

if screen == 1:
    st.markdown(
        '<section class="page-wrap"><div class="eyebrow">a little moment, just for you</div>'
        '<h1 class="welcome-title">A Little Surprise<br>For Aqsa</h1>'
        '<p class="welcome-subtitle">A tiny note, wrapped up with a little sparkle ✨</p>'
        '<div class="mascot-row">'
        f'<div class="mascot">{mascot_svg("bunny", "happy")}</div>'
        f'<div class="mascot">{mascot_svg("cat", "happy")}</div>'
        f'<div class="mascot">{mascot_svg("bunny", "happy")}</div>'
        '</div><div class="character-label">♡ made with a little bit of courage ♡</div></section>',
        unsafe_allow_html=True,
    )
    st.markdown('<div class="welcome-button">', unsafe_allow_html=True)
    if st.button("Aqsa Plese Press this", key="welcome"):
        st.session_state.screen = 2
        st.session_state.transition_pending = True
        st.rerun()
    st.markdown("</div>", unsafe_allow_html=True)

elif screen == 2:
    if st.session_state.exit_clicked:
        message = "Yar itna bhi bura nahi hoon, chalo shabash continue dabao 🙂"
    else:
        message = "Agar App mujhe ek acha dost maanti ho, to continue karo. Warna Exit ka button daba do 🥺"
    st.markdown(
        '<div class="page-wrap"><div class="eyebrow">one tiny question</div>'
        f'<div class="question">{message}</div>'
        f'<div class="mascot-row">{mascot_svg("bunny", "pleading")}'
        f'{mascot_svg("cat", "sad")}</div></div>',
        unsafe_allow_html=True,
    )
    if st.session_state.exit_clicked:
        _, continue_col, _ = st.columns([1, 2, 1])
        with continue_col:
            if st.button("Continue 😗", key="continue_after_exit", use_container_width=True):
                st.session_state.screen = 3
                st.session_state.transition_pending = True
                st.rerun()
    else:
        exit_col, continue_col = st.columns(2)
        with exit_col:
            if st.button("Exit 😣", key="exit", use_container_width=True):
                st.session_state.exit_clicked = True
                st.rerun()
        with continue_col:
            if st.button("Continue 😗", key="continue", use_container_width=True):
                st.session_state.screen = 3
                st.session_state.transition_pending = True
                st.rerun()

elif screen == 3:
    st.markdown(
        '<div class="page-wrap"><div class="eyebrow">from my heart to yours</div>'
        f'<div class="mascot-row">{mascot_svg("bunny", "sad")}'
        '<span style="font-size:2rem;color:#de84b2">♡</span>'
        f'{mascot_svg("cat", "pleading")}</div></div>',
        unsafe_allow_html=True,
    )
    st.markdown(
        '<section class="note-card"><p class="card-caption">♡ a heartfelt note ♡</p>'
        '<div class="apology">'
        '<p>Main <strong>Muhammad Ahmad</strong> teh dil se <strong>Mazratkhwah</strong> hoon apni ki gay harkat par aur bohat hi <strong>sharminda</strong> bhi hoon ke main apni ek bohat hi khoobsurat dost, <strong>Mohtarma Aqsa Naqvi</strong>, ko pareshan kiya jiski wajah se unko bohat bura laga aur woh gussa ho gayin.</p>'
        "<p>Mera qata'an irada nahi tha ke main aapko is tarah pareshan karoon ya aapka dil dukhaoon. Bas mazaaq karte hue zara main apne aap se bahar ho gaya.</p>"
        '<p>Main is baat ka ehad karta hoon ke aainda aisa kuch karne se guraiz karoon ga. Bas aap mujhe maaf kar dein. 😞</p>'
        '</div><p class="action-hint">Whenever you are ready ♡</p></section>',
        unsafe_allow_html=True,
    )
    accepted_col, not_accepted_col = st.columns(2)
    with accepted_col:
        if st.button("Accepted ☺", key="accepted", use_container_width=True):
            st.session_state.screen = 4
            st.session_state.transition_pending = True
            st.rerun()
    with not_accepted_col:
        if st.button("Not Accepted 🤦‍♀️", key="not_accepted", use_container_width=True):
            st.session_state.plea_count += 1
            st.rerun()
    if st.session_state.plea_count:
        plea_animation = "even" if st.session_state.plea_count % 2 == 0 else "odd"
        st.markdown(
            f'<div class="plea-overlay plea-{plea_animation}" aria-live="polite">'
            f'<div class="plea-card"><div class="mascot">{mascot_svg("bunny", "pleading")}</div>'
            '<div class="plea-text">Please 🥺👉🏻👈🏻</div></div></div>',
            unsafe_allow_html=True,
        )

elif screen == 4:
    confetti = []
    colors = ["#ff7eb6", "#ffd166", "#9c83ef", "#71d6c0", "#ff9d75", "#fff0a8"]
    for index in range(68):
        left = (index * 47) % 100
        delay = (index % 18) * 0.11
        drift = ((index * 29) % 150) - 75
        color = colors[index % len(colors)]
        confetti.append(
            f'<i class="confetti" style="left:{left}%;background:{color};'
            f'animation-delay:{delay:.2f}s;--drift:{drift}px"></i>'
        )
    st.markdown(
        '<div class="celebration">'
        + "".join(confetti)
        + '<span class="firework fw1"></span><span class="firework fw2"></span><span class="firework fw3"></span>'
        + '<div class="page-wrap"><div class="eyebrow">a happy little ending</div>'
        + '<div class="celebrate-title">YaAaaaaaa !!!! 🥳🥳✨✨</div>'
        + '<div class="thank-you">Thank yOu AQSA</div>'
        + f'<div class="mascot-row">{mascot_svg("bunny", "happy")}'
        f'{mascot_svg("cat", "happy")}{mascot_svg("bunny", "happy")}</div>'
        + '<p class="welcome-subtitle">You just made this heart do a happy dance ♡</p></div></div>',
        unsafe_allow_html=True,
    )
    _, home_col, _ = st.columns([1, 2, 1])
    with home_col:
        if st.button("Back to Home 🏠", key="back_to_home", use_container_width=True):
            st.session_state.screen = 1
            st.session_state.exit_clicked = False
            st.session_state.plea_count = 0
            st.session_state.transition_pending = True
            st.rerun()
