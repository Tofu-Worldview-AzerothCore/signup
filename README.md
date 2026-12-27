# signup

Lets friends with the private signup link create their own game account, so the admin does not have to.

<!-- screenshot: The signup page after an account is created (docs/signup.png) -->

- Opens only through a link that carries a secret key, then validates the name and password against a strict allow-list.
- Creates the account with `account create` over the worldserver's SOAP interface.
- Logs each attempt and its outcome, never the password.

## Use

Enable SOAP in `worldserver.conf` and give the page its own SOAP login. Copy `.env.example` to `.env`, fill it in, run `uv run streamlit run app.py`, and share the page as `https://<address>/?k=<key>`. The page binds to localhost; publish it through a TLS tunnel or reverse proxy.

Requires Python 3.14 and uv.

The look is set by the `[theme]` section of `.streamlit/config.toml` and by `tofu_signup/style.py`. The fonts in `static/` are Cinzel and Alegreya Sans, under the SIL Open Font License.

MIT License. Part of [Tofu Worldview](https://github.com/Tofu-Worldview-AzerothCore).
