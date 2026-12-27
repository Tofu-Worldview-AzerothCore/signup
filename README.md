# signup

Lets friends with an invite code create their own game account, so the admin does not have to.

<!-- screenshot: The signup page after an account is created (docs/signup.png) -->

- Checks the invite code, then validates the name and password against a strict allow-list.
- Creates the account with `account create` over the worldserver's SOAP interface.
- Locks the invite form after repeated wrong codes and caps new accounts per hour.
- Logs each attempt and its outcome, never the password.

## Use

Enable SOAP in `worldserver.conf` and give the page its own SOAP login. Copy `.env.example` to `.env`, fill it in, and run `uv run streamlit run app.py`. The page binds to localhost; publish it through a TLS tunnel or reverse proxy.

Requires Python 3.14 and uv.

MIT License. Part of [Tofu Worldview](https://github.com/Tofu-Worldview-AzerothCore).
