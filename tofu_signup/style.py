"""The page's look beyond what the [theme] section of .streamlit/config.toml can set: backdrop, framed panel, and button.

The selectors use Streamlit's data-testid names and the "panel" container key in app.py. Streamlit may rename a data-testid in an upgrade, so look at the page after one.
"""

from urllib.parse import quote


def _corner(transform: str) -> str:
    return f"<g transform='{transform}'><path d='M3 3H46L38 11H24L11 24V38L3 46Z' fill='url(#s)' stroke='#04101f' stroke-width='1.5'/><path d='M7 7H38L34 9.500H22L9.500 22V34L7 38Z' fill='#b9d9f2' opacity='.55'/><path d='M17 8L26 17L17 26L8 17Z' fill='#0a2747' stroke='#d8b765' stroke-width='1.600'/><path d='M17 11.500L22.500 17L17 22.500L11.500 17Z' fill='#6fc6f5'/><path d='M17 11.500L22.500 17H11.500Z' fill='#d4f1ff'/></g>"


# 150 x 150 picture of the panel's steel frame. CSS border-image cuts 50 px corners from it and stretches the edges.
_FRAME = (
    "<svg xmlns='http://www.w3.org/2000/svg' width='150' height='150' viewBox='0 0 150 150'><defs><linearGradient id='s' x1='0' y1='0' x2='1' y2='1'><stop offset='0' stop-color='#8fb0cf'/><stop offset='.5' stop-color='#44617f'/><stop offset='1' stop-color='#1d324b'/></linearGradient></defs>"
    "<rect x='7' y='7' width='136' height='136' fill='none' stroke='#04101f' stroke-width='9'/><rect x='7' y='7' width='136' height='136' fill='none' stroke='#48678a' stroke-width='6'/><rect x='5.500' y='5.500' width='139' height='139' fill='none' stroke='#9dc0df' stroke-width='1.200'/><rect x='13' y='13' width='124' height='124' fill='none' stroke='#6fc6f5' stroke-opacity='.45'/>"
    + _corner("")
    + _corner("translate(150 0) scale(-1 1)")
    + _corner("translate(0 150) scale(1 -1)")
    + _corner("translate(150 150) scale(-1 -1)")
    + "</svg>"
)

_CSS = """
.stApp{background:#071224 url("app/static/frost.jpg") 50% 40%/cover no-repeat fixed}
[data-testid=stHeader]{background:transparent}
[data-testid=stToolbar],[data-testid=stDecoration]{display:none}
[data-testid=stMainBlockContainer]{max-width:640px;padding:1.6rem 1rem 3rem}
[data-testid=stElementToolbar]{display:none}
.st-key-panel{max-width:470px;margin:0 auto;border:50px solid transparent;border-width:50px;border-image:url("data:image/svg+xml,%FRAME%") 50 stretch;padding:0;background:linear-gradient(#0c1f39f0,#060f1ff7) border-box;box-shadow:0 18px 60px #000a;gap:.9rem}
.st-key-panel{width:100%!important}
.st-key-panel [data-testid=stForm]{border:0;padding:0}
.st-key-panel h1{font-size:1.65rem;font-weight:600;padding:0;margin:-12px 0 14px;text-align:center;color:#f3cf74;text-shadow:0 2px 3px #000}
.st-key-panel label p{font-size:1.05rem;font-weight:700;color:#f3cf74}
.st-key-panel [data-testid=stCaptionContainer]{opacity:1;margin-top:-.55rem}
.st-key-panel [data-testid=stCaptionContainer] p{color:#a9c3dc!important;opacity:1;font-size:.95rem;line-height:1.35}
.st-key-panel [data-testid=InputInstructions]{display:none}
.st-key-panel [data-testid=stFormSubmitButton]{margin-top:.5rem}
.st-key-panel [data-testid=stFormSubmitButton] button{min-height:3.1rem;border:1px solid #8fc4ea;background:linear-gradient(#2f6ea8,#17406f 52%,#0f2f56);box-shadow:inset 0 1px #cbeaff88,0 0 0 3px #04101f,0 0 0 4px #48678a}
.st-key-panel [data-testid=stFormSubmitButton] button:hover{background:linear-gradient(#3d86c8,#1f5590 52%,#153e70);box-shadow:inset 0 1px #cbeaff88,0 0 0 3px #04101f,0 0 0 4px #8fc4ea,0 0 22px #6fc6f577}
.st-key-panel [data-testid=stFormSubmitButton] button:focus-visible{outline:2px solid #fff;outline-offset:5px}
.st-key-panel [data-testid=stFormSubmitButton] p{font-family:Cinzel,serif;font-weight:700;font-size:1.1rem;color:#ffe29a;text-shadow:0 1px 2px #000}
@media(max-width:520px){.st-key-panel{border-width:34px}
.st-key-panel h1{font-size:1.35rem}}
.st-key-panel [data-testid=stAlertContainer]{border:1px solid #ffffff2e}
.st-key-panel [data-testid=stHeading] *{text-align:center}
"""

STYLE = f"<style>{_CSS.replace('%FRAME%', quote(_FRAME))}</style>"
