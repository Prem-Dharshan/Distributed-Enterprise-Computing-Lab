# Remote procedure calls

A small JSON-over-socket RPC library in Python, a client and server using it, and a crypto-trading system built on it with Streamlit dashboards.

## Files

- [`src/rpc.py`](src/rpc.py): `RPCServer` (register functions or whole objects) and `RPCClient`
- [`src/server.py`](src/server.py): registers `add` and `sub`
- [`src/client.py`](src/client.py): calls them remotely
- [`crypto_trading_system/crypto_trading.py`](crypto_trading_system/crypto_trading.py): coins, accounts and trades served over RPC
- [`crypto_trading_system/server_ui.py`](crypto_trading_system/server_ui.py): Streamlit server dashboard
- [`crypto_trading_system/client_ui.py`](crypto_trading_system/client_ui.py): Streamlit client
- [`crypto_trading_system/pages/`](crypto_trading_system/pages/): login and dashboard pages

## Run

- `python src/server.py`, then `python src/client.py`. For the trading system: `pip install streamlit`, then `streamlit run crypto_trading_system/server_ui.py` and `streamlit run crypto_trading_system/client_ui.py`.
