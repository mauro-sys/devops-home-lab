#!/bin/bash
NEW="/home/ms/lab/app/orders_app.py"
LIVE="/opt/orders-app/orders_app.py"
BACKUP="/opt/orders-app/orders_app.bak"
if ! python3 -m py_compile "$NEW"; then
	echo "Syntax error, nothing deployed"
	exit 1
fi

echo "Syntax OK"

if ! sudo cp "$LIVE" "$BACKUP"; then
	echo "Couldn't create a backup!"
	exit 2
fi

echo "Backup created '$BACKUP'!"

if ! sudo cp "$NEW" "$LIVE"; then
	echo "Couldn't copy new code!"
	exit 3
fi

echo "New code copied to '$LIVE'!"

if ! sudo systemctl restart orders-app.service; then
	echo "Couldn't restart app"
	exit 4
fi

echo "App restarted successfully"

sleep 2

if curl -sf localhost/health > /dev/null && curl -sf localhost/menu > /dev/null; then
	echo "Deploy OK"
else
	echo "Deploy FAILED, Rolling back...";
	sleep 1
	sudo cp "$BACKUP" "$LIVE";
	echo "Restarting App..."
	sudo systemctl reset-failed orders-app.service
	sudo systemctl restart orders-app.service
	sleep 2
	if curl -sf localhost/health > /dev/null && curl -sf localhost/menu > /dev/null; then
		echo "App restarted using older version"
	else
		echo "Rollback failed! App needs fixing by hand"
	fi
	exit 5
fi

