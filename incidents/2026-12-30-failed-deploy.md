# Failed deploy: v0.4 didn't start

2026-12-30. This one was not planned. It happened during a real deploy.

Version 0.4 reads the menu from PostgreSQL, so it needs a database password.
I deployed it and the app didn't start. Anyone who opened the site got a
"502 Bad Gateway" page. The app was down for a bit more than 3 minutes, from
22:06:43 to 22:10:05 UTC.

I checked the journal with `journalctl -u orders-app` and found
`KeyError: 'DB_PASSWORD'`. The app was looking for the password in its
environment and it wasn't there.

The password file, `/etc/orders-app.env`, existed. But the unit file had no
`EnvironmentFile=` line, so systemd never read it and never gave the password
to the app.

I added `EnvironmentFile=/etc/orders-app.env` to the unit file, ran
`systemctl daemon-reload` and restarted the app. Version 0.4 started and
/menu worked again.

`Restart=on-failure` did try to help. It started the app again and again, but
the setting was still missing, so every start failed the same way. After 5
failed starts in 2 seconds, systemd gave up.

When a new version needs a new setting, I'll add the setting to the server
and the unit file first, and deploy the code after that. Then I'll check
/health and /menu right away.
