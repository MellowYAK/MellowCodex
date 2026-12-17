# MCP connection and owner pairing

MellowCodex runs its MCP Gateway on `http://127.0.0.1:8897/mcp` by default. This address is for clients on the same Windows computer. ChatGPT's remote connector cannot reach `127.0.0.1` on this computer.

For remote clients, the owner may enter an HTTPS public origin in MellowCodex settings, such as `https://mcp.example.com`, and restart MCP. The setting only changes the OAuth issuer and advertised MCP address. It does not open a firewall port, install TLS, configure DNS, or establish a relay. The owner must independently provide a valid HTTPS route to the local Gateway. Do not paste a local address into a remote client or treat a configured address as proof of reachability.

On a standard OAuth connection, the client opens MellowCodex's authorization page. It displays a short-lived 12-character pairing code. The desktop tray announces a pending request; select **Approve MCP connection** and enter that exact code in MellowCodex. Compare the client name and redirect URI before approving. The waiting page refreshes and returns the authorization response to the client. The pairing code is not an access token and is usable only once during the pending request. Existing owner and task permissions still apply after connection.

The server accepts HTTPS OAuth callback URLs from compatible clients and loopback HTTP callback URLs for local clients. It remains bound to loopback by default. A public HTTPS reverse proxy or other owner-configured route is required for remote access; a specific relay provider is not required by the pairing mechanism.
